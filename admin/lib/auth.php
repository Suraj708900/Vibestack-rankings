<?php
// Users, sessions, password + TOTP + Google login, roles.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
function a_hash_pw(string $pw): string { return defined('PASSWORD_ARGON2ID') ? password_hash($pw, PASSWORD_ARGON2ID) : password_hash($pw, PASSWORD_BCRYPT, ['cost' => 12]); }
function a_pw_ok(string $pw): ?string { if (strlen($pw) < 12) return 'Password must be at least 12 characters.'; if (strlen($pw) > 200) return 'Password is too long.'; return null; }
function a_user(int $id): ?array { $u = a_q('SELECT * FROM users WHERE id=?', [$id])->fetch(); return $u ?: null; }
function a_user_by_email(string $e): ?array { $u = a_q('SELECT * FROM users WHERE email=?', [a_norm_email($e)])->fetch(); return $u ?: null; }
function a_public_user(array $u): array { return ['id' => (int) $u['id'], 'email' => $u['email'], 'name' => $u['name'], 'role' => $u['role'], 'totp_enabled' => (bool) $u['totp_enabled'], 'disabled' => (bool) $u['disabled'], 'created' => (int) $u['created'], 'locked_until' => (int) $u['locked_until']]; }
function a_can(?array $u, string $perm): bool { return $u && !$u['disabled'] && in_array($u['role'], A_PERMS[$perm] ?? [], true); }

function a_session_create(array $u, bool $mfa, string $method): void {
  $tok = a_token(32); $now = a_now(); $ttl = $mfa ? A_SESSION_TTL : A_PENDING_TTL;
  a_q('INSERT INTO sessions(id,user_id,csrf,mfa,method,created,last_seen,expires,ip,ua) VALUES(?,?,?,?,?,?,?,?,?,?)', [hash('sha256', $tok), $u['id'], a_token(24), $mfa ? 1 : 0, $method, $now, $now, $now + $ttl, a_ip(), a_ua()]);
  a_cookie($tok, $ttl);
}
// Current session row joined with its user, or null. $full=false also returns 2FA-pending sessions.
function a_session(bool $full = true): ?array {
  static $cache = []; $k = $full ? 1 : 0; if (array_key_exists($k, $cache)) return $cache[$k];
  $tok = (string) ($_COOKIE[A_COOKIE] ?? ''); if ($tok === '' || strlen($tok) > 100) return $cache[$k] = null;
  $s = a_q('SELECT * FROM sessions WHERE id=?', [hash('sha256', $tok)])->fetch(); $now = a_now();
  if (!$s || $s['revoked'] || $s['expires'] < $now || ($s['mfa'] && $s['last_seen'] < $now - A_IDLE_TTL)) return $cache[$k] = null;
  $u = a_user((int) $s['user_id']); if (!$u || $u['disabled']) return $cache[$k] = null;
  if ($full && !$s['mfa']) return $cache[$k] = null;
  if ($now - (int) $s['last_seen'] > 60) a_q('UPDATE sessions SET last_seen=? WHERE id=?', [$now, $s['id']]);
  $s['user'] = $u; return $cache[$k] = $s;
}
function a_session_upgrade(array $s): void { // after 2FA: rotate the session id, mark full
  a_q('UPDATE sessions SET revoked=1 WHERE id=?', [$s['id']]); a_session_create($s['user'], true, $s['method'] . '+totp');
}
function a_csrf_ok(array $s): bool { $h = (string) ($_SERVER['HTTP_X_CSRF_TOKEN'] ?? ''); return $h !== '' && hash_equals((string) $s['csrf'], $h); }

function a_fail_login(?array $u, string $email, string $method, string $why): void {
  if ($u) { $f = (int) $u['failed'] + 1; $lock = $f >= A_LOCK_AFTER ? a_now() + A_LOCK_SECS : (int) $u['locked_until'];
    a_q('UPDATE users SET failed=?, locked_until=? WHERE id=?', [$f >= A_LOCK_AFTER ? 0 : $f, $lock, $u['id']]);
    if ($f >= A_LOCK_AFTER) { a_audit($u, 'account.locked', "after $f failed attempts ($method)"); $why .= '+locked'; } }
  a_history($email, $u ? (int) $u['id'] : null, $method, $why);
}
function a_recovery_new(): array { $plain = []; $hashes = []; for ($i = 0; $i < 10; $i++) { $c = strtoupper(bin2hex(random_bytes(5))); $c = substr($c, 0, 5) . '-' . substr($c, 5); $plain[] = $c; $hashes[] = hash('sha256', $c); } return [$plain, $hashes]; }
function a_recovery_use(array $u, string $code): bool {
  $code = strtoupper(trim($code)); if (!preg_match('/^[0-9A-F]{5}-[0-9A-F]{5}$/', $code)) return false;
  $list = json_decode((string) $u['recovery'], true) ?: []; $h = hash('sha256', $code);
  foreach ($list as $i => $x) if (hash_equals($x, $h)) { unset($list[$i]); a_q('UPDATE users SET recovery=? WHERE id=?', [json_encode(array_values($list)), $u['id']]); return true; }
  return false;
}
