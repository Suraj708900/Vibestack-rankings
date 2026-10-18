<?php
// POST /api/subscribe {email, company (honeypot)}: newsletter signup.
// MAIL_VIA_RESEND on (preview build): double opt-in. The address is stored locally (subscribers, unconfirmed) and a confirmation email
//   with a signed 7-day link is sent; GET /api/subscribe?confirm=<token> marks it confirmed and adds it to the Resend segment (RESEND_SEGMENT_ID).
// Otherwise (production today): single opt-in, stored locally and pushed to the Resend audience when RESEND_API_KEY + RESEND_AUDIENCE_ID are set.
require __DIR__ . '/_boot.php';
require __DIR__ . '/_mail.php';
function vs_nl_page(int $code, string $title, string $text): void {
  http_response_code($code); header('Content-Type: text/html; charset=utf-8'); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
  $e = fn($s) => htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
  echo '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>' . $e($title) . ' · AIUseFlow</title></head>'
     . '<body style="font:16px/1.55 system-ui,sans-serif;max-width:560px;margin:10vh auto;padding:0 16px"><h1>' . $e($title) . '</h1><p>' . $e($text) . '</p><p><a href="/">Back to AIUseFlow</a></p></body></html>';
  exit;
}
$doi = vs_mail_enabled();
if ($doi && vs_method() === 'GET' && isset($_GET['confirm'])) {
  $t = vs_verify_payload((string) $_GET['confirm'], 'nl:'); $email = is_array($t) ? (string) ($t['e'] ?? '') : '';
  if (!vs_valid_email($email)) vs_nl_page(400, 'Link expired', 'This confirmation link is invalid or has expired. Please sign up again on aiuseflow.com.');
  try {
    vs_sub_migrate();
    vs_db()->prepare('INSERT OR IGNORE INTO subscribers(email,ts) VALUES(?,?)')->execute([$email, time()]);
    vs_db()->prepare('UPDATE subscribers SET confirmed_at=COALESCE(confirmed_at,?) WHERE email=?')->execute([time(), $email]);
    $st = vs_db()->prepare('SELECT synced FROM subscribers WHERE email=?'); $st->execute([$email]);
    if (!(int) $st->fetchColumn() && vs_resend_add_contact($email)) vs_db()->prepare('UPDATE subscribers SET synced=1 WHERE email=?')->execute([$email]);
  } catch (Throwable $e) { error_log('subscribe confirm ' . $e->getMessage()); vs_nl_page(500, 'Something went wrong', 'Please try the link again in a few minutes.'); }
  vs_nl_page(200, 'You are subscribed', 'Thanks for confirming. You will get the weekly AIUseFlow digest: rank movers and new AI tools, once a week.');
}
if (vs_method() !== 'POST') vs_raw_json(405, ['ok' => false, 'error' => 'POST only']);
$b = vs_body();
if (!empty($b['company'])) vs_raw_json(200, ['ok' => true]); // honeypot
$email = strtolower(trim((string) ($b['email'] ?? '')));
if (!preg_match('/^[^\s@]{1,64}@[^\s@]{1,255}\.[a-z]{2,}$/', $email)) vs_raw_json(400, ['ok' => false, 'error' => 'Please enter a valid email.']);
if ($doi) {
  if (!vs_valid_email($email)) vs_raw_json(400, ['ok' => false, 'error' => 'Please enter a valid email.']);
  if (!vs_same_origin()) vs_raw_json(403, ['ok' => false, 'error' => 'Forbidden.']);
  if (vs_is_bot()) vs_raw_json(200, ['ok' => true]);
  if (vs_rate_limited('subscribe', 5, 3600) || vs_rate_limited('subscribe-day', 15, 86400)) vs_raw_json(429, ['ok' => false, 'error' => 'Too many attempts. Try again later.']);
  $pending = ['ok' => true, 'pending' => true, 'message' => 'Almost done! Check your inbox and click the link to confirm.'];
  try {
    vs_sub_migrate();
    vs_db()->prepare('INSERT OR IGNORE INTO subscribers(email,ts) VALUES(?,?)')->execute([$email, time()]);
    $st = vs_db()->prepare('SELECT confirmed_at, confirm_sent FROM subscribers WHERE email=?'); $st->execute([$email]); $row = $st->fetch(PDO::FETCH_ASSOC) ?: [];
  } catch (Throwable $e) { error_log('subscribe store ' . $e->getMessage()); vs_raw_json(500, ['ok' => false, 'error' => 'Could not subscribe right now.']); }
  if (!empty($row['confirmed_at'])) vs_raw_json(200, ['ok' => true, 'message' => "You're already subscribed. 🎉"]);
  if ((int) ($row['confirm_sent'] ?? 0) > time() - 600) vs_raw_json(200, $pending); // one confirmation mail per address per 10 min
  $link = vs_site_url() . '/api/subscribe?confirm=' . vs_sign_payload(['e' => $email, 'exp' => time() + 7 * 86400], 'nl:');
  $paras = ['Hi,', 'Please confirm that you want the weekly AIUseFlow digest (rank movers and new AI tools, once a week) at this address.', 'The link is valid for 7 days. If you did not sign up, just ignore this email and you will not hear from us again.'];
  $r = vs_send_mail(['kind' => 'newsletter-confirm', 'to' => $email, 'subject' => 'Confirm your AIUseFlow subscription',
    'text' => vs_mail_text($paras, ['Confirm subscription', $link]), 'html' => vs_mail_html('Confirm your subscription', $paras, ['Confirm subscription', $link])]);
  if ($r['ok']) vs_db()->prepare('UPDATE subscribers SET confirm_sent=? WHERE email=?')->execute([time(), $email]);
  else if (empty($r['skipped'])) vs_raw_json(502, ['ok' => false, 'error' => 'Could not send the confirmation email. Please try again later.']);
  vs_raw_json(200, $pending);
}
if (vs_rate_limited('subscribe', 20, 3600)) vs_raw_json(429, ['ok' => false, 'error' => 'Too many attempts. Try again later.']);
// Always keep a local copy (private SQLite); push to Resend only when configured.
try { vs_db()->prepare('INSERT OR IGNORE INTO subscribers(email,ts) VALUES(?,?)')->execute([$email, time()]); }
catch (Throwable $e) { error_log('subscribe store ' . $e->getMessage()); vs_raw_json(500, ['ok' => false, 'error' => 'Could not subscribe right now.']); }
$aud = (string) vs_cfg('RESEND_AUDIENCE_ID');
if (vs_cfg('RESEND_API_KEY') === '' || $aud === '') vs_raw_json(200, ['ok' => true]);
[$code] = vs_resend('/audiences/' . rawurlencode($aud) . '/contacts', ['email' => $email, 'unsubscribed' => false]);
if ($code >= 200 && $code < 300) vs_db()->prepare('UPDATE subscribers SET synced=1 WHERE email=?')->execute([$email]);
else error_log('resend subscribe failed ' . $code);
vs_raw_json(200, ['ok' => true]);
