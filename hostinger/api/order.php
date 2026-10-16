<?php
// POST /api/order {id, product, method:'upi'|'paypal', name, email, utr}: records a payment claim as a pending order for manual verification.
require __DIR__ . '/_boot.php';
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
if (vs_rate_limited('order', 6, 3600)) vs_send_json(429, ['error' => 'Too many attempts. Please try again later.']);
$b = vs_body();
if (!empty($b['company'])) vs_send_json(200, ['ok' => true]); // honeypot
$CFG = vs_products_cfg();
$id = strtoupper((string) ($b['id'] ?? '')); $slug = (string) ($b['product'] ?? ''); $p = $CFG['products'][$slug] ?? null;
$method = strtolower((string) ($b['method'] ?? '')); $name = mb_substr(trim((string) ($b['name'] ?? '')), 0, 80); $email = vs_norm_email($b['email'] ?? ''); $utr = strtoupper(trim((string) ($b['utr'] ?? '')));
if (!preg_match(VS_ORDER_RE, $id) || !$p) vs_send_json(400, ['error' => 'Invalid order. Please reload the checkout page.']);
if (!in_array($method, ['upi', 'paypal'], true)) vs_send_json(400, ['error' => 'Please choose UPI or PayPal.']);
if (mb_strlen($name) < 2 || !vs_valid_email($email)) vs_send_json(400, ['error' => 'Please enter your name and a valid email.']);
if (!preg_match('/^[A-Z0-9]{10,22}$/', $utr)) vs_send_json(400, ['error' => $method === 'upi' ? 'Please enter the UPI transaction reference (UTR), usually 12 digits.' : 'Please enter the PayPal transaction ID (17 characters).']);
if (vs_load_order($id)) vs_send_json(409, ['error' => 'This order was already submitted.']);
$o = ['id' => $id, 'product' => $slug, 'product_name' => $p['name'], 'method' => $method, 'amount' => $method === 'upi' ? $p['price'] : $p['price_usd'], 'currency' => $method === 'upi' ? 'INR' : 'USD',
  'file' => $p['file'] ?? '', 'name' => $name, 'email' => $email, 'utr' => $utr, 'status' => 'pending', 'created' => vs_iso_now()];
if (!vs_save_order($o, false)) { if (vs_load_order($id)) vs_send_json(409, ['error' => 'This order was already submitted.']); vs_send_json(500, ['error' => 'Could not save your order. Please try again or email us.']); }
vs_send_json(200, ['ok' => true, 'id' => $id, 'status' => 'pending']);
