<?php
// AIUseFlow Admin Control Center: core helpers (config, DB, HTTP, security). Not web-accessible (.htaccess deny + guard).
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }

const A_COOKIE = '__Host-aiuf_adm';
const A_SESSION_TTL = 43200;     // absolute: 12 h
const A_IDLE_TTL = 7200;         // idle: 2 h
const A_PENDING_TTL = 600;       // password ok, 2FA pending: 10 min
const A_LOCK_AFTER = 5;          // failed attempts before lockout
const A_LOCK_SECS = 900;         // 15 min lockout
const A_ROLES = ['owner', 'admin', 'editor'];
const A_PERMS = [
  'dashboard.view' => ['owner', 'admin', 'editor'],
  'tasks.create'   => ['owner', 'admin', 'editor'],
  'health.run'     => ['owner', 'admin'],
  'team.view'      => ['owner', 'admin'],
  'team.manage'    => ['owner'],
  'audit.view'     => ['owner'],
  'backup.view'    => ['owner', 'admin'],
  'backup.create'  => ['owner'],
  'data.refresh'   => ['owner'],
  'content.view'   => ['owner', 'admin', 'editor'],
  'content.edit'   => ['owner', 'admin', 'editor'],
  'content.publish'=> ['owner', 'admin'],   // staging publish only; production publish is a Phase 9 approval workflow
  'media.upload'   => ['owner', 'admin', 'editor'],
  'media.delete'   => ['owner', 'admin'],
];

function a_admin_root(): string { return dirname(__DIR__); }
function a_site_root(): string { return dirname(a_admin_root()); }   // preview docroot

function a_data_dir(): string {
  static $d = null; if ($d !== null) return $d;
  $c = getenv('AIUF_ADMIN_DATA') ?: '';
  if ($c === '' && ($p = strpos(a_admin_root(), '/domains/')) !== false) $c = substr(a_admin_root(), 0, $p) . (str_contains(a_admin_root(), '/public_html/preview/') ? '/admin-data' : '/admin-data-live'); // Hostinger: staging -> ~/admin-data, live -> ~/admin-data-live
  if ($c === '') { $home = getenv('HOME') ?: ($_SERVER['HOME'] ?? ''); if ($home === '' && function_exists('posix_getpwuid')) $home = (posix_getpwuid(posix_geteuid())['dir'] ?? ''); $c = rtrim($home, '/') . '/admin-data'; }
  $c = rtrim($c, '/');
  if (!is_dir($c) && !@mkdir($c, 0700, true)) a_fail('data dir missing');
  $real = realpath($c); $doc = realpath((string) ($_SERVER['DOCUMENT_ROOT'] ?? '')) ?: '';
  if ($doc !== '' && $real !== false && str_starts_with($real . '/', rtrim($doc, '/') . '/')) a_fail('data dir must be outside the web root');
  return $d = $real ?: $c;
}
function a_cfg(string $k, $def = null) {
  static $c = null;
  if ($c === null) { $f = a_data_dir() . '/config.php'; $c = is_file($f) ? (require $f) : []; if (!is_array($c)) $c = []; }
  return $c[$k] ?? $def;
}
function a_owner_allowlist(): array { return array_values(array_filter(array_map('a_norm_email', (array) a_cfg('OWNER_EMAILS', [])))); }
function a_fail(string $why): void { error_log('aiuf-admin: ' . $why); if (!headers_sent()) { http_response_code(500); header('Content-Type: application/json'); header('Cache-Control: no-store'); } echo json_encode(['error' => 'Server error.']); exit; }
function a_now(): int { return time(); }
function a_ip(): string { return substr((string) ($_SERVER['REMOTE_ADDR'] ?? ''), 0, 64); }
function a_ua(): string { return mb_substr((string) ($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 300); }
function a_norm_email($e): string { return strtolower(trim((string) $e)); }
function a_valid_email(string $e): bool { return strlen($e) <= 254 && (bool) filter_var($e, FILTER_VALIDATE_EMAIL); }
function a_b64u(string $s): string { return rtrim(strtr(base64_encode($s), '+/', '-_'), '='); }
function a_b64u_dec(string $s) { $r = strlen($s) % 4; if ($r) $s .= str_repeat('=', 4 - $r); return base64_decode(strtr($s, '-_', '+/'), true); }
function a_token(int $bytes = 32): string { return a_b64u(random_bytes($bytes)); }

function a_db(): PDO {
  static $db = null; if ($db) return $db;
  $f = a_data_dir() . '/admin.sqlite'; $new = !is_file($f);
  $db = new PDO('sqlite:' . $f, null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
  if ($new) @chmod($f, 0600);
  $db->exec('PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000; PRAGMA foreign_keys=ON;');
  $db->exec(<<<SQL
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL DEFAULT '', role TEXT NOT NULL CHECK(role IN ('owner','admin','editor')),
  pw_hash TEXT NOT NULL DEFAULT '', totp_secret TEXT NOT NULL DEFAULT '', totp_enabled INTEGER NOT NULL DEFAULT 0, totp_last INTEGER NOT NULL DEFAULT 0, recovery TEXT NOT NULL DEFAULT '[]',
  failed INTEGER NOT NULL DEFAULT 0, locked_until INTEGER NOT NULL DEFAULT 0, disabled INTEGER NOT NULL DEFAULT 0, google_sub TEXT NOT NULL DEFAULT '', created INTEGER NOT NULL, updated INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS sessions (id TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE, csrf TEXT NOT NULL, mfa INTEGER NOT NULL DEFAULT 0, method TEXT NOT NULL DEFAULT 'password',
  created INTEGER NOT NULL, last_seen INTEGER NOT NULL, expires INTEGER NOT NULL, ip TEXT NOT NULL DEFAULT '', ua TEXT NOT NULL DEFAULT '', revoked INTEGER NOT NULL DEFAULT 0, mfa_fail INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS login_history (id INTEGER PRIMARY KEY, ts INTEGER NOT NULL, email TEXT NOT NULL DEFAULT '', user_id INTEGER, ip TEXT NOT NULL DEFAULT '', ua TEXT NOT NULL DEFAULT '', method TEXT NOT NULL, result TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY, ts INTEGER NOT NULL, user_id INTEGER, email TEXT NOT NULL DEFAULT '', action TEXT NOT NULL, detail TEXT NOT NULL DEFAULT '', ip TEXT NOT NULL DEFAULT '');
CREATE TABLE IF NOT EXISTS rate (bucket TEXT NOT NULL, ts INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS rate_b ON rate(bucket, ts);
CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, created INTEGER NOT NULL, created_by INTEGER, title TEXT NOT NULL, detail TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'queued', run_at INTEGER, progress INTEGER NOT NULL DEFAULT 0, updated INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS health_runs (id INTEGER PRIMARY KEY, ts INTEGER NOT NULL, user_id INTEGER, passed INTEGER NOT NULL, total INTEGER NOT NULL, ms INTEGER NOT NULL, results TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS invites (token_hash TEXT PRIMARY KEY, email TEXT NOT NULL, role TEXT NOT NULL, created INTEGER NOT NULL, expires INTEGER NOT NULL, created_by INTEGER, used INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS snapshots (id INTEGER PRIMARY KEY, ts INTEGER NOT NULL, user_id INTEGER, path TEXT NOT NULL, bytes INTEGER NOT NULL, sha256 TEXT NOT NULL, files INTEGER NOT NULL, verified INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS settings (k TEXT PRIMARY KEY, v TEXT NOT NULL);
SQL);
  return $db;
}
function a_q(string $sql, array $p = []): PDOStatement { $s = a_db()->prepare($sql); $s->execute($p); return $s; }
function a_setting(string $k, ?string $set = null): ?string {
  if ($set !== null) { a_q('INSERT INTO settings(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v', [$k, $set]); return $set; }
  $v = a_q('SELECT v FROM settings WHERE k=?', [$k])->fetchColumn(); return $v === false ? null : (string) $v;
}
function a_audit(?array $u, string $action, string $detail = ''): void {
  a_q('INSERT INTO audit(ts,user_id,email,action,detail,ip) VALUES(?,?,?,?,?,?)', [a_now(), $u['id'] ?? null, $u['email'] ?? '', $action, mb_substr($detail, 0, 500), a_ip()]);
}
function a_history(string $email, ?int $uid, string $method, string $result): void {
  a_q('INSERT INTO login_history(ts,email,user_id,ip,ua,method,result) VALUES(?,?,?,?,?,?,?)', [a_now(), mb_substr($email, 0, 254), $uid, a_ip(), a_ua(), $method, $result]);
}
// Sliding-window limiter. Returns true when the bucket is over the limit (and records the hit otherwise).
function a_rate_limited(string $bucket, int $max, int $window): bool {
  $now = a_now(); a_q('DELETE FROM rate WHERE ts < ?', [$now - 86400]);
  $n = (int) a_q('SELECT COUNT(*) FROM rate WHERE bucket=? AND ts>?', [$bucket, $now - $window])->fetchColumn();
  if ($n >= $max) return true;
  a_q('INSERT INTO rate(bucket,ts) VALUES(?,?)', [$bucket, $now]); return false;
}

// ---- HTTP ----
function a_security_headers(): void {
  header('X-Robots-Tag: noindex, nofollow, noarchive');
  header('Cache-Control: no-store, max-age=0'); header('Pragma: no-cache');
  header('X-Content-Type-Options: nosniff'); header('X-Frame-Options: DENY'); header('Referrer-Policy: same-origin');
  header("Content-Security-Policy: default-src 'self'; script-src 'self' https://analytics.ahrefs.com https://www.googletagmanager.com https://*.googletagmanager.com https://www.google-analytics.com https://*.google-analytics.com https://*.analytics.google.com https://accounts.google.com/gsi/client; style-src 'self' 'unsafe-inline' https://accounts.google.com/gsi/style; img-src 'self' data: https:; connect-src 'self' https://analytics.ahrefs.com https://www.googletagmanager.com https://*.googletagmanager.com https://www.google-analytics.com https://*.google-analytics.com https://*.analytics.google.com https://accounts.google.com/gsi/; frame-src 'self' https://www.googletagmanager.com https://*.googletagmanager.com https://accounts.google.com/gsi/; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; object-src 'none'");
  header('Permissions-Policy: camera=(), geolocation=(), payment=(), microphone=(self)');
}
function a_json(int $code, $obj): void { if (!headers_sent()) { http_response_code($code); header('Content-Type: application/json; charset=utf-8'); } echo json_encode($obj, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE); exit; }
function a_method(): string { return strtoupper((string) ($_SERVER['REQUEST_METHOD'] ?? 'GET')); }
function a_body(): array {
  $ct = (string) ($_SERVER['CONTENT_TYPE'] ?? ''); if (stripos($ct, 'application/json') !== 0) return [];
  $raw = file_get_contents('php://input', false, null, 0, 4194304); $j = json_decode((string) $raw, true); return is_array($j) ? $j : [];
}
// Every POST must come from our own origin (Origin header required) and carry a JSON body.
function a_origin_ok(): bool {
  $o = (string) ($_SERVER['HTTP_ORIGIN'] ?? ''); if ($o === '') return false;
  $p = parse_url($o); if (!$p || empty($p['host'])) return false;
  $host = strtolower($p['host'] . (isset($p['port']) ? ':' . $p['port'] : ''));
  $allow = (array) a_cfg('ALLOWED_ORIGINS', []);
  if ($allow) return in_array(strtolower(rtrim($o, '/')), array_map(fn($x) => strtolower(rtrim((string) $x, '/')), $allow), true);
  return $host === strtolower((string) ($_SERVER['HTTP_HOST'] ?? ''));
}
function a_cookie(string $val, int $age): void {
  header('Set-Cookie: ' . A_COOKIE . '=' . $val . '; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=' . $age, false);
}
