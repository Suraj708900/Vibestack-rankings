<?php
// Shared helpers for the free AI Website Audit assistant (audit-chat.php) and the optional real scan (scan.php).
// Private config: <private dir>/audit-chat.php (same private dir as config.php: outside webroot if available,
// otherwise _data/ which .htaccess denies). The API key never leaves the server: not in JS, logs or responses.
if (!defined('VS_API')) { http_response_code(404); exit; }

const AC_PLACEHOLDER = 'PASTE_SERVER_SIDE_API_KEY_HERE';
const AC_DEFAULTS = [
  'enabled' => true,             // kill switch: false = chat paused (honest message, no AI calls)
  'base_url' => '',              // OpenAI-compatible base URL, e.g. https://generativelanguage.googleapis.com/v1beta/openai
  'model' => '',
  'api_key' => AC_PLACEHOLDER,
  'free_per_day' => 10,          // per browser session (cookie) per day; ₹0, never charged
  'per_ip_per_day' => 10,        // per IP (IPv6: per /64) per day
  'per_net_per_day' => 40,       // per IPv4 /24 or IPv6 /48 per day (stops one network draining the global cap)
  'global_per_day' => 300,       // whole-site daily ceiling (operator cost control)
  'cooldown_seconds' => 8,
  'burst_max' => 5, 'burst_window' => 600,
  'timeout_seconds' => 25, 'max_tokens' => 600, 'temperature' => 0.3,
  'paid_services_url' => '/hire-me',
  // optional real scan (Google PageSpeed Insights). Disabled unless enabled AND a key is set.
  'scan_enabled' => false, 'psi_key' => '', 'psi_base_url' => 'https://www.googleapis.com/pagespeedonline/v5/runPagespeed',
  'scan_per_ip_per_day' => 3, 'scan_global_per_day' => 100, 'scan_cooldown_seconds' => 20, 'scan_cache_hours' => 6, 'scan_timeout_seconds' => 60,
];

function ac_cfg(): array {
  static $c = null; if ($c !== null) return $c;
  $f = getenv('AUDIT_CHAT_CONFIG') ?: vs_private_dir() . '/audit-chat.php';
  if (is_file($f) && function_exists('opcache_invalidate')) @opcache_invalidate($f, false); // kill switch / key edits apply immediately
  $u = is_file($f) ? (require $f) : [];
  return $c = array_merge(AC_DEFAULTS, is_array($u) ? $u : []);
}
function ac_int(string $k, int $min, int $max): int { return max($min, min($max, (int) (ac_cfg()[$k] ?? AC_DEFAULTS[$k]))); }
function ac_key_ok(string $k): bool { return $k !== '' && $k !== AC_PLACEHOLDER && !str_starts_with($k, 'PASTE_') && strlen($k) >= 8; }
// Upstream base URL: https only; plain http allowed only to 127.0.0.1 (local test mocks).
function ac_base_ok(string $u): bool {
  $p = parse_url($u); if (!$p || empty($p['host']) || isset($p['user']) || isset($p['query'])) return false;
  return ($p['scheme'] ?? '') === 'https' || (($p['scheme'] ?? '') === 'http' && $p['host'] === '127.0.0.1');
}
function ac_configured(): bool { $c = ac_cfg(); return ac_key_ok((string) $c['api_key']) && ac_base_ok((string) $c['base_url']) && trim((string) $c['model']) !== ''; }

// Day boundary in IST (site audience is India): quotas reset at 00:00 Asia/Kolkata.
function ac_day(): string { return (new DateTimeImmutable('now', new DateTimeZone('Asia/Kolkata')))->format('Y-m-d'); }

// Client IP. Verified on preview (2026-10-27, harmless diagnostic, removed): Hostinger's edge (hcdn -> LiteSpeed) sets
// REMOTE_ADDR to the real connecting client and appends it as the RIGHT-most X-Forwarded-For entry; a client-sent
// X-Forwarded-For / X-Real-IP does NOT change REMOTE_ADDR, and CF-Connecting-IP is absent. So REMOTE_ADDR is used.
// A forwarded header is trusted ONLY when REMOTE_ADDR itself is a Cloudflare proxy (official ranges:
// https://www.cloudflare.com/ips-v4 and https://www.cloudflare.com/ips-v6, fetched 2026-10-27), i.e. if the site is
// ever put behind Cloudflare. Clients behind rotating egress (VPN/WARP/CGNAT) can change IP per request; for them the
// signed session cookie (required on POST), per-session cooldown/burst and the global cap are the primary defence.
const AC_CF_RANGES = ['173.245.48.0/20', '103.21.244.0/22', '103.22.200.0/22', '103.31.4.0/22', '141.101.64.0/18', '108.162.192.0/18',
  '190.93.240.0/20', '188.114.96.0/20', '197.234.240.0/22', '198.41.128.0/17', '162.158.0.0/15', '104.16.0.0/13', '104.24.0.0/14',
  '172.64.0.0/13', '131.0.72.0/22', '2400:cb00::/32', '2606:4700::/32', '2803:f800::/32', '2405:b500::/32', '2405:8100::/32',
  '2a06:98c0::/29', '2c0f:f248::/32'];
function ac_in_cidr(string $bin, string $cidr): bool {
  [$net, $len] = explode('/', $cidr); $nb = @inet_pton($net); $len = (int) $len;
  if ($nb === false || strlen($nb) !== strlen($bin)) return false;
  $bytes = intdiv($len, 8); $bits = $len % 8;
  if (substr($bin, 0, $bytes) !== substr($nb, 0, $bytes)) return false;
  if ($bits === 0) return true;
  $mask = (0xFF << (8 - $bits)) & 0xFF;
  return (ord($bin[$bytes]) & $mask) === (ord($nb[$bytes]) & $mask);
}
function ac_client_ip(): string {
  $ra = (string) ($_SERVER['REMOTE_ADDR'] ?? '0.0.0.0'); $rb = @inet_pton($ra);
  if ($rb === false) return '0.0.0.0';
  $cf = trim((string) ($_SERVER['HTTP_CF_CONNECTING_IP'] ?? ''));
  if ($cf !== '' && @inet_pton($cf) !== false) foreach (AC_CF_RANGES as $r) if (ac_in_cidr($rb, $r)) return $cf;
  return $ra;
}
function ac_ip_keys(): array {
  $bin = @inet_pton(ac_client_ip());
  if ($bin === false) $bin = "\0\0\0\0";
  if (strlen($bin) === 16) { $one = substr($bin, 0, 8); $net = substr($bin, 0, 6); } // IPv6: /64 = one user, /48 = network
  else { $one = $bin; $net = substr($bin, 0, 3); }                                   // IPv4: /32, /24
  $s = vs_secret();
  return [substr(hash_hmac('sha256', 'ip|' . $one, $s), 0, 24), substr(hash_hmac('sha256', 'net|' . $net, $s), 0, 24)];
}
// Existing valid signed session id, or null (POST requires one: it is minted by the widget's GET).
function ac_session_existing(): ?string {
  $c = (string) ($_COOKIE['aiuf_ac'] ?? '');
  if (preg_match('/^([a-f0-9]{32})\.([a-f0-9]{16})$/', $c, $m) && hash_equals(substr(hash_hmac('sha256', $m[1], vs_secret()), 0, 16), $m[2])) return $m[1];
  return null;
}
// Signed anonymous session id cookie (HttpOnly, SameSite=Strict, /api/ only). Not personal data; just a counter key.
function ac_session(): string {
  $s = vs_secret(); $c = (string) ($_COOKIE['aiuf_ac'] ?? '');
  if (preg_match('/^([a-f0-9]{32})\.([a-f0-9]{16})$/', $c, $m) && hash_equals(substr(hash_hmac('sha256', $m[1], $s), 0, 16), $m[2])) return $m[1];
  $id = bin2hex(random_bytes(16));
  $secure = (($_SERVER['HTTPS'] ?? '') !== '' && $_SERVER['HTTPS'] !== 'off') || ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https';
  header('Set-Cookie: aiuf_ac=' . $id . '.' . substr(hash_hmac('sha256', $id, $s), 0, 16) . '; Path=/api/; HttpOnly; SameSite=Strict; Max-Age=172800' . ($secure ? '; Secure' : ''), false);
  return $id;
}

function ac_send(int $code, array $obj, array $hdr = []): void {
  header('X-Content-Type-Options: nosniff'); header('Referrer-Policy: no-referrer'); header('X-Frame-Options: DENY');
  header("Content-Security-Policy: default-src 'none'; frame-ancestors 'none'");
  foreach ($hdr as $h) header($h);
  vs_send_json($code, $obj); // no-store + noindex + JSON
}
function ac_err(int $code, string $err, string $msg, array $extra = []): void { ac_send($code, ['ok' => false, 'error' => $err, 'message' => $msg] + $extra); }

// Strict same-origin: Origin header REQUIRED and must equal this host; Sec-Fetch-Site (if sent) must be same-origin.
function ac_require_same_origin(): void {
  $o = (string) ($_SERVER['HTTP_ORIGIN'] ?? '');
  if ($o === '' || !vs_same_origin()) ac_err(403, 'forbidden', 'Cross-origin requests are not allowed.');
  $sfs = (string) ($_SERVER['HTTP_SEC_FETCH_SITE'] ?? '');
  if ($sfs !== '' && $sfs !== 'same-origin') ac_err(403, 'forbidden', 'Cross-origin requests are not allowed.');
}
// JSON body: exact content type, size cap, valid UTF-8, object, only allowed keys.
function ac_json_body(array $allowed, int $maxBytes): array {
  $ct = strtolower(trim(explode(';', (string) ($_SERVER['CONTENT_TYPE'] ?? ''))[0]));
  if ($ct !== 'application/json') ac_err(415, 'bad_content_type', 'Send JSON (application/json).');
  if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > $maxBytes) ac_err(413, 'too_long', 'Request is too long.');
  $raw = (string) file_get_contents('php://input', false, null, 0, $maxBytes + 1);
  if (strlen($raw) > $maxBytes) ac_err(413, 'too_long', 'Request is too long.');
  if (!mb_check_encoding($raw, 'UTF-8')) ac_err(400, 'bad_request', 'Invalid text encoding.');
  $j = json_decode($raw, true, 6);
  if (!is_array($j) || array_is_list($j) && $j !== []) ac_err(400, 'bad_request', 'Invalid JSON.');
  foreach (array_keys($j) as $k) if (!in_array($k, $allowed, true)) ac_err(400, 'bad_request', 'Unexpected field.');
  return $j;
}
// Honeypot must be empty; "t" = ms since the widget opened (humans need > 1.2 s). Neither consumes quota.
function ac_human_check(array $b): void {
  if (isset($b['hp']) && $b['hp'] !== '') ac_err(400, 'bad_request', 'Request rejected.');
  $t = $b['t'] ?? null; if (!is_int($t) || $t < 1200) ac_err(400, 'too_fast', 'Please wait a moment and try again.');
}
function ac_clean_text($s, int $max): ?string {
  if (!is_string($s)) return null;
  $s = trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F\x{200B}-\x{200F}\x{202A}-\x{202E}\x{2066}-\x{2069}]/u', '', $s) ?? '');
  if ($s === '' || mb_strlen($s) > $max) return null; return $s;
}

// flock-protected read-modify-write of a JSON state file (one exclusive lock covers check + reserve).
function ac_locked(string $file, callable $fn) {
  $fh = fopen($file, 'c+'); if (!$fh) vs_fail500('ac lock open');
  @chmod($file, 0600);
  if (!flock($fh, LOCK_EX)) { fclose($fh); vs_fail500('ac lock'); }
  try {
    $s = stream_get_contents($fh); $d = json_decode($s ?: '{}', true); if (!is_array($d)) $d = [];
    [$ret, $nd] = $fn($d);
    if ($nd !== null) { ftruncate($fh, 0); rewind($fh); fwrite($fh, json_encode($nd, JSON_UNESCAPED_SLASHES)); fflush($fh); }
    return $ret;
  } finally { flock($fh, LOCK_UN); fclose($fh); }
}
function ac_dir(string $sub): string { return vs_storage($sub); }
function ac_prune(string $dir, string $glob, int $days): void { // our own counter/cache files only (no user data)
  if (random_int(1, 50) !== 1) return;
  foreach (glob($dir . '/' . $glob) ?: [] as $f) if (filemtime($f) < time() - $days * 86400) @unlink($f);
}
// Metadata-only log: event, http code, latency. No IP, no message text, no key.
function ac_log(string $sub, string $ev, int $http = 0, int $ms = 0, array $usage = []): void {
  $row = ['ts' => gmdate('c'), 'ev' => $ev, 'http' => $http, 'ms' => $ms];
  foreach (['prompt_tokens' => 'pt', 'completion_tokens' => 'ct', 'total_tokens' => 'tt'] as $k => $a) if (isset($usage[$k]) && is_int($usage[$k])) $row[$a] = $usage[$k]; // counts only
  @file_put_contents(ac_dir($sub) . '/events-' . gmdate('Y-m') . '.log', json_encode($row) . "\n", FILE_APPEND | LOCK_EX);
}
