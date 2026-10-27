<?php
// /api/scan: OPTIONAL real check through the Google PageSpeed Insights API. Disabled by default.
// Enabled only when private audit-chat.php has scan_enabled=true AND a psi_key. Our server never fetches the
// visitor's URL itself: the only outbound request goes to the fixed PSI endpoint. The URL is still SSRF-validated
// (scheme, port, public DNS answers only) so we never ask Google to probe private/loopback/link-local hosts, and a
// result whose final URL lands on a non-public address is discarded. Results are exactly what the API returns.
require __DIR__ . '/_boot.php';
require __DIR__ . '/_auditchat.php';
require __DIR__ . '/_ssrf.php';
require __DIR__ . '/_psi.php'; // shared SSRF guard (also used by audit.php)

$cfg = ac_cfg();
$scanOn = (bool) $cfg['scan_enabled'] && ac_key_ok((string) $cfg['psi_key']) && ac_base_ok((string) $cfg['psi_base_url']);
if (vs_method() === 'GET') ac_send(200, ['ok' => true, 'enabled' => $scanOn, 'source' => 'Google PageSpeed Insights API']);
if (vs_method() !== 'POST') ac_err(405, 'method', 'Method not allowed.');
ac_require_same_origin();
$b = ac_json_body(['url', 'strategy', 'hp', 't'], 4096);
ac_human_check($b);
if (!$scanOn) ac_err(503, 'scan_disabled', 'Live scan is not enabled on this site.');
$strategy = $b['strategy'] ?? 'mobile';
if (!in_array($strategy, ['mobile', 'desktop'], true)) ac_err(400, 'bad_request', 'Invalid strategy.');
$v = scan_validate_url($b['url'] ?? null, true);
if (is_string($v)) ac_err(400, 'bad_url', $v);
$url = $v['url'];

$dir = ac_dir('audit-scan');
$cacheF = $dir . '/c-' . hash('sha256', $strategy . '|' . $url) . '.json';
$ttl = ac_int('scan_cache_hours', 0, 72) * 3600;
if ($ttl > 0 && is_file($cacheF) && filemtime($cacheF) > time() - $ttl && ($c = vs_read_json_file($cacheF))) ac_send(200, $c + ['cached' => true]);

[$ipK] = ac_ip_keys(); $now = time(); $qfile = $dir . '/q-' . ac_day() . '.json';
$perIp = ac_int('scan_per_ip_per_day', 1, 1000); $glob = ac_int('scan_global_per_day', 1, 100000); $cool = ac_int('scan_cooldown_seconds', 0, 3600);
$r = ac_locked($qfile, function ($d) use ($ipK, $now, $perIp, $glob, $cool) {
  $ip = $d['ip'][$ipK] ?? ['n' => 0, 'last' => 0];
  if ($ip['n'] >= $perIp) return ['quota', null];
  if ($cool > 0 && $now - $ip['last'] < $cool) return ['cooldown', null];
  if ((int) ($d['total'] ?? 0) >= $glob) return ['global', null];
  $ip['n']++; $ip['last'] = $now; $d['ip'][$ipK] = $ip; $d['total'] = (int) ($d['total'] ?? 0) + 1;
  return ['ok', $d];
});
ac_prune($dir, '*.json', 3);
if ($r === 'quota') ac_err(429, 'quota', "You've used today's free scans. They reset at midnight IST. You were not charged.");
if ($r === 'cooldown') ac_err(429, 'cooldown', 'Please wait a little before the next scan.');
if ($r === 'global') ac_err(503, 'busy', "Today's free scan capacity is used up. Please try again tomorrow.");
$refund = fn() => ac_locked($qfile, function ($d) use ($ipK) { if (isset($d['ip'][$ipK])) $d['ip'][$ipK]['n'] = max(0, $d['ip'][$ipK]['n'] - 1); $d['total'] = max(0, (int) ($d['total'] ?? 0) - 1); return [null, $d]; });

$res = psi_call($url, $strategy); $http = $res['http']; $ms = $res['ms'];
if (!empty($res['error'])) {
  $refund(); ac_log('audit-scan', $res['error'], $http, $ms);
  ac_err(502, 'scan_failed', $http === 400 ? 'PageSpeed Insights could not test that URL (it may be unreachable or blocked). Your scan was not counted.' : 'PageSpeed Insights did not return a result. Your scan was not counted.');
}
$out = $res['out'];
if (is_string(scan_validate_url($out['final_url'], true))) { $refund(); ac_log('audit-scan', 'final_private', $http, $ms); ac_err(422, 'bad_url', 'That URL redirects to an address we do not scan. Result discarded.'); }
@file_put_contents($cacheF, json_encode($out, JSON_UNESCAPED_SLASHES), LOCK_EX);
ac_log('audit-scan', 'ok', $http, $ms);
ac_send(200, $out + ['cached' => false]);

