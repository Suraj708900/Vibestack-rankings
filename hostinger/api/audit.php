<?php
// /api/audit.php — free one-page SEO & speed checker (₹0, no signup, no card). Real checks only (see _audit.php).
// GET  ?meta=1            -> status, limits, remaining, scoring weights, whether PageSpeed lab data is configured
// GET  ?id=<22 chars>     -> stored public report JSON (unguessable id; 404 when unknown/expired)
// POST {url,hp,t}         -> run (or reuse a <1 h cached) audit, store it, return {id, report}
// POST {action:"psi",id}  -> add Google PageSpeed Insights lab data to a report (only if a PSI key is configured)
// POST {action:"headers",url} -> HTTP/security header check for one URL (same fetcher, same quota)
require __DIR__ . '/_boot.php';
require __DIR__ . '/_auditchat.php';
require __DIR__ . '/_audit.php';
require __DIR__ . '/_psi.php';

$cfg = aud_cfg(); $on = (bool) $cfg['enabled'];
$perIp = aud_int('per_ip_per_day', 1, 1000); $perSess = aud_int('per_session_per_day', 1, 1000); $perNet = aud_int('per_net_per_day', 1, 10000);
$glob = aud_int('global_per_day', 1, 100000); $cool = aud_int('cooldown_seconds', 0, 3600);
$dir = aud_dir(); $qfile = $dir . '/q-' . ac_day() . '.json';

if (vs_method() === 'GET') {
  if (isset($_GET['id'])) {
    $r = aud_load((string) $_GET['id']);
    if (!$r) ac_err(404, 'not_found', 'This report does not exist or has expired (reports are kept for ' . aud_int('retention_days', 1, 365) . ' days).');
    ac_send(200, ['ok' => true, 'report' => aud_public($r)]);
  }
  [$ipK] = ac_ip_keys(); $sid = ac_session(); $d = vs_read_json_file($qfile) ?? [];
  $used = max((int) ($d['ip'][$ipK]['n'] ?? 0), (int) ($d['s'][$sid] ?? 0)); $lim = min($perIp, $perSess);
  ac_send(200, ['ok' => true, 'enabled' => $on, 'free' => true, 'price_inr' => 0, 'card_required' => false, 'signup_required' => false,
    'limit' => $lim, 'remaining' => max(0, $lim - $used), 'resets' => 'midnight IST', 'cache_minutes' => aud_int('cache_minutes', 0, 1440),
    'retention_days' => aud_int('retention_days', 1, 365), 'psi_enabled' => psi_enabled(), 'scoring' => aud_scoring(), 'limitations' => AUD_LIMITS]);
}
if (vs_method() !== 'POST') ac_err(405, 'method', 'Method not allowed.');
ac_require_same_origin();
$b = ac_json_body(['url', 'hp', 't', 'action', 'id'], 4096);
ac_human_check($b);
if (!$on) ac_err(503, 'paused', 'The free checker is paused for maintenance. Please try again later. Nothing was counted.');
$action = $b['action'] ?? 'audit';
if (!in_array($action, ['audit', 'psi', 'headers'], true)) ac_err(400, 'bad_request', 'Unknown action.');

if ($action === 'psi') {
  if (!psi_enabled()) ac_err(503, 'psi_disabled', 'Speed lab data not available (PageSpeed API not configured).');
  $r = aud_load((string) ($b['id'] ?? '')); if (!$r) ac_err(404, 'not_found', 'Report not found.');
  if (!empty($r['psi'])) ac_send(200, ['ok' => true, 'psi' => $r['psi'], 'cached' => true]);
  [$ipK] = ac_ip_keys(); $sq = ac_dir('audit-scan') . '/q-' . ac_day() . '.json'; $now = time();
  $sp = ac_int('scan_per_ip_per_day', 1, 1000); $sg = ac_int('scan_global_per_day', 1, 100000);
  $ok = ac_locked($sq, function ($d) use ($ipK, $now, $sp, $sg) {
    $ip = $d['ip'][$ipK] ?? ['n' => 0, 'last' => 0]; if ($ip['n'] >= $sp) return ['quota', null]; if ((int) ($d['total'] ?? 0) >= $sg) return ['global', null];
    $ip['n']++; $ip['last'] = $now; $d['ip'][$ipK] = $ip; $d['total'] = (int) ($d['total'] ?? 0) + 1; return ['ok', $d]; });
  if ($ok !== 'ok') ac_err(429, 'quota', "Today's free Google lab tests are used up. They reset at midnight IST. Your on-page audit is unaffected.");
  $res = psi_call($r['final_url'], 'mobile');
  if (!empty($res['error']) || is_string(scan_validate_url($res['out']['final_url'], true))) {
    ac_locked($sq, function ($d) use ($ipK) { if (isset($d['ip'][$ipK])) $d['ip'][$ipK]['n'] = max(0, $d['ip'][$ipK]['n'] - 1); $d['total'] = max(0, (int) ($d['total'] ?? 0) - 1); return [null, $d]; });
    ac_log('audit-tool', 'psi_fail', $res['http'], $res['ms']); ac_err(502, 'psi_failed', 'Google PageSpeed Insights did not return a result. Nothing was counted.');
  }
  $p = $res['out']; unset($p['ok']); $r['psi'] = $p; aud_save($r); ac_log('audit-tool', 'psi_ok', $res['http'], $res['ms']);
  ac_send(200, ['ok' => true, 'psi' => $p, 'cached' => false]);
}

$v = scan_validate_url($b['url'] ?? null, true);
if (is_string($v)) ac_err(400, 'bad_url', $v);
$url = $v['url']; $domain = $v['host'];
$cacheF = $dir . '/c-' . hash('sha256', $action . '|' . $url) . '.json';
$cacheTtl = aud_int('cache_minutes', 0, 1440) * 60;
if ($action === 'audit' && $cacheTtl > 0 && is_file($cacheF) && filemtime($cacheF) > time() - $cacheTtl && ($c = vs_read_json_file($cacheF)) && ($r = aud_load((string) ($c['id'] ?? '')))) {
  ac_log('audit-tool', 'cache_hit'); ac_send(200, ['ok' => true, 'id' => $r['id'], 'cached' => true, 'report' => aud_public($r)]);
}

// ---- quota: per IP (/64), per session cookie, per network (/24 or /48), global, cooldown; then per-target-domain ----
[$ipK, $netK] = ac_ip_keys(); $sid = ac_session(); $now = time(); $dk = substr(hash('sha256', $domain), 0, 24);
$domLim = aud_int('domain_per_10min', 1, 100);
$res = ac_locked($qfile, function ($d) use ($ipK, $netK, $sid, $now, $perIp, $perSess, $perNet, $glob, $cool, $dk, $domLim) {
  $ip = $d['ip'][$ipK] ?? ['n' => 0, 'last' => 0];
  if ($ip['n'] >= $perIp || (int) ($d['s'][$sid] ?? 0) >= $perSess) return ['quota', null];
  if ((int) ($d['net'][$netK] ?? 0) >= $perNet) return ['quota', null];
  if ($cool > 0 && $now - $ip['last'] < $cool) return ['cooldown:' . ($cool - ($now - $ip['last'])), null];
  if ((int) ($d['total'] ?? 0) >= $glob) return ['global', null];
  $dl = array_values(array_filter($d['dom'][$dk] ?? [], fn($t) => $t > $now - 600));
  if (count($dl) >= $domLim) return ['domain', null];
  $dl[] = $now; $d['dom'][$dk] = $dl;
  $ip['n']++; $ip['last'] = $now; $d['ip'][$ipK] = $ip; $d['s'][$sid] = (int) ($d['s'][$sid] ?? 0) + 1; $d['net'][$netK] = (int) ($d['net'][$netK] ?? 0) + 1;
  $d['total'] = (int) ($d['total'] ?? 0) + 1;
  return ['ok', $d];
});
$lim = min($perIp, $perSess);
if ($res === 'quota') ac_err(429, 'quota', "You've used today's $lim free checks. They reset at midnight IST. The checker stays free — no payment, no signup.");
if (str_starts_with($res, 'cooldown')) ac_err(429, 'cooldown', 'Please wait ' . max(1, (int) substr($res, 9)) . ' seconds before the next check.', ['retry_after' => max(1, (int) substr($res, 9))]);
if ($res === 'global') ac_err(503, 'busy', "Today's free checking capacity is used up. Please try again tomorrow.");
if ($res === 'domain') ac_err(429, 'domain_busy', 'That website was checked several times in the last few minutes. Please try again in about 10 minutes.');
$refund = function () use ($qfile, $ipK, $netK, $sid) { ac_locked($qfile, function ($d) use ($ipK, $netK, $sid) {
  if (isset($d['ip'][$ipK])) $d['ip'][$ipK]['n'] = max(0, $d['ip'][$ipK]['n'] - 1);
  if (isset($d['s'][$sid])) $d['s'][$sid] = max(0, $d['s'][$sid] - 1);
  if (isset($d['net'][$netK])) $d['net'][$netK] = max(0, $d['net'][$netK] - 1);
  $d['total'] = max(0, (int) ($d['total'] ?? 0) - 1); return [null, $d]; }); };

// ---- concurrency: at most N audits in flight (non-blocking slot locks) ----
$slot = null; $max = aud_int('max_concurrent', 1, 20);
for ($i = 0; $i < $max && !$slot; $i++) { $fh = fopen($dir . "/slot-$i.lock", 'c'); if ($fh && flock($fh, LOCK_EX | LOCK_NB)) $slot = $fh; elseif ($fh) fclose($fh); }
if (!$slot) { $refund(); ac_err(503, 'busy', 'The checker is busy right now. Please try again in a few seconds. Nothing was counted.'); }

$t0 = microtime(true);
if ($action === 'headers') {
  $p = aud_fetch($url, 'GET', 1048576);
  flock($slot, LOCK_UN); fclose($slot);
  if (!empty($p['error'])) { $refund(); ac_log('audit-tool', 'hdr_' . $p['error']); ac_err(422, $p['error'], $p['message'] ?? aud_error_message($p['error'])); }
  $keep = ['strict-transport-security', 'content-security-policy', 'content-security-policy-report-only', 'x-frame-options', 'x-content-type-options', 'referrer-policy', 'permissions-policy',
    'cross-origin-opener-policy', 'cross-origin-resource-policy', 'cross-origin-embedder-policy', 'cache-control', 'content-encoding', 'content-type', 'server', 'x-powered-by', 'x-robots-tag', 'vary', 'etag', 'last-modified', 'expires', 'age'];
  $hh = []; foreach ($keep as $k) if (isset($p['headers'][$k])) $hh[$k] = aud_t(implode(', ', $p['headers'][$k]), 400);
  ac_log('audit-tool', 'hdr_ok');
  ac_send(200, ['ok' => true, 'url' => $url, 'final_url' => $p['url'], 'status' => $p['status'], 'hops' => $p['hops'], 'ttfb_ms' => $p['ttfb_ms'], 'headers' => $hh]);
}
$a = aud_run($url);
flock($slot, LOCK_UN); fclose($slot);
$ms = (int) ((microtime(true) - $t0) * 1000);
if (!empty($a['error'])) { $refund(); ac_log('audit-tool', 'err_' . $a['error'], 0, $ms); ac_err(422, $a['error'], $a['message'] . ' This check was not counted.'); }
$days = aud_int('retention_days', 1, 365);
$r = ['schema' => AUD_SCHEMA, 'id' => aud_new_id(), 'url' => $url, 'final_url' => $a['final_url'], 'domain' => $domain,
  'created_at' => gmdate('c'), 'expires_at' => gmdate('c', time() + $days * 86400), 'tool_version' => AUD_VERSION,
  'score' => $a['score'], 'scoring_version' => $a['scoring_version'], 'categories' => $a['categories'], 'checks' => $a['checks'], 'stats' => $a['stats'], 'fetch' => $a['fetch'],
  'psi' => null, 'limitations' => AUD_LIMITS];
if (!aud_save($r)) { $refund(); vs_fail500('audit save'); }
@file_put_contents($cacheF, json_encode(['id' => $r['id']]), LOCK_EX);
if (random_int(1, 20) === 1) aud_cleanup($days);
ac_log('audit-tool', 'ok', 200, $ms); // metadata only: no URL, no domain, no IP
ac_send(200, ['ok' => true, 'id' => $r['id'], 'cached' => false, 'report' => aud_public($r)]);
