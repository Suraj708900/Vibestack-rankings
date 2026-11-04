<?php
// /api/auth/{signup,login,logout,me,providers,forgot,reset}  (rewritten to auth.php?action=...)
require __DIR__ . '/_boot.php';
const GENERIC = 'Invalid email or password.';
$action = (string) ($_GET['action'] ?? '');
if ($action === 'me') { $u = vs_current_user(); vs_send_json(200, ['user' => $u ? ['name' => $u['name'], 'email' => $u['email'], 'saved' => $u['saved'] ?? []] : null]); }
if ($action === 'providers') { header('Cache-Control: public, max-age=300'); vs_raw_json(200, ['google' => (string) vs_cfg('GOOGLE_CLIENT_ID') ?: null, 'github' => vs_cfg('GITHUB_CLIENT_ID') !== '' && vs_cfg('GITHUB_CLIENT_SECRET') !== '', 'facebook' => vs_cfg('FB_APP_ID') !== '' && vs_cfg('FB_APP_SECRET') !== '']); }
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
$b = vs_body();
if ($action === 'logout') { vs_set_cookie('', 0); vs_send_json(200, ['ok' => true]); }
if ($action === 'signup') {
  if (vs_rate_limited('signup', 5, 3600)) vs_send_json(429, ['error' => 'Too many attempts. Try again later.']);
  $name = mb_substr(trim((string) ($b['name'] ?? '')), 0, 80); $email = vs_norm_email($b['email'] ?? ''); $pw = (string) ($b['password'] ?? ''); $confirm = (string) ($b['confirm'] ?? '');
  if ($name === '' || !vs_valid_email($email)) vs_send_json(400, ['error' => 'Please enter your name and a valid email.']);
  $len = mb_strlen($pw); if ($len < 8 || $len > 200) vs_send_json(400, ['error' => 'Password must be 8 to 200 characters.']);
  if ($pw !== $confirm) vs_send_json(400, ['error' => 'Passwords do not match.']);
  $k = vs_key_for($email);
  $u = ['k' => $k, 'name' => $name, 'email' => $email, 'pw' => vs_hash_password(vs_pw_input($pw)), 'created' => vs_iso_now(), 'saved' => [], 'sv' => 1, 'fails' => 0, 'lockUntil' => 0];
  if (vs_load_user($k) || !vs_save_user($u, false)) vs_send_json(400, ['error' => 'Could not create account. If you already have one, log in instead.']);
  vs_set_cookie(vs_sign_session($u), VS_MAX_AGE);
  vs_send_json(200, ['ok' => true, 'user' => ['name' => $name, 'email' => $email]]);
}
if ($action === 'login') {
  if (vs_rate_limited('login', 10, 900)) vs_send_json(429, ['error' => 'Too many attempts. Try again later.']);
  $email = vs_norm_email($b['email'] ?? ''); $pw = (string) ($b['password'] ?? '');
  $u = vs_valid_email($email) ? vs_load_user(vs_key_for($email)) : null;
  if (!$u) { vs_verify_password($pw, vs_dummy_hash()); vs_send_json(401, ['error' => GENERIC]); }
  $nowMs = (int) (microtime(true) * 1000);
  if (!empty($u['lockUntil']) && $u['lockUntil'] > $nowMs) vs_send_json(429, ['error' => 'Too many attempts. Try again later.']);
  if (!vs_verify_password($pw, (string) $u['pw'])) {
    $u['fails'] = ($u['fails'] ?? 0) + 1; if ($u['fails'] >= 8) { $u['lockUntil'] = $nowMs + 900000; $u['fails'] = 0; }
    vs_save_user($u); vs_send_json(401, ['error' => GENERIC]);
  }
  if (!empty($u['fails']) || !empty($u['lockUntil'])) { $u['fails'] = 0; $u['lockUntil'] = 0; vs_save_user($u); }
  vs_set_cookie(vs_sign_session($u), VS_MAX_AGE); vs_send_json(200, ['ok' => true, 'user' => ['name' => $u['name'], 'email' => $u['email']]]);
}
// ---- Forgot / reset password (added 2026-11-04). Tokens: 32 random bytes, only sha256 stored, single use, 60 min. ----
function vs_pr_db(): PDO { $db = vs_db(); $db->exec('CREATE TABLE IF NOT EXISTS pw_resets (th TEXT PRIMARY KEY, k TEXT NOT NULL, exp INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0, ts INTEGER NOT NULL); CREATE INDEX IF NOT EXISTS pw_resets_k ON pw_resets(k);'); return $db; }
function vs_pr_base(): string {
  $h = strtolower((string) ($_SERVER['HTTP_HOST'] ?? ''));
  return in_array($h, ['aiuseflow.com', 'www.aiuseflow.com', 'preview.aiuseflow.com'], true) ? 'https://' . $h : 'https://aiuseflow.com';
}
if ($action === 'forgot') {
  $generic = ['ok' => true, 'message' => 'If an account exists for that email, we have sent a link to reset the password. Check your inbox (and spam) in a few minutes.'];
  if (vs_rate_limited('pwforgot', 5, 3600)) vs_send_json(429, ['error' => 'Too many requests. Try again later.']);
  $email = vs_norm_email($b['email'] ?? '');
  if (!vs_valid_email($email)) vs_send_json(400, ['error' => 'Please enter a valid email.']);
  if (vs_rate_limited('pwforgot-e', 3, 3600, hash('sha256', 'pf|' . $email))) vs_send_json(200, $generic); // silent per-email cap
  $u = vs_load_user(vs_key_for($email)); $mail = null;
  if ($u) {
    require_once __DIR__ . '/_mail.php';
    $db = vs_pr_db(); $now = time();
    $db->prepare('DELETE FROM pw_resets WHERE exp < ? OR k = ?')->execute([$now - 86400, $u['k']]); // one live token per account
    $who = $u['name'] !== '' ? 'Hi ' . $u['name'] . ',' : 'Hi,';
    if ((string) ($u['pw'] ?? '') === '') {
      $prov = implode(', ', array_map('ucfirst', array_keys($u['providers'] ?? []))) ?: 'Google';
      $paras = [$who, 'Someone asked to reset the password for your AIUseFlow account. Your account does not use a password: you sign in with ' . $prov . '.', 'Use the "Continue with ' . $prov . '" button on the login page. If you did not ask for this, you can ignore this email.'];
      $mail = ['to' => $email, 'subject' => 'Signing in to AIUseFlow', 'kind' => 'pw-reset-social', 'text' => vs_mail_text($paras, ['Log in', vs_pr_base() . '/login']), 'html' => vs_mail_html('Signing in to AIUseFlow', $paras, ['Log in', vs_pr_base() . '/login'])];
    } else {
      $tok = rtrim(strtr(base64_encode(random_bytes(32)), '+/', '-_'), '=');
      $db->prepare('INSERT INTO pw_resets(th,k,exp,ts) VALUES(?,?,?,?)')->execute([hash('sha256', $tok), $u['k'], $now + 3600, $now]);
      $link = vs_pr_base() . '/reset-password#t=' . $tok;
      $paras = [$who, 'We received a request to reset the password for your AIUseFlow account. The link below works once and expires in 60 minutes.', 'If you did not ask for this, ignore this email: your password stays the same.'];
      $mail = ['to' => $email, 'subject' => 'Reset your AIUseFlow password', 'kind' => 'pw-reset', 'text' => vs_mail_text($paras, ['Reset password', $link]), 'html' => vs_mail_html('Reset your AIUseFlow password', $paras, ['Reset password', $link])];
    }
  }
  // answer first (same response and timing either way), then send
  ignore_user_abort(true); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex'); http_response_code(200); header('Content-Type: application/json; charset=utf-8');
  echo json_encode($generic); if (function_exists('litespeed_finish_request')) litespeed_finish_request(); elseif (function_exists('fastcgi_finish_request')) fastcgi_finish_request(); else flush();
  if ($mail) vs_send_mail($mail);
  exit;
}
if ($action === 'reset') {
  if (vs_rate_limited('pwreset', 10, 3600)) vs_send_json(429, ['error' => 'Too many attempts. Try again later.']);
  $tok = (string) ($b['token'] ?? ''); $pw = (string) ($b['password'] ?? ''); $confirm = (string) ($b['confirm'] ?? '');
  $bad = ['error' => 'This reset link is invalid or has expired. Request a new one.'];
  if (!preg_match('/^[A-Za-z0-9_-]{40,60}$/', $tok)) vs_send_json(400, $bad);
  $len = mb_strlen($pw); if ($len < 8 || $len > 200) vs_send_json(400, ['error' => 'Password must be 8 to 200 characters.']);
  if ($pw !== $confirm) vs_send_json(400, ['error' => 'Passwords do not match.']);
  $db = vs_pr_db(); $th = hash('sha256', $tok);
  $st = $db->prepare('UPDATE pw_resets SET used = 1 WHERE th = ? AND used = 0 AND exp >= ?'); $st->execute([$th, time()]); // atomic claim
  if ($st->rowCount() !== 1) vs_send_json(400, $bad);
  $k = (string) $db->query('SELECT k FROM pw_resets WHERE th = ' . $db->quote($th))->fetchColumn();
  $u = vs_load_user($k); if (!$u || (string) ($u['pw'] ?? '') === '') vs_send_json(400, $bad);
  $u['pw'] = vs_hash_password(vs_pw_input($pw)); $u['sv'] = (int) ($u['sv'] ?? 1) + 1; $u['fails'] = 0; $u['lockUntil'] = 0; $u['pwChanged'] = vs_iso_now();
  if (!vs_save_user($u)) vs_send_json(500, ['error' => 'Could not save. Try again.']);
  $db->prepare('DELETE FROM pw_resets WHERE k = ? AND th <> ?')->execute([$k, $th]);
  vs_set_cookie('', 0); // all sessions (sv bumped) are now invalid, including this browser's
  vs_send_json(200, ['ok' => true, 'message' => 'Password updated. Log in with your new password.']);
}
vs_send_json(404, ['error' => 'Not found.']);
