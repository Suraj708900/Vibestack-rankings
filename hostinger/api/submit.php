<?php
// /api/submit: submit-a-tool form. Stored privately as storage/submissions/<id>.json (status pending) for review in /admin-submissions.html.
require __DIR__ . '/_boot.php';
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
$b = vs_body();
if (trim((string) ($b['company'] ?? '')) !== '') vs_send_json(200, ['ok' => true, 'id' => 'S' . strtoupper(bin2hex(random_bytes(4)))]); // honeypot
if (vs_is_bot()) vs_send_json(403, ['error' => 'Forbidden.']);
if (vs_rate_limited('submit', 5, 3600)) vs_send_json(429, ['error' => 'Too many submissions. Try again later.']);
$clean = fn($k, $n) => mb_substr(trim(preg_replace('/\s+/', ' ', (string) ($b[$k] ?? ''))), 0, $n);
$name = $clean('name', 80); $url = $clean('url', 300); $dep = $clean('department', 60); $best = $clean('best_for', 200); $purl = $clean('pricing_url', 300); $email = vs_norm_email($b['email'] ?? '');
$okUrl = fn($u) => filter_var($u, FILTER_VALIDATE_URL) && preg_match('#^https?://[^/\s]+\.[a-z]{2,}#i', $u);
if ($name === '' || $best === '' || !$okUrl($url)) vs_send_json(400, ['error' => 'Please add the tool name, a valid https:// link and what it is best for.']);
if ($purl !== '' && !$okUrl($purl)) vs_send_json(400, ['error' => 'The pricing link does not look valid.']);
if ($email !== '' && !vs_valid_email($email)) vs_send_json(400, ['error' => 'Please enter a valid email or leave it empty.']);
$dir = vs_read_json_file(vs_public_dir() . '/data/directory.json'); $deps = $dir['departments'] ?? [];
if (!isset($deps[$dep])) vs_send_json(400, ['error' => 'Please choose a category.']);
$host = fn($u) => preg_replace('/^www\./', '', strtolower((string) parse_url($u, PHP_URL_HOST)));
$h = $host($url);
foreach (($dir['tools'] ?? []) as $t) if ($host($t['url']) === $h) vs_send_json(200, ['ok' => false, 'listed' => '/t/' . $t['slug'] . '.html']);
$sd = vs_storage('submissions');
foreach (array_slice(glob($sd . '/S*.json') ?: [], -2000) as $f) { $o = vs_read_json_file($f); if ($o && ($o['host'] ?? '') === $h && ($o['status'] ?? '') !== 'rejected') vs_send_json(200, ['ok' => true, 'id' => $o['id'], 'duplicate' => true]); }
$id = 'S' . gmdate('ymdHis') . strtoupper(bin2hex(random_bytes(3)));
$rec = ['id' => $id, 'name' => $name, 'url' => $url, 'host' => $h, 'department' => $dep, 'best_for' => $best, 'pricing_url' => $purl, 'email' => $email, 'maker' => !empty($b['maker']), 'status' => 'pending', 'created' => vs_iso_now()];
if (!vs_write_json_file($sd . '/' . $id . '.json', $rec, false)) vs_send_json(500, ['error' => 'Could not save. Try again.']);
vs_send_json(200, ['ok' => true, 'id' => $id]);
