<?php
// POST /api/subscribe: adds an email to the Resend audience (RESEND_API_KEY + RESEND_AUDIENCE_ID in private config.php).
require __DIR__ . '/_boot.php';
if (vs_method() !== 'POST') vs_raw_json(405, ['ok' => false, 'error' => 'POST only']);
$b = vs_body();
if (!empty($b['company'])) vs_raw_json(200, ['ok' => true]); // honeypot
$email = strtolower(trim((string) ($b['email'] ?? '')));
if (!preg_match('/^[^\s@]{1,64}@[^\s@]{1,255}\.[a-z]{2,}$/', $email)) vs_raw_json(400, ['ok' => false, 'error' => 'Please enter a valid email.']);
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
