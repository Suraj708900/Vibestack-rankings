<?php
// POST /api/subscribe: adds an email to the Resend audience (RESEND_API_KEY + RESEND_AUDIENCE_ID in private config.php).
require __DIR__ . '/_boot.php';
if (vs_method() !== 'POST') vs_raw_json(405, ['ok' => false, 'error' => 'POST only']);
$b = vs_body();
if (!empty($b['company'])) vs_raw_json(200, ['ok' => true]); // honeypot
$email = strtolower(trim((string) ($b['email'] ?? '')));
if (!preg_match('/^[^\s@]{1,64}@[^\s@]{1,255}\.[a-z]{2,}$/', $email)) vs_raw_json(400, ['ok' => false, 'error' => 'Please enter a valid email.']);
$aud = (string) vs_cfg('RESEND_AUDIENCE_ID');
if (vs_cfg('RESEND_API_KEY') === '' || $aud === '') vs_raw_json(500, ['ok' => false, 'error' => 'Signup not configured yet.']);
[$code] = vs_resend('/audiences/' . rawurlencode($aud) . '/contacts', ['email' => $email, 'unsubscribed' => false]);
if ($code < 200 || $code >= 300) vs_raw_json(502, ['ok' => false, 'error' => 'Could not subscribe right now.']);
vs_raw_json(200, ['ok' => true]);
