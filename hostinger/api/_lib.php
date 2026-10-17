<?php
// Shared helpers for the Hostinger (PHP) port of the Vercel functions in /api. Not web-accessible (.htaccess deny + guard).
if (!defined('VS_API')) { http_response_code(404); exit; }
const VS_COOKIE = 'vs_session';
const VS_MAX_AGE = 2592000; // 30 days
const VS_ORDER_RE = '/^VS[0-9A-Z]{6,14}$/';
function vs_support(): string { $e = (string) vs_cfg('SUPPORT_EMAIL'); return $e !== '' ? 'Email ' . $e : 'Contact us via aiuseflow.com'; }

function vs_private_dir(): string {
  static $d = null; if ($d !== null) return $d;
  $pub = dirname(__DIR__);
  $cands = array_filter([getenv('VS_PRIVATE_DIR') ?: null, dirname($pub) . '/private', $pub . '/_data', $pub . '/_private']);
  foreach ($cands as $c) if (is_file($c . '/config.php')) return $d = rtrim($c, '/');
  vs_fail500('private dir/config.php not found');
}
function vs_cfg(string $k, $def = '') {
  static $c = null;
  if ($c === null) { $c = require vs_private_dir() . '/config.php'; if (!is_array($c)) $c = []; }
  return $c[$k] ?? $def;
}
function vs_fail500(string $why): void { error_log('vs: ' . $why); http_response_code(500); header('Content-Type: application/json'); header('Cache-Control: no-store'); echo json_encode(['error' => 'Server error.']); exit; }
function vs_storage(string $sub = ''): string {
  $d = vs_private_dir() . '/storage' . ($sub !== '' ? '/' . $sub : '');
  if (!is_dir($d) && !@mkdir($d, 0700, true) && !is_dir($d)) vs_fail500('cannot create ' . $sub);
  return $d;
}
function vs_public_dir(): string { return dirname(__DIR__); }
function vs_read_json_file(string $p) { $s = @file_get_contents($p); if ($s === false) return null; $j = json_decode($s, true); return is_array($j) ? $j : null; }
function vs_write_json_file(string $p, array $v, bool $overwrite = true): bool {
  if (!$overwrite && file_exists($p)) return false;
  $tmp = $p . '.' . bin2hex(random_bytes(4)) . '.tmp';
  if (file_put_contents($tmp, json_encode($v, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE), LOCK_EX) === false) return false;
  @chmod($tmp, 0600);
  if (!$overwrite) { // atomic create-if-absent without link() (disabled on some shared hosts)
    @unlink($tmp); $fh = @fopen($p, 'x'); if (!$fh) return false;
    flock($fh, LOCK_EX); $ok = fwrite($fh, json_encode($v, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)) !== false; flock($fh, LOCK_UN); fclose($fh); @chmod($p, 0600); return $ok; }
  return rename($tmp, $p);
}

// ---- request / response ----
function vs_method(): string { return strtoupper($_SERVER['REQUEST_METHOD'] ?? 'GET'); }
function vs_body(): array {
  static $b = null; if ($b !== null) return $b;
  $raw = (string) file_get_contents('php://input', false, null, 0, 6000000);
  $j = json_decode($raw, true);
  if (is_array($j)) return $b = $j;
  if ($_POST) return $b = $_POST;
  parse_str($raw, $q); return $b = is_array($q) ? $q : [];
}
function vs_send_json(int $code, $obj, bool $private = true): void {
  if ($private) { header('Cache-Control: no-store'); header('X-Robots-Tag: noindex'); }
  http_response_code($code); header('Content-Type: application/json; charset=utf-8');
  echo json_encode($obj, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE); exit;
}
function vs_raw_json(int $code, $obj): void { vs_send_json($code, $obj, false); }
function vs_same_origin(): bool {
  $o = $_SERVER['HTTP_ORIGIN'] ?? ''; if ($o === '') return true;
  $h = parse_url($o); if (!$h || empty($h['host'])) return false;
  $host = $h['host'] . (isset($h['port']) ? ':' . $h['port'] : '');
  return strtolower($host) === strtolower($_SERVER['HTTP_HOST'] ?? '');
}
function vs_ip(): string { return (string) ($_SERVER['REMOTE_ADDR'] ?? 'x'); }
function vs_is_bot(): bool { return (bool) preg_match('/bot|crawl|spider|preview|headless/i', (string) ($_SERVER['HTTP_USER_AGENT'] ?? '')); }

// ---- crypto ----
function vs_secret(): string { $s = (string) vs_cfg('AUTH_SECRET'); if (strlen($s) < 32) vs_fail500('AUTH_SECRET missing'); return $s; }
function vs_b64u(string $s): string { return rtrim(strtr(base64_encode($s), '+/', '-_'), '='); }
function vs_b64u_dec(string $s) { return base64_decode(strtr($s, '-_', '+/'), true); }
function vs_hmac(string $s): string { return vs_b64u(hash_hmac('sha256', $s, vs_secret(), true)); }
function vs_sign_payload(array $d, string $prefix = ''): string { $p = vs_b64u(json_encode($d)); return $p . '.' . vs_hmac($prefix . $p); }
function vs_verify_payload(string $t, string $prefix = ''): ?array {
  $parts = explode('.', $t); if (count($parts) !== 2 || $parts[0] === '' || $parts[1] === '') return null;
  if (!hash_equals(vs_hmac($prefix . $parts[0]), $parts[1])) return null;
  $j = json_decode((string) vs_b64u_dec($parts[0]), true);
  return (is_array($j) && ($j['exp'] ?? 0) > time()) ? $j : null;
}
function vs_hash_password(string $pw): string { return defined('PASSWORD_ARGON2ID') ? password_hash($pw, PASSWORD_ARGON2ID) : password_hash($pw, PASSWORD_BCRYPT, ['cost' => 12]); }
// bcrypt truncates at 72 bytes: pre-hash long passwords so the full input counts (applied consistently on hash + verify).
function vs_pw_input(string $pw): string { return defined('PASSWORD_ARGON2ID') ? $pw : (strlen($pw) > 72 ? base64_encode(hash('sha384', $pw, true)) : $pw); }
function vs_verify_password(string $pw, string $stored): bool { return $stored !== '' && password_verify(vs_pw_input($pw), $stored); }
function vs_dummy_hash(): string { static $h = null; return $h ??= vs_hash_password(bin2hex(random_bytes(12))); }

// ---- users (storage/users/<sha256(email)>.json) ----
function vs_norm_email($e): string { return strtolower(trim((string) $e)); }
function vs_valid_email(string $e): bool { return strlen($e) <= 254 && (bool) preg_match('/^[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/', $e); }
function vs_key_for(string $email): string { return hash('sha256', $email); }
function vs_user_path(string $k): string { return vs_storage('users') . '/' . $k . '.json'; }
function vs_load_user(string $k): ?array { return preg_match('/^[a-f0-9]{64}$/', $k) ? vs_read_json_file(vs_user_path($k)) : null; }
function vs_save_user(array $u, bool $overwrite = true): bool { return vs_write_json_file(vs_user_path($u['k']), $u, $overwrite); }
function vs_delete_user(string $k): void { @unlink(vs_user_path($k)); }
function vs_sign_session(array $u): string { return vs_sign_payload(['k' => $u['k'], 'v' => $u['sv'] ?? 1, 'exp' => time() + VS_MAX_AGE]); }
function vs_current_user(): ?array {
  $c = (string) ($_COOKIE[VS_COOKIE] ?? ''); if ($c === '') return null;
  $s = vs_verify_payload($c); if (!$s || !is_string($s['k'] ?? null)) return null;
  $u = vs_load_user($s['k']); return ($u && ($u['sv'] ?? 1) === ($s['v'] ?? null)) ? $u : null;
}
function vs_set_cookie(string $val, int $age): void {
  header('Set-Cookie: ' . VS_COOKIE . '=' . $val . '; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=' . $age, false);
}
function vs_public_user(array $u): array { return ['name' => $u['name'], 'email' => $u['email'], 'created' => $u['created'] ?? null, 'saved' => $u['saved'] ?? [], 'has_password' => (string) ($u['pw'] ?? '') !== '', 'providers' => array_keys($u['providers'] ?? [])]; }

// ---- SQLite: events, interest, rate limits (storage/vs.sqlite) ----
function vs_db(): PDO {
  static $db = null; if ($db) return $db;
  $db = new PDO('sqlite:' . vs_storage() . '/vs.sqlite', null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
  $db->exec('PRAGMA busy_timeout=3000; PRAGMA journal_mode=WAL;
    CREATE TABLE IF NOT EXISTS ev (day TEXT NOT NULL, kind TEXT NOT NULL, type TEXT NOT NULL, id TEXT NOT NULL, ts INTEGER NOT NULL);
    CREATE INDEX IF NOT EXISTS ev_day ON ev(day);
    CREATE TABLE IF NOT EXISTS interest (id TEXT NOT NULL, ts INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS hits (k TEXT NOT NULL, ts INTEGER NOT NULL);
    CREATE INDEX IF NOT EXISTS hits_k ON hits(k, ts);
    CREATE TABLE IF NOT EXISTS subscribers (email TEXT PRIMARY KEY, ts INTEGER NOT NULL, synced INTEGER NOT NULL DEFAULT 0);
    CREATE TABLE IF NOT EXISTS contact_messages (id TEXT PRIMARY KEY, ts INTEGER NOT NULL, name TEXT NOT NULL, email TEXT NOT NULL, subject TEXT NOT NULL, body TEXT NOT NULL, lang TEXT NOT NULL DEFAULT \'en\', ip_hash TEXT NOT NULL, ua TEXT NOT NULL DEFAULT \'\', mailed INTEGER NOT NULL DEFAULT 0, status TEXT NOT NULL DEFAULT \'new\');
    CREATE INDEX IF NOT EXISTS contact_ts ON contact_messages(ts);');
  return $db;
}
function vs_log_event(string $kind, string $type, string $id): void {
  if (vs_cfg('STAGING')) return; // preview.aiuseflow.com: never write analytics
  $st = vs_db()->prepare('INSERT INTO ev(day,kind,type,id,ts) VALUES(?,?,?,?,?)');
  $st->execute([gmdate('Y-m-d'), $kind, $type, $id, (int) (microtime(true) * 1000)]);
}
// Per-IP sliding window persisted in SQLite (stronger than the per-instance memory map on Vercel).
function vs_rate_limited(string $bucket, int $max, int $windowSec): bool {
  try {
    $db = vs_db(); $k = $bucket . ':' . vs_ip(); $now = time();
    $db->prepare('DELETE FROM hits WHERE ts < ?')->execute([$now - 86400]);
    $db->prepare('INSERT INTO hits(k,ts) VALUES(?,?)')->execute([$k, $now]);
    $st = $db->prepare('SELECT COUNT(*) FROM hits WHERE k=? AND ts>=?'); $st->execute([$k, $now - $windowSec]);
    return (int) $st->fetchColumn() > $max;
  } catch (Throwable $e) { error_log('vs rate: ' . $e->getMessage()); return false; }
}

// ---- orders (storage/orders/<id>.json) + products ----
function vs_products_cfg(): array { static $c = null; return $c ??= (vs_read_json_file(vs_public_dir() . '/data/products-config.json') ?? ['products' => [], 'download_hours' => 72]); }
function vs_order_path(string $id): string { return vs_storage('orders') . '/' . $id . '.json'; }
function vs_load_order(string $id): ?array { return preg_match(VS_ORDER_RE, $id) ? vs_read_json_file(vs_order_path($id)) : null; }
function vs_save_order(array $o, bool $overwrite): bool { return vs_write_json_file(vs_order_path($o['id']), $o, $overwrite); }
function vs_delete_order(string $id): void { if (preg_match(VS_ORDER_RE, $id)) @unlink(vs_order_path($id)); }
function vs_list_orders(): array {
  $out = [];
  foreach (array_slice(glob(vs_storage('orders') . '/VS*.json') ?: [], 0, 2000) as $f) { $o = vs_read_json_file($f); if ($o && preg_match(VS_ORDER_RE, (string) ($o['id'] ?? ''))) $out[] = $o; }
  usort($out, fn($a, $b) => strcmp((string) $b['created'], (string) $a['created'])); return $out;
}
function vs_make_token(array $o, int $hours): string { return vs_sign_payload(['o' => $o['id'], 'f' => $o['file'], 'exp' => time() + $hours * 3600], 'dl:'); }
function vs_read_token($t): ?array { return is_string($t) ? vs_verify_payload($t, 'dl:') : null; }
function vs_product_file(string $f): ?string { // maps "products/<name>.zip" to the private products dir
  if (!preg_match('#^products/[A-Za-z0-9._/-]{1,200}$#', $f) || str_contains($f, '..')) return null;
  return vs_private_dir() . '/' . $f;
}
function vs_is_admin(): bool {
  $want = (string) vs_cfg('ADMIN_TOKEN'); if (strlen($want) < 24) return false;
  $h = (string) ($_SERVER['HTTP_AUTHORIZATION'] ?? $_SERVER['REDIRECT_HTTP_AUTHORIZATION'] ?? '');
  if ($h === '' && function_exists('getallheaders')) foreach (getallheaders() as $k => $v) if (strcasecmp($k, 'Authorization') === 0) $h = (string) $v;
  $got = (string) preg_replace('/^Bearer\s+/i', '', $h);
  return hash_equals(hash('sha256', $want), hash('sha256', $got));
}
function vs_site_url(): string { $u = rtrim((string) vs_cfg('SITE_URL'), '/'); return $u !== '' ? $u : 'https://' . ($_SERVER['HTTP_HOST'] ?? 'aiuseflow.com'); }

// ---- Resend HTTPS API via curl ----
function vs_resend(string $path, array $payload): array {
  $key = (string) vs_cfg('RESEND_API_KEY'); if ($key === '') return [0, null];
  $ch = curl_init('https://api.resend.com' . $path);
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15, CURLOPT_CONNECTTIMEOUT => 8,
    CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $key, 'Content-Type: application/json', 'User-Agent: aiuseflow-php/1'],
    CURLOPT_POSTFIELDS => json_encode($payload)]);
  $r = curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
  return [$code, $r === false ? null : $r];
}
function vs_iso_now(): string { $t = microtime(true); return gmdate('Y-m-d\TH:i:s', (int) $t) . sprintf('.%03dZ', (int) (($t - floor($t)) * 1000)); }
// mbstring is optional on some shared hosts: minimal UTF-8 fallbacks
if (!function_exists('mb_substr')) { function mb_substr($s, $start, $len = null) { $a = preg_split('//u', (string) $s, -1, PREG_SPLIT_NO_EMPTY) ?: []; return implode('', array_slice($a, $start, $len)); } }
if (!function_exists('mb_strlen')) { function mb_strlen($s) { return (int) preg_match_all('/./us', (string) $s); } }
