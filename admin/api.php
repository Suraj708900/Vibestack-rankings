<?php
// Single JSON API for the admin center. All state-changing calls: POST + same Origin + X-CSRF-Token (when signed in).
declare(strict_types=1);
require __DIR__ . '/lib/bootstrap.php';
a_security_headers();
if (empty($_SERVER['HTTPS']) && getenv('AIUF_TEST') !== '1') a_json(400, ['error' => 'HTTPS required.']);
$act = (string) ($_GET['a'] ?? ''); $m = a_method(); $in = a_body();
try {
if ($m === 'POST' && !a_origin_ok()) { a_audit(null, 'csrf.origin_rejected', $act); a_json(403, ['error' => 'Request origin not allowed.']); }
$setupFile = a_data_dir() . '/setup-token';
$setupOpen = is_file($setupFile) && a_setting('setup_done') !== '1' && (int) a_q("SELECT COUNT(*) FROM users WHERE role='owner'")->fetchColumn() === 0;

// ---------- public (no session) ----------
if ($act === 'status' && $m === 'GET') {
  $s = a_session(false); $gid = (string) a_cfg('GOOGLE_CLIENT_ID', '');
  $o = ['setup_open' => $setupOpen, 'google_client_id' => $gid !== '' ? $gid : null, 'google_configured' => $gid !== ''];
  if ($s) { $o['user'] = a_public_user($s['user']); $o['mfa'] = (bool) $s['mfa']; $o['csrf'] = $s['csrf']; $o['need'] = $s['mfa'] ? null : ($s['user']['totp_enabled'] ? 'totp' : 'enroll');
    if ($s['mfa']) $o['perms'] = array_values(array_filter(array_keys(A_PERMS), fn($p) => a_can($s['user'], $p))); }
  a_json(200, $o);
}
if ($m !== 'POST' && !in_array($act, ['stats', 'search', 'tasks', 'health', 'team', 'sessions', 'history', 'audit', 'backups', 'notifications'], true) && !in_array($act, A_CONTENT_GET, true)) a_json(405, ['error' => 'Method not allowed.']);

if ($act === 'setup') {
  if (!$setupOpen) a_json(410, ['error' => 'Setup is closed.']);
  if (a_rate_limited('setup:' . a_ip(), 5, 900)) a_json(429, ['error' => 'Too many attempts. Try again in 15 minutes.']);
  $tok = trim((string) ($in['token'] ?? '')); $real = trim((string) file_get_contents($setupFile));
  if ($real === '' || !hash_equals($real, $tok)) { a_audit(null, 'setup.bad_token'); a_json(403, ['error' => 'Setup token is not valid.']); }
  $email = a_norm_email($in['email'] ?? ''); $pw = (string) ($in['password'] ?? ''); $name = mb_substr(trim((string) ($in['name'] ?? '')), 0, 80);
  if (!a_valid_email($email)) a_json(422, ['error' => 'Enter a valid email.']);
  if (!in_array($email, a_owner_allowlist(), true)) a_json(422, ['error' => 'This email is not on the owner allowlist.']);
  if ($e = a_pw_ok($pw)) a_json(422, ['error' => $e]);
  $now = a_now(); a_q('INSERT INTO users(email,name,role,pw_hash,created,updated) VALUES(?,?,?,?,?,?)', [$email, $name, 'owner', a_hash_pw($pw), $now, $now]);
  $u = a_user_by_email($email); a_setting('setup_done', '1'); @unlink($setupFile);
  a_audit($u, 'setup.owner_created', 'setup closed'); a_history($email, (int) $u['id'], 'setup', 'ok');
  a_session_create($u, false, 'password'); a_json(200, ['ok' => true, 'need' => 'enroll']);
}
if ($act === 'login') {
  $email = a_norm_email($in['email'] ?? ''); $pw = (string) ($in['password'] ?? '');
  if (a_rate_limited('login:' . a_ip(), 10, 900)) { a_history($email, null, 'password', 'rate_limited'); a_json(429, ['error' => 'Too many attempts. Try again in 15 minutes.']); }
  $u = a_valid_email($email) ? a_user_by_email($email) : null;
  if ($u && (int) $u['locked_until'] > a_now()) { a_history($email, (int) $u['id'], 'password', 'locked'); a_json(423, ['error' => 'Account temporarily locked after failed attempts. Try again later.']); }
  $ok = $u && !$u['disabled'] && $u['pw_hash'] !== '' && password_verify($pw, $u['pw_hash']);
  if (!$u) password_verify($pw, '$2y$12$abcdefghijklmnopqrstuuR0e8m0bFv7Jx1E0bW5Vb1Xn3e9mJxS.'); // even timing
  if (!$ok) { a_fail_login($u, $email, 'password', 'bad_credentials'); a_json(401, ['error' => 'Email or password is incorrect.']); }
  if (password_needs_rehash($u['pw_hash'], defined('PASSWORD_ARGON2ID') ? PASSWORD_ARGON2ID : PASSWORD_BCRYPT)) a_q('UPDATE users SET pw_hash=? WHERE id=?', [a_hash_pw($pw), $u['id']]);
  a_history($email, (int) $u['id'], 'password', 'password_ok');
  a_session_create($u, false, 'password'); a_json(200, ['ok' => true, 'need' => $u['totp_enabled'] ? 'totp' : 'enroll']);
}
if ($act === 'google') {
  $cid = (string) a_cfg('GOOGLE_CLIENT_ID', ''); if ($cid === '') a_json(503, ['error' => 'Google login not configured.']);
  if (a_rate_limited('login:' . a_ip(), 10, 900)) a_json(429, ['error' => 'Too many attempts. Try again in 15 minutes.']);
  $c = a_google_verify((string) ($in['credential'] ?? ''), $cid, a_google_jwks(), a_now());
  if (!$c) { a_history('', null, 'google', 'bad_token'); a_json(401, ['error' => 'Google sign-in could not be verified.']); }
  $email = a_norm_email($c['email']); $allow = array_merge(a_owner_allowlist(), array_map('a_norm_email', (array) a_cfg('GOOGLE_ALLOWED_EMAILS', [])));
  $u = a_user_by_email($email);
  if (!in_array($email, $allow, true) || !$u || $u['disabled']) { a_history($email, $u ? (int) $u['id'] : null, 'google', 'not_allowed'); a_json(403, ['error' => 'This Google account is not allowed.']); }
  if ((int) $u['locked_until'] > a_now()) { a_history($email, (int) $u['id'], 'google', 'locked'); a_json(423, ['error' => 'Account temporarily locked. Try again later.']); }
  if ($u['google_sub'] !== '' && !hash_equals($u['google_sub'], (string) $c['sub'])) { a_history($email, (int) $u['id'], 'google', 'sub_mismatch'); a_json(403, ['error' => 'This Google account is not allowed.']); }
  if ($u['google_sub'] === '') a_q('UPDATE users SET google_sub=? WHERE id=?', [(string) $c['sub'], $u['id']]);
  a_history($email, (int) $u['id'], 'google', 'google_ok'); a_session_create($u, false, 'google'); a_json(200, ['ok' => true, 'need' => $u['totp_enabled'] ? 'totp' : 'enroll']);
}
if ($act === 'accept-invite') {
  if (a_rate_limited('invite:' . a_ip(), 10, 900)) a_json(429, ['error' => 'Too many attempts.']);
  $h = hash('sha256', (string) ($in['token'] ?? '')); $inv = a_q('SELECT * FROM invites WHERE token_hash=? AND used=0 AND expires>?', [$h, a_now()])->fetch();
  if (!$inv) a_json(410, ['error' => 'This invite link is invalid or expired.']);
  $pw = (string) ($in['password'] ?? ''); if ($e = a_pw_ok($pw)) a_json(422, ['error' => $e]);
  if (a_user_by_email($inv['email'])) a_json(409, ['error' => 'An account with this email already exists.']);
  $now = a_now(); a_q('INSERT INTO users(email,name,role,pw_hash,created,updated) VALUES(?,?,?,?,?,?)', [$inv['email'], mb_substr(trim((string) ($in['name'] ?? '')), 0, 80), $inv['role'], a_hash_pw($pw), $now, $now]);
  a_q('UPDATE invites SET used=1 WHERE token_hash=?', [$h]); $u = a_user_by_email($inv['email']); a_audit($u, 'invite.accepted', $inv['role']);
  a_session_create($u, false, 'password'); a_json(200, ['ok' => true, 'need' => 'enroll']);
}

// ---------- 2FA step (pending or full session) ----------
$s = a_session(false); if (!$s) a_json(401, ['error' => 'Not signed in.']);
if ($m === 'POST' && !a_csrf_ok($s)) { a_audit($s['user'], 'csrf.token_rejected', $act); a_json(403, ['error' => 'Security token missing or invalid. Reload the page.']); }
$u = $s['user'];
if ($act === 'logout') { a_q('UPDATE sessions SET revoked=1 WHERE id=?', [$s['id']]); a_cookie('', 0); a_audit($u, 'logout'); a_json(200, ['ok' => true]); }
$mfaFail = function () use ($s, $u) { $n = (int) $s['mfa_fail'] + 1; a_q('UPDATE sessions SET mfa_fail=? WHERE id=?', [$n, $s['id']]); a_fail_login($u, $u['email'], 'totp', 'bad_code');
  if ($n >= 5) { a_q('UPDATE sessions SET revoked=1 WHERE id=?', [$s['id']]); a_json(401, ['error' => 'Too many wrong codes. Sign in again.']); } a_json(401, ['error' => 'That code is not valid.']); };
if ($act === 'totp-start') {
  if ($u['totp_enabled'] && !$s['mfa']) a_json(409, ['error' => 'Two-factor is already set up. Enter your code.']);
  if ($u['totp_enabled']) a_json(409, ['error' => 'Two-factor is already enabled.']);
  $sec = a_b32_enc(random_bytes(20)); a_q('UPDATE users SET totp_secret=? WHERE id=?', [$sec, $u['id']]);
  a_json(200, ['secret' => $sec, 'uri' => a_totp_uri($sec, $u['email'])]);
}
if ($act === 'totp-confirm') {
  if ($u['totp_enabled'] || $u['totp_secret'] === '') a_json(409, ['error' => 'Start setup first.']);
  $step = a_totp_check($u['totp_secret'], (string) ($in['code'] ?? ''), (int) $u['totp_last']); if ($step === null) $mfaFail();
  [$plain, $hashes] = a_recovery_new();
  a_q('UPDATE users SET totp_enabled=1, totp_last=?, recovery=?, failed=0, updated=? WHERE id=?', [$step, json_encode($hashes), a_now(), $u['id']]);
  a_audit($u, '2fa.enabled'); a_history($u['email'], (int) $u['id'], 'totp', 'ok'); if (!$s['mfa']) a_session_upgrade($s);
  a_json(200, ['ok' => true, 'recovery_codes' => $plain]);
}
if ($act === 'totp-verify') {
  if ($s['mfa']) a_json(200, ['ok' => true]);
  if (!$u['totp_enabled']) a_json(409, ['error' => 'Set up two-factor first.']);
  $code = (string) ($in['code'] ?? '');
  if (str_contains($code, '-')) { if (!a_recovery_use($u, $code)) $mfaFail(); a_audit($u, '2fa.recovery_code_used'); }
  else { $step = a_totp_check($u['totp_secret'], $code, (int) $u['totp_last']); if ($step === null) $mfaFail(); a_q('UPDATE users SET totp_last=? WHERE id=?', [$step, $u['id']]); }
  a_q('UPDATE users SET failed=0 WHERE id=?', [$u['id']]); a_history($u['email'], (int) $u['id'], $s['method'] . '+totp', 'ok'); a_audit($u, 'login', $s['method']);
  a_session_upgrade($s); a_json(200, ['ok' => true]);
}

// ---------- full session required ----------
if (!$s['mfa']) a_json(403, ['error' => 'Two-factor verification required.', 'need' => $u['totp_enabled'] ? 'totp' : 'enroll']);
$need = function (string $p) use ($u) { if (!a_can($u, $p)) { a_audit($u, 'denied', $p); a_json(403, ['error' => 'Your role does not allow this.']); } };
a_content_api($act, $m, $in, $u, $need);
switch ($act) {
  case 'stats': $need('dashboard.view'); a_json(200, a_stats());
  case 'search': $need('dashboard.view'); a_json(200, ['results' => a_search((string) ($_GET['q'] ?? ''))]);
  case 'notifications': $need('dashboard.view');
    $rows = a_can($u, 'audit.view') ? a_q("SELECT ts, email, action, detail FROM audit WHERE action IN ('account.locked','csrf.origin_rejected','csrf.token_rejected','setup.bad_token','2fa.recovery_code_used','role.changed','user.disabled','session.revoked','invite.created','denied') ORDER BY id DESC LIMIT 15")->fetchAll()
      : a_q("SELECT ts, email, action, detail FROM audit WHERE user_id=? AND action IN ('2fa.recovery_code_used','role.changed','session.revoked','account.locked') ORDER BY id DESC LIMIT 15", [$u['id']])->fetchAll();
    a_json(200, ['items' => $rows]);
  case 'tasks':
    if ($m === 'POST') { $need('tasks.create'); $t = mb_substr(trim((string) ($in['title'] ?? '')), 0, 160); if ($t === '') a_json(422, ['error' => 'Task title is required.']);
      $d = mb_substr(trim((string) ($in['detail'] ?? '')), 0, 2000); $ra = isset($in['run_at']) && $in['run_at'] !== '' ? strtotime((string) $in['run_at']) : null;
      a_q('INSERT INTO tasks(created,created_by,title,detail,status,run_at,updated) VALUES(?,?,?,?,?,?,?)', [a_now(), $u['id'], $t, $d, 'queued', $ra ?: null, a_now()]); a_audit($u, 'task.created', $t); }
    $need('dashboard.view');
    a_json(200, ['tasks' => a_q('SELECT t.id, t.created, t.title, t.detail, t.status, t.run_at, t.progress, u.email AS by_email FROM tasks t LEFT JOIN users u ON u.id=t.created_by ORDER BY t.id DESC LIMIT 50')->fetchAll(), 'worker_active' => false]);
  case 'task-cancel': $need('tasks.create'); $id = (int) ($in['id'] ?? 0); $t = a_q('SELECT * FROM tasks WHERE id=?', [$id])->fetch();
    if (!$t) a_json(404, ['error' => 'Task not found.']); if ((int) $t['created_by'] !== (int) $u['id'] && !a_can($u, 'team.view')) a_json(403, ['error' => 'Your role does not allow this.']);
    a_q("UPDATE tasks SET status='cancelled', updated=? WHERE id=? AND status='queued'", [a_now(), $id]); a_audit($u, 'task.cancelled', (string) $id); a_json(200, ['ok' => true]);
  case 'health': if ($m === 'POST') { $need('health.run'); if (a_rate_limited('health:' . $u['id'], 6, 600)) a_json(429, ['error' => 'Health checks are limited to 6 per 10 minutes.']); a_audit($u, 'health.run'); a_json(200, a_health_run($u)); }
    $need('dashboard.view'); a_json(200, ['last' => a_health_last()]);
  case 'team': $need('team.view');
    $inv = a_can($u, 'team.manage') ? a_q('SELECT email, role, created, expires, used FROM invites ORDER BY created DESC LIMIT 20')->fetchAll() : [];
    a_json(200, ['users' => array_map('a_public_user', a_q('SELECT * FROM users ORDER BY id')->fetchAll()), 'invites' => $inv, 'owner_allowlist' => a_can($u, 'team.manage') ? a_owner_allowlist() : null]);
  case 'set-role': $need('team.manage'); $t = a_user((int) ($in['id'] ?? 0)); $role = (string) ($in['role'] ?? '');
    if (!$t) a_json(404, ['error' => 'User not found.']); if (!in_array($role, A_ROLES, true)) a_json(422, ['error' => 'Unknown role.']);
    if ((int) $t['id'] === (int) $u['id']) a_json(422, ['error' => 'You cannot change your own role.']);
    if ($role === 'owner' && !in_array($t['email'], a_owner_allowlist(), true)) a_json(422, ['error' => 'Owner role is limited to the owner allowlist.']);
    if ($t['role'] === 'owner' && $role !== 'owner' && (int) a_q("SELECT COUNT(*) FROM users WHERE role='owner' AND disabled=0")->fetchColumn() <= 1) a_json(422, ['error' => 'Cannot demote the last owner.']);
    a_q('UPDATE users SET role=?, updated=? WHERE id=?', [$role, a_now(), $t['id']]); a_audit($u, 'role.changed', $t['email'] . ': ' . $t['role'] . ' -> ' . $role); a_json(200, ['ok' => true]);
  case 'set-disabled': $need('team.manage'); $t = a_user((int) ($in['id'] ?? 0)); if (!$t) a_json(404, ['error' => 'User not found.']);
    if ((int) $t['id'] === (int) $u['id']) a_json(422, ['error' => 'You cannot disable yourself.']); $d = !empty($in['disabled']) ? 1 : 0;
    if ($d && $t['role'] === 'owner' && (int) a_q("SELECT COUNT(*) FROM users WHERE role='owner' AND disabled=0")->fetchColumn() <= 1) a_json(422, ['error' => 'Cannot disable the last owner.']);
    a_q('UPDATE users SET disabled=?, updated=? WHERE id=?', [$d, a_now(), $t['id']]); if ($d) a_q('UPDATE sessions SET revoked=1 WHERE user_id=?', [$t['id']]);
    a_audit($u, $d ? 'user.disabled' : 'user.enabled', $t['email']); a_json(200, ['ok' => true]);
  case 'unlock': $need('team.manage'); $t = a_user((int) ($in['id'] ?? 0)); if (!$t) a_json(404, ['error' => 'User not found.']);
    a_q('UPDATE users SET locked_until=0, failed=0 WHERE id=?', [$t['id']]); a_audit($u, 'user.unlocked', $t['email']); a_json(200, ['ok' => true]);
  case 'invite': $need('team.manage'); $email = a_norm_email($in['email'] ?? ''); $role = (string) ($in['role'] ?? 'editor');
    if (!a_valid_email($email)) a_json(422, ['error' => 'Enter a valid email.']); if (!in_array($role, ['admin', 'editor'], true) && !($role === 'owner' && in_array($email, a_owner_allowlist(), true))) a_json(422, ['error' => 'Role not allowed for this email.']);
    if (a_user_by_email($email)) a_json(409, ['error' => 'This person already has an account.']);
    $tok = a_token(32); a_q('INSERT INTO invites(token_hash,email,role,created,expires,created_by) VALUES(?,?,?,?,?,?)', [hash('sha256', $tok), $email, $role, a_now(), a_now() + 172800, $u['id']]);
    a_audit($u, 'invite.created', "$email as $role"); a_json(200, ['ok' => true, 'link_path' => 'index.php#/invite/' . $tok, 'expires_hours' => 48]);
  case 'sessions':
    $all = a_can($u, 'team.manage') && ($_GET['all'] ?? '') === '1';
    $rows = a_q('SELECT s.id, s.user_id, s.method, s.created, s.last_seen, s.expires, s.ip, s.ua, s.mfa, u.email FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.revoked=0 AND s.expires>? ' . ($all ? '' : 'AND s.user_id=? ') . 'ORDER BY s.last_seen DESC LIMIT 100', $all ? [a_now()] : [a_now(), $u['id']])->fetchAll();
    $cur = a_session(true)['id'] ?? ''; foreach ($rows as &$r) { $r['current'] = hash_equals($r['id'], (string) $cur); $r['ref'] = substr($r['id'], 0, 16); unset($r['id']); } unset($r);
    a_json(200, ['sessions' => $rows]);
  case 'revoke-session': $ref = (string) ($in['ref'] ?? ''); if (!preg_match('/^[0-9a-f]{16}$/', $ref)) a_json(422, ['error' => 'Bad session reference.']);
    $t = a_q('SELECT * FROM sessions WHERE substr(id,1,16)=? AND revoked=0', [$ref])->fetch(); if (!$t) a_json(404, ['error' => 'Session not found.']);
    if ((int) $t['user_id'] !== (int) $u['id'] && !a_can($u, 'team.manage')) a_json(403, ['error' => 'Your role does not allow this.']);
    a_q('UPDATE sessions SET revoked=1 WHERE id=?', [$t['id']]); a_audit($u, 'session.revoked', 'user ' . $t['user_id']); a_json(200, ['ok' => true]);
  case 'revoke-others': a_q('UPDATE sessions SET revoked=1 WHERE user_id=? AND id<>?', [$u['id'], a_session(true)['id']]); a_audit($u, 'session.revoked', 'all other sessions'); a_json(200, ['ok' => true]);
  case 'history': $all = a_can($u, 'team.view') && ($_GET['all'] ?? '') === '1';
    a_json(200, ['items' => $all ? a_q('SELECT ts,email,ip,ua,method,result FROM login_history ORDER BY id DESC LIMIT 200')->fetchAll() : a_q('SELECT ts,email,ip,ua,method,result FROM login_history WHERE user_id=? ORDER BY id DESC LIMIT 100', [$u['id']])->fetchAll()]);
  case 'audit': $need('audit.view'); a_json(200, ['items' => a_q('SELECT ts,email,action,detail,ip FROM audit ORDER BY id DESC LIMIT 300')->fetchAll()]);
  case 'change-password': $old = (string) ($in['current'] ?? ''); $new = (string) ($in['password'] ?? '');
    if (!password_verify($old, $u['pw_hash'])) { a_audit($u, 'password.change_failed'); a_json(401, ['error' => 'Current password is incorrect.']); } if ($e = a_pw_ok($new)) a_json(422, ['error' => $e]);
    a_q('UPDATE users SET pw_hash=?, updated=? WHERE id=?', [a_hash_pw($new), a_now(), $u['id']]); a_q('UPDATE sessions SET revoked=1 WHERE user_id=? AND id<>?', [$u['id'], $s['id']]);
    a_audit($u, 'password.changed', 'other sessions revoked'); a_json(200, ['ok' => true]);
  case 'recovery-regen': $step = a_totp_check($u['totp_secret'], (string) ($in['code'] ?? ''), (int) $u['totp_last']); if ($step === null) a_json(401, ['error' => 'That code is not valid.']);
    [$plain, $hashes] = a_recovery_new(); a_q('UPDATE users SET recovery=?, totp_last=? WHERE id=?', [json_encode($hashes), $step, $u['id']]); a_audit($u, '2fa.recovery_regenerated'); a_json(200, ['recovery_codes' => $plain]);
  case 'recovery-count': a_json(200, ['remaining' => count(json_decode((string) $u['recovery'], true) ?: [])]);
  case 'backups': $need('backup.view'); a_json(200, ['items' => a_backup_list(), 'can_create' => a_can($u, 'backup.create')]);
  case 'snapshot': $need('backup.create'); if (a_rate_limited('snap:' . $u['id'], 3, 3600)) a_json(429, ['error' => 'Snapshots are limited to 3 per hour.']);
    $r = a_snapshot_create($u); a_audit($u, 'backup.snapshot_created', $r['name'] . ' ' . $r['files'] . ' files'); a_json(200, $r);
}
a_json(404, ['error' => 'Unknown action.']);
} catch (InvalidArgumentException $e) { a_json(422, ['error' => $e->getMessage()]); } catch (Throwable $e) { error_log('aiuf-admin api ' . $act . ': ' . $e->getMessage()); a_json(500, ['error' => 'Server error.']); }
