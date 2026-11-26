<?php
/* Flo, the AIUseFlow assistant (preview). Keyword/intent matcher over flo-kb.json built from site files.
   No AI API, no keys. Chat text is never stored; the rate limiter keeps only a hashed IP and timestamps. */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex');
function out($code, $a) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'error' => 'Use POST.']);
/* rate limit: 20 requests per 60 s per IP */
$ip = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? '';
if ($ip === '' && !empty($_SERVER['HTTP_X_FORWARDED_FOR'])) $ip = trim(explode(',', $_SERVER['HTTP_X_FORWARDED_FOR'])[0]);
$ip .= '|' . ($_SERVER['REMOTE_ADDR'] ?? '');
$rl = sys_get_temp_dir() . '/flo_rl_' . substr(hash('sha256', 'flo-v1|' . $ip), 0, 32);
$now = time(); $hits = [];
$fh = @fopen($rl, 'c+');
if ($fh) { flock($fh, LOCK_EX); $raw = stream_get_contents($fh); $hits = array_values(array_filter(array_map('intval', explode(',', (string)$raw)), function ($t) use ($now) { return $t > $now - 60; }));
  if (count($hits) >= 20) { flock($fh, LOCK_UN); fclose($fh); header('Retry-After: 60'); out(429, ['ok' => false, 'error' => 'Too many questions in a minute. Please wait a moment and try again.']); }
  $hits[] = $now; ftruncate($fh, 0); rewind($fh); fwrite($fh, implode(',', $hits)); flock($fh, LOCK_UN); fclose($fh); }
$in = json_decode(file_get_contents('php://input', false, null, 0, 4096), true);
$q = is_array($in) && isset($in['q']) && is_string($in['q']) ? trim($in['q']) : '';
if ($q === '') out(400, ['ok' => false, 'error' => 'Please type a question.']);
if (mb_strlen($q, 'UTF-8') > 300) out(413, ['ok' => false, 'error' => 'Please keep questions under 300 characters.']);
$kb = json_decode(@file_get_contents(__DIR__ . '/flo-kb.json'), true);
if (!$kb) out(503, ['ok' => false, 'error' => 'Flo is not available right now.']);
$n = ' ' . trim(preg_replace('/[^a-z0-9₹]+/u', ' ', mb_strtolower($q, 'UTF-8'))) . ' ';
function has($n, $re) { return preg_match($re, $n) === 1; }
function toks($s) { return array_values(array_filter(preg_split('/[^a-z0-9]+/', strtolower($s)), function ($t) { return strlen($t) > 2 && !in_array($t, ['the','and','for','you','your','are','how','what','does','can','with','from','this','that','who','why','where','when','aiuseflow','tool','tools','use','get','any','about'], true); })); }
function ov($n, $s) { $t = toks($s); if (!$t) return [0, 0]; $m = 0; foreach ($t as $x) if (strpos($n, ' ' . $x . ' ') !== false || strpos($n, ' ' . rtrim($x, 's') . ' ') !== false) $m++; return [$m, $m / count($t)]; }
function price($p) { return $p['price_text'] . (!empty($p['usd']) ? ' (about $' . $p['usd'] . ' USD via PayPal)' : ''); }
function reply($intent, $text, $links) { out(200, ['ok' => true, 'intent' => $intent, 'answer' => $text, 'links' => $links]); }
$L = $kb['links']; $by = []; foreach ($kb['products'] as $p) $by[$p['id']] = $p;
$buildq = has($n, '/ (layout builder|website builder|site builder|instant layout) /') || (has($n, '/ (build|builder|make|create|generate|design) /') && has($n, '/ (website|site|layout|landing page|web page|homepage) /'));
/* 1) a specific product */
$best = null; $bs = 0; $stop = ['ai' => 1, 'kit' => 1, 'kits' => 1, 'pack' => 1, 'the' => 1, 'setup' => 1, 'job' => 1];
foreach ($kb['products'] as $p) {
  $tok = array_filter(preg_split('/[^a-z0-9]+/', strtolower($p['name'])), function ($t) use ($stop) { return $t !== '' && !isset($stop[$t]); });
  if (!$tok) continue; $m = 0; foreach ($tok as $t) if (strpos($n, ' ' . $t . ' ') !== false || strpos($n, ' ' . rtrim($t, 's') . ' ') !== false) $m++;
  $sc = $m / count($tok); if ($m >= 1 && $sc >= 0.5 && $sc > $bs) { $bs = $sc; $best = $p; }
}
if ($best && !$buildq && !has($n, '/ solutions? /')) {
  $p = $best; $f = $p['features']; if (mb_strlen($f) > 320) $f = rtrim(mb_substr($f, 0, 317)) . '…';
  reply('product', $p['name'] . ': ' . price($p) . ".\n" . $p['short'] . "\n" . $f, [['t' => 'View ' . $p['name'], 'u' => $p['url']], ['t' => 'Buy now', 'u' => $p['checkout']], ['t' => 'All products', 'u' => $L['products']]]);
}
/* 2) the instant layout builder */
if ($buildq) { $b = $kb['builder'];
  reply('builder', 'The instant layout builder ("' . $b['title'] . '") on the homepage: ' . implode(' ', $b['facts']) . "\nLimits: " . implode(' ', $b['limits']), [['t' => 'Try the builder', 'u' => $b['url']]]); }
/* 3) FAQ (buying, downloads, refunds, ranking, listing...) */
$bf = null; $bfs = 0;
foreach ($kb['faqs'] as $f) { list($m, $r) = ov($n, $f['q']); $sc = $m + $r; if ($m >= 2 && $r >= 0.5 && $sc > $bfs) { $bfs = $sc; $bf = $f; } }
if (!$bf && has($n, '/ (download|downloads|delivery|deliver|receive|instant|transaction|order|orders) /')) foreach ($kb['faqs'] as $f) if (stripos($f['q'], 'download') !== false) $bf = $f;
if ($bf) { $a = $bf['a']; if (mb_strlen($a) > 420) $a = rtrim(mb_substr($a, 0, 417)) . '…'; reply('faq', $a, [['t' => 'Read more', 'u' => $bf['src']]]); }
/* 7) main pages */
$bp = null; $bps = 0;
foreach ($kb['pages'] as $p) { $m = 0; foreach (explode(' ', $p['kw']) as $w) if (strlen($w) > 2 && !in_array($w, ['tools','tool','all','site','add','try'], true) && strpos($n, ' ' . $w . ' ') !== false) $m++; if ($m > $bps) { $bps = $m; $bp = $p; } }
if ($bp && $bp['key'] !== 'products' && $bp['key'] !== 'home' && $bp['key'] !== 'contact') { $d = $bp['desc']; if (mb_strlen($d) > 360) $d = rtrim(mb_substr($d, 0, 357)) . '…';
  reply('page', $bp['title'] . ($d ? "\n" . $d : ''), [['t' => 'Open the page', 'u' => $bp['url']]]); }
/* 4) a tool page (editor's picks first, then every /t/ and /tools/ page) */
$c = []; foreach ($kb['picks'] as $t) $c[] = $t + ['pick' => 1]; foreach ($kb['tools'] as $t) $c[] = $t;
usort($c, function ($a, $b) { return strlen($b['name']) - strlen($a['name']); });
$skip = ['what','free','best','tool','tools','chat','code','help','agent','agents','website','builder','price','pricing','compare','blog','products','product','directory','newsletter','contact','about','skills','playground'];
foreach ($c as $t) { $nm = trim(preg_replace('/[^a-z0-9]+/', ' ', strtolower($t['name'])));
  if (strlen($nm) < 4 || in_array($nm, $skip, true)) continue;
  if (strpos($n, ' ' . $nm . ' ') !== false) {
    $d = preg_replace('/^' . preg_quote($t['name'], '/') . '\s*:\s*/i', '', $t['desc']); $txt = $t['name'] . (!empty($t['cat']) ? ' (' . $t['cat'] . ')' : '') . ': ' . ($d !== '' ? $d : 'AIUseFlow has a page on it.');
    if (!empty($t['pick'])) $txt .= "\nIt is one of this week's Editor's picks.";
    reply('tool', $txt, [['t' => 'Open the ' . $t['name'] . ' page', 'u' => $t['url']], ['t' => 'Browse the directory', 'u' => $L['directory']]]); } }
/* 5) newest tools */
if (has($n, '/ (new|newest|latest|recent|recently|just added) /') && !has($n, '/ (newsletter|blog|post|guide) /')) { $w = $kb['newest'];
  $names = array_map(function ($x) { return $x['name'] . ' (' . $x['date'] . ')'; }, $w['items']);
  $links = array_map(function ($x) { return ['t' => $x['name'], 'u' => $x['url']]; }, array_slice($w['items'], 0, 4)); $links[] = ['t' => 'Recently added', 'u' => $L['recent']];
  reply('newest', 'The newest tools added to the directory (latest: ' . $w['date'] . '): ' . implode(', ', $names) . ".\nThe Recently added page lists everything, newest first.", $links); }
/* 6) editor's picks */
if (has($n, '/ (editor|editors|pick|picks|recommend|recommendation|best|top) /')) {
  $links = array_map(function ($x) { return ['t' => $x['name'], 'u' => $x['url']]; }, array_slice($kb['picks'], 0, 4));
  reply('picks', "This week's Editor's picks (our #1 per use case): " . implode(', ', array_map(function ($x) { return $x['name']; }, $kb['picks'])) . '.', $links); }
/* 8) product list / prices */
if (has($n, '/ (product|products|sell|buy|shop|price|prices|pricing|cost|kits|courses|course|guide|guides|purchase|store) /')) {
  $lines = []; foreach ($kb['homepage_products'] as $id) if (isset($by[$id])) $lines[] = $by[$id]['name'] . ' – ' . $by[$id]['price_text'];
  reply('products', "Our AI products:\n" . implode("\n", $lines) . "\n" . count($kb['products']) . ' products in total on the products page. ' . $kb['payment'], [['t' => 'All products', 'u' => $L['products']]]); }
if (has($n, '/ (upi|paypal|pay|payment|refund|invoice) /'))
  reply('payment', $kb['payment'] . "\nFor payment problems or refunds, please use the contact form.", [['t' => 'Contact us', 'u' => $L['contact']], ['t' => 'All products', 'u' => $L['products']]]);
if (has($n, '/ (contact|human|person|support|email|mail|talk|reach) /'))
  reply('contact', 'I am an automated assistant. To reach a person, use the contact form' . (!empty($kb['contact']['emails']) ? ' or email ' . $kb['contact']['emails'][0] : '') . '.', [['t' => 'Contact form', 'u' => $L['contact']]]);
if (has($n, '/^ (hi|hello|hey|hii|namaste|yo|good (morning|evening|afternoon)) ?(flo )?$/'))
  reply('hello', "Hi! I'm Flo. Ask me about our AI products, AI tools in the directory or the website builder.", []);
reply('unknown', "I don't know that yet. I only answer from AIUseFlow pages, so I'd rather not guess. Try the directory, or ask a person through the contact form.",
  [['t' => 'Browse the directory', 'u' => $L['directory']], ['t' => 'Recently added', 'u' => $L['recent']], ['t' => 'Contact form', 'u' => $L['contact']]]);
