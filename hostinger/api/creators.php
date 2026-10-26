<?php
// Creators MVP (PREVIEW ONLY, draft 2026-10-26).
// GET  /api/creators.php  -> approved listings (public fields only) from _data/storage/creators/listings.json
// POST /api/creators.php  -> new listing submission, JSON only. Stored as status "pending" in
//      _data/storage/creators/pending/<id>.json. Nothing is published, emailed or charged here;
//      Suraj approves by hand with hostinger/earning/creators_admin.php (CLI).
// AIUseFlow never takes payments: listings only link to the creator's own https store/contact page.
require __DIR__ . '/_boot.php';

const CR_TYPES = ['prompt-pack' => 'Prompt pack', 'template' => 'n8n / agent template', 'service' => 'AI service'];
const CR_CATS = ['writing' => 'Writing & content', 'marketing' => 'Marketing & SEO', 'automation' => 'Automation & workflows',
  'coding' => 'Coding & dev', 'design' => 'Design & images', 'business' => 'Business & productivity', 'education' => 'Education', 'other' => 'Other'];

function cr_dir(string $sub = ''): string { return vs_storage('creators' . ($sub !== '' ? '/' . $sub : '')); }
function cr_listings(): array { $j = vs_read_json_file(cr_dir() . '/listings.json'); return is_array($j['items'] ?? null) ? $j['items'] : []; }

if (vs_method() === 'GET') {
  $out = [];
  foreach (cr_listings() as $it) {
    if (($it['status'] ?? '') !== 'approved') continue;
    $out[] = array_intersect_key($it, array_flip(['id', 'name', 'type', 'title', 'description', 'price', 'link', 'category', 'sponsored', 'approved_at']));
  }
  header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
  vs_raw_json(200, ['items' => $out, 'types' => CR_TYPES, 'categories' => CR_CATS]);
}
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
// links only: no file uploads, no multipart, no form posts, small bodies
if (!empty($_FILES) || stripos((string) ($_SERVER['CONTENT_TYPE'] ?? ''), 'application/json') !== 0)
  vs_send_json(415, ['error' => 'File uploads are not accepted. Please share a https link to your store or contact page instead.']);
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 20000) vs_send_json(413, ['error' => 'Submission too large.']);
$b = vs_body();

$fake = fn() => vs_send_json(200, ['ok' => true, 'status' => 'pending']); // bots learn nothing
if (trim((string) ($b['website'] ?? '')) !== '') $fake();                   // honeypot
$elapsed = (int) ($b['elapsed'] ?? 0);
if ($elapsed < 5000 || $elapsed > 6 * 3600 * 1000) $fake();                 // too fast / stale tab
if (vs_is_bot()) $fake();
if (vs_rate_limited('creator-try', 20, 3600)) vs_send_json(429, ['error' => 'Too many attempts. Please try again later.']);

// sanitise: plain text only, no control chars, no HTML
$clean = function ($v, int $max, bool $multi = false): string {
  $s = is_string($v) ? $v : '';
  $s = str_replace("\0", '', $s);
  $s = $multi ? preg_replace("/\r\n?/", "\n", $s) : str_replace(["\r", "\n", "\t"], ' ', $s);
  $s = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', (string) $s);
  $s = trim(strip_tags((string) $s));
  return mb_strlen($s) > $max ? "\x01TOO_LONG" : $s;
};
$f = [
  'name' => $clean($b['name'] ?? '', 80), 'email' => vs_norm_email($clean($b['email'] ?? '', 254)),
  'type' => (string) ($b['type'] ?? ''), 'title' => $clean($b['title'] ?? '', 100),
  'description' => $clean($b['description'] ?? '', 1500, true), 'price' => $clean($b['price'] ?? '', 40),
  'link' => $clean($b['link'] ?? '', 300), 'category' => (string) ($b['category'] ?? ''),
];
$err = [];
if (mb_strlen($f['name']) < 2 || str_contains($f['name'], "\x01")) $err['name'] = 'Please add your name or brand (2–80 characters).';
if (!vs_valid_email($f['email'])) $err['email'] = 'Please add a valid email address.';
if (!isset(CR_TYPES[$f['type']])) $err['type'] = 'Please choose a listing type.';
if (mb_strlen($f['title']) < 5 || str_contains($f['title'], "\x01")) $err['title'] = 'Title must be 5–100 characters.';
if (mb_strlen($f['description']) < 30 || str_contains($f['description'], "\x01")) $err['description'] = 'Description must be 30–1500 characters.';
if ($f['price'] === '' || str_contains($f['price'], "\x01")) $err['price'] = 'Please add a price as text (for example "₹499" or "Free" or "Quote").';
if (!isset(CR_CATS[$f['category']])) $err['category'] = 'Please choose a category.';
// link: https only, real hostname, no credentials, no IP literals, no custom ports
$u = parse_url($f['link']);
$host = strtolower((string) ($u['host'] ?? ''));
if (str_contains($f['link'], "\x01") || !$u || strtolower((string) ($u['scheme'] ?? '')) !== 'https' || isset($u['user']) || isset($u['pass'])
  || isset($u['port']) || !preg_match('/^(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$/', $host)
  || preg_match('/(^|\.)(aiuseflow\.com|localhost)$/', $host) || preg_match('/\s/', $f['link']))
  $err['link'] = 'Please add a full https:// link to your own store or contact page (http, IP addresses and other schemes are not accepted).';
if (($b['agree'] ?? false) !== true) $err['agree'] = 'Please accept the creator guidelines and disclosure rules.';
// never collect PAN / bank / card details
$all = implode(' ', [$f['name'], $f['title'], $f['description'], $f['price']]);
if (preg_match('/\b[A-Z]{5}[0-9]{4}[A-Z]\b/', strtoupper($all)) || preg_match('/\b[A-Z]{4}0[A-Z0-9]{6}\b/', strtoupper($all))
  || preg_match('/\b(?:\d[ -]?){12,19}\b/', $all) || preg_match('/\b(pan|ifsc|account number|a\/c no)\b/i', $all))
  $err['description'] = 'Please remove PAN, bank, account or card details. AIUseFlow never needs them; buyers pay you on your own store.';
if (preg_match_all('#https?://#i', $f['description']) > 2) $err['description'] = 'Please keep links out of the description (max 2). Use the store link field.';
if ($err) vs_send_json(400, ['error' => 'Please fix the highlighted fields.', 'fields' => $err]);

// per-IP limit on accepted submissions (validation mistakes only count toward the looser attempt limit above)
if (vs_rate_limited('creator-submit', 3, 3600) || vs_rate_limited('creator-submit-day', 6, 86400))
  vs_send_json(429, ['error' => 'Too many submissions from your network. Please try again later.']);
// global valve: never let the queue grow without bound
$pend = cr_dir('pending');
if (count(glob($pend . '/*.json') ?: []) >= (int) vs_cfg('CREATORS_PENDING_CAP', 200))
  vs_send_json(429, ['error' => 'We are not accepting new submissions right now. Please try again later.']);

$id = 'L' . gmdate('ymdHis') . strtoupper(bin2hex(random_bytes(3)));
$rec = $f + ['id' => $id, 'status' => 'pending', 'submitted_at' => gmdate('c'), 'agree' => true,
  'sponsored' => false, 'ip_hash' => hash_hmac('sha256', vs_ip(), (string) vs_cfg('AUTH_SECRET', 'aiuseflow')),
  'ua' => mb_substr((string) ($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 200)];
if (!vs_write_json_file($pend . '/' . $id . '.json', $rec, false)) vs_fail500('creators: cannot store ' . $id);
vs_send_json(200, ['ok' => true, 'status' => 'pending', 'id' => $id]);
