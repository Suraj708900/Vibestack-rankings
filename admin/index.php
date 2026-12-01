<?php
declare(strict_types=1);
require __DIR__ . '/lib/bootstrap.php';
a_security_headers();
if (empty($_SERVER['HTTPS']) && getenv('AIUF_TEST') !== '1') { header('Location: https://' . ($_SERVER['HTTP_HOST'] ?? '') . ($_SERVER['REQUEST_URI'] ?? '/admin/'), true, 301); exit; }
$v = substr(hash_file('sha256', __DIR__ . '/assets/admin.js') . hash_file('sha256', __DIR__ . '/assets/admin.css'), 0, 10);
?><!doctype html>
<html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow,noarchive"><meta name="referrer" content="same-origin"><meta name="color-scheme" content="dark light">
<title>AIUseFlow Admin</title><link rel="icon" href="../favicon.svg"><link rel="stylesheet" href="assets/admin.css?v=<?= $v ?>">
<script src="https://analytics.ahrefs.com/analytics.js" data-key="32WqaAOpL+odQDPEU5ujHA" async></script>
</head><body><div id="app" aria-live="polite"><div class="boot">Loading admin…</div></div>
<noscript><p class="boot">The admin center needs JavaScript.</p></noscript>
<script src="assets/admin.js?v=<?= $v ?>" defer></script></body></html>
