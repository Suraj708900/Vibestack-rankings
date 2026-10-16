<?php
// POST /api/interest {product|id}: counts "notify me / interested" clicks per product (aggregated as stats.interest).
// New endpoint (the Vercel build only read interest/ blobs in /api/stats); same validation style as /api/track.
require __DIR__ . '/_boot.php';
if (vs_method() !== 'POST') vs_raw_json(405, ['ok' => false]);
if (!vs_same_origin()) vs_raw_json(403, ['ok' => false]);
$b = vs_body(); $id = strtolower((string) ($b['product'] ?? $b['id'] ?? ''));
if (!preg_match('/^[a-z0-9-]{1,60}$/', $id)) vs_raw_json(400, ['ok' => false]);
if (vs_is_bot()) { http_response_code(204); exit; }
if (vs_rate_limited('interest', 30, 3600)) vs_raw_json(429, ['ok' => false]);
try { vs_db()->prepare('INSERT INTO interest(id,ts) VALUES(?,?)')->execute([$id, time()]); http_response_code(204); exit; }
catch (Throwable $e) { error_log('interest failed ' . $e->getMessage()); vs_raw_json(202, ['ok' => true, 'stored' => false]); }
