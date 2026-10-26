<?php
// /api/scan: OPTIONAL real check through the Google PageSpeed Insights API. Disabled by default.
// Enabled only when private audit-chat.php has scan_enabled=true AND a psi_key. Our server never fetches the
// visitor's URL itself: the only outbound request goes to the fixed PSI endpoint. The URL is still SSRF-validated
// (scheme, port, public DNS answers only) so we never ask Google to probe private/loopback/link-local hosts, and a
// result whose final URL lands on a non-public address is discarded. Results are exactly what the API returns.
require __DIR__ . '/_boot.php';
require __DIR__ . '/_auditchat.php';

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

$q = http_build_query(['url' => $url, 'strategy' => $strategy, 'key' => $cfg['psi_key']]);
foreach (['performance', 'accessibility', 'best-practices', 'seo'] as $cat) $q .= '&category=' . rawurlencode(strtoupper(str_replace('-', '_', $cat)));
$psi = (string) $cfg['psi_base_url'];
$t0 = microtime(true);
$ch = curl_init($psi . '?' . $q);
curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => false, CURLOPT_PROTOCOLS => str_starts_with($psi, 'https://') ? CURLPROTO_HTTPS : CURLPROTO_HTTP,
  CURLOPT_TIMEOUT => ac_int('scan_timeout_seconds', 10, 120), CURLOPT_CONNECTTIMEOUT => 8, CURLOPT_MAXFILESIZE => 20971520, CURLOPT_HTTPHEADER => ['Accept: application/json']]);
$raw = curl_exec($ch); $http = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE); $cerr = curl_errno($ch); curl_close($ch);
$ms = (int) ((microtime(true) - $t0) * 1000);
$j = is_string($raw) ? json_decode($raw, true) : null;
if ($cerr || $http !== 200 || !is_array($j) || !isset($j['lighthouseResult'])) {
  $refund(); ac_log('audit-scan', $cerr === CURLE_OPERATION_TIMEDOUT ? 'timeout' : 'psi_' . $http, $http, $ms);
  ac_err(502, 'scan_failed', $http === 400 ? 'PageSpeed Insights could not test that URL (it may be unreachable or blocked). Your scan was not counted.' : 'PageSpeed Insights did not return a result. Your scan was not counted.');
}
$lr = $j['lighthouseResult'];
$final = (string) ($lr['finalDisplayedUrl'] ?? $lr['finalUrl'] ?? $url);
if (is_string(scan_validate_url($final, true))) { $refund(); ac_log('audit-scan', 'final_private', $http, $ms); ac_err(422, 'bad_url', 'That URL redirects to an address we do not scan. Result discarded.'); }
$score = function ($k) use ($lr) { $s = $lr['categories'][$k]['score'] ?? null; return is_numeric($s) ? (int) round($s * 100) : null; };
$metric = function ($k) use ($lr) { $a = $lr['audits'][$k] ?? null; return is_array($a) && isset($a['displayValue']) ? (string) $a['displayValue'] : null; };
$out = ['ok' => true, 'source' => 'Google PageSpeed Insights API', 'url' => $url, 'final_url' => $final, 'strategy' => $strategy,
  'fetch_time' => (string) ($lr['fetchTime'] ?? ''), 'lighthouse_version' => (string) ($lr['lighthouseVersion'] ?? ''),
  'scores' => ['performance' => $score('performance'), 'accessibility' => $score('accessibility'), 'best_practices' => $score('best-practices'), 'seo' => $score('seo')],
  'lab' => ['lcp' => $metric('largest-contentful-paint'), 'cls' => $metric('cumulative-layout-shift'), 'tbt' => $metric('total-blocking-time'), 'fcp' => $metric('first-contentful-paint'), 'si' => $metric('speed-index')],
  'field_category' => isset($j['loadingExperience']['overall_category']) ? (string) $j['loadingExperience']['overall_category'] : null,
  'report_url' => 'https://pagespeed.web.dev/analysis?url=' . rawurlencode($url)];
@file_put_contents($cacheF, json_encode($out, JSON_UNESCAPED_SLASHES), LOCK_EX);
ac_log('audit-scan', 'ok', $http, $ms);
ac_send(200, $out + ['cached' => false]);

// ---- SSRF validation ----
function scan_ip_public(string $ip): bool {
  $bin = @inet_pton($ip); if ($bin === false) return false;
  if (strlen($bin) === 16) {
    if (substr($bin, 0, 12) === str_repeat("\0", 10) . "\xff\xff") return scan_ip_public(inet_ntop(substr($bin, 12)));   // ::ffff:a.b.c.d
    if (substr($bin, 0, 12) === "\x00\x64\xff\x9b" . str_repeat("\0", 8)) return scan_ip_public(inet_ntop(substr($bin, 12))); // 64:ff9b::/96 NAT64
    if (substr($bin, 0, 2) === "\x20\x02") return scan_ip_public(inet_ntop(substr($bin, 2, 4)));                            // 6to4 2002::/16
    $blocked6 = ['::/128', '::1/128', 'fc00::/7', 'fe80::/10', 'fec0::/10', 'ff00::/8', '2001:db8::/32', '2001::/32', '100::/64', '64:ff9b:1::/48', '::/96'];
    foreach ($blocked6 as $n) if (scan_in_cidr($bin, $n)) return false;
    return (bool) filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV6 | FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE);
  }
  $blocked4 = ['0.0.0.0/8', '10.0.0.0/8', '100.64.0.0/10', '127.0.0.0/8', '169.254.0.0/16', '172.16.0.0/12', '192.0.0.0/24', '192.0.2.0/24', '192.88.99.0/24',
    '192.168.0.0/16', '198.18.0.0/15', '198.51.100.0/24', '203.0.113.0/24', '224.0.0.0/4', '240.0.0.0/4', '255.255.255.255/32'];
  foreach ($blocked4 as $n) if (scan_in_cidr($bin, $n)) return false;
  return (bool) filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV4 | FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE);
}
function scan_in_cidr(string $bin, string $cidr): bool {
  [$net, $len] = explode('/', $cidr); $nb = inet_pton($net); if ($nb === false || strlen($nb) !== strlen($bin)) return false;
  $len = (int) $len; $bytes = intdiv($len, 8); $bits = $len % 8;
  if (substr($bin, 0, $bytes) !== substr($nb, 0, $bytes)) return false;
  if ($bits === 0) return true;
  $m = (0xff << (8 - $bits)) & 0xff; return (ord($bin[$bytes]) & $m) === (ord($nb[$bytes]) & $m);
}
// Returns ['url'=>normalized] or an error string. $dns=true resolves A/AAAA and requires every answer to be public.
function scan_validate_url($u, bool $dns) {
  if (!is_string($u) || ($u = trim($u)) === '' || strlen($u) > 2048 || preg_match('/[\s\x00-\x1f\\\\]/', $u)) return 'Enter a valid website address.';
  if (!preg_match('~^https?://~i', $u)) $u = 'https://' . $u;
  $p = parse_url($u);
  if (!$p || empty($p['host'])) return 'Enter a valid website address.';
  $scheme = strtolower($p['scheme'] ?? ''); if (!in_array($scheme, ['http', 'https'], true)) return 'Only http and https addresses are allowed.';
  if (isset($p['user']) || isset($p['pass'])) return 'Addresses with a username or password are not allowed.';
  if (isset($p['port']) && !in_array((int) $p['port'], [80, 443], true)) return 'Only standard web ports (80, 443) are allowed.';
  $host = strtolower(rtrim($p['host'], '.'));
  if (str_starts_with($host, '[')) $host = trim($host, '[]');
  if (preg_match('/[^\x20-\x7e]/', $host)) { if (!function_exists('idn_to_ascii') || !($host = idn_to_ascii($host, IDNA_DEFAULT, INTL_IDNA_VARIANT_UTS46))) return 'Enter a valid website address.'; }
  if (filter_var($host, FILTER_VALIDATE_IP)) return 'Please enter a domain name, not an IP address.';
  if (preg_match('/^[0-9.]+$|^0x|^[0-9]+$/i', $host)) return 'Please enter a domain name, not an IP address.';
  if (!preg_match('/^(?=.{1,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,62}$/', $host)) return 'Enter a valid website address.';
  if (preg_match('/(^|\.)(localhost|local|localdomain|internal|intranet|lan|home|corp|home\.arpa|test|invalid|example|onion)$/', $host)) return 'That address is not a public website.';
  if ($dns) {
    $ips = [];
    // Test-only resolver stub: honoured solely by PHP's built-in dev server (never on LiteSpeed/production).
    $stub = PHP_SAPI === 'cli-server' ? json_decode((string) getenv('SCAN_TEST_DNS'), true) : null;
    if (is_array($stub) && isset($stub[$host])) $ips = (array) $stub[$host];
    else foreach ((@dns_get_record($host, DNS_A) ?: []) as $r) if (isset($r['ip'])) $ips[] = $r['ip'];
    if (!is_array($stub) || !isset($stub[$host])) foreach ((@dns_get_record($host, DNS_AAAA) ?: []) as $r) if (isset($r['ipv6'])) $ips[] = $r['ipv6'];
    if (!$ips) { $g = @gethostbynamel($host); if ($g) $ips = $g; }
    if (!$ips) return 'That domain could not be found.';
    foreach ($ips as $ip) if (!scan_ip_public($ip)) return 'That address is not a public website.';
  }
  $path = $p['path'] ?? '/'; $qs = isset($p['query']) ? '?' . $p['query'] : '';
  return ['url' => $scheme . '://' . $host . (isset($p['port']) && !in_array((int) $p['port'], [80, 443], true) ? '' : '') . $path . $qs];
}
