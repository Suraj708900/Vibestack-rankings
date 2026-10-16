<?php
// GET /api/download?token=... streams the purchased zip from the private products dir if the signed token is valid, unexpired and the order is paid.
require __DIR__ . '/_boot.php';
header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
function vs_text(int $c, string $m): void { http_response_code($c); header('Content-Type: text/html; charset=utf-8'); echo htmlspecialchars($m); exit; }
$t = vs_read_token($_GET['token'] ?? null);
$path = $t ? vs_product_file((string) ($t['f'] ?? '')) : null;
if (!$t || !$path) vs_text(403, 'This download link is invalid or has expired. Email ' . VS_SUPPORT . ' with your order ID for a new link.');
$o = vs_load_order((string) ($t['o'] ?? ''));
if (!$o || ($o['status'] ?? '') !== 'paid') vs_text(403, 'Order not confirmed.');
if (!is_file($path)) vs_text(404, 'The file for this product is being prepared. Email ' . VS_SUPPORT . ' with your order ID and we will send it right away.');
while (ob_get_level()) ob_end_clean();
header('Content-Type: application/zip');
header('Content-Disposition: attachment; filename="' . basename($path) . '"');
header('Content-Length: ' . filesize($path));
readfile($path); exit;
