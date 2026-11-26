<?php
/* Flo, the AIUseFlow assistant. Keyword/intent matcher over flo-kb.json (built from the site's own files).
   No AI API, no keys. Chat text is never stored; the rate limiter keeps only a hashed IP and timestamps. */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, private');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex');
function out($code, $a) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'error' => 'Use POST.']);
$ip = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? '';
if ($ip === '' && !empty($_SERVER['HTTP_X_FORWARDED_FOR'])) $ip = trim(explode(',', $_SERVER['HTTP_X_FORWARDED_FOR'])[0]);
$ip .= '|' . ($_SERVER['REMOTE_ADDR'] ?? '');
$LIMIT = getenv('FLO_RL') ? 100000 : 20;
$rl = sys_get_temp_dir() . '/flo_rl_' . substr(hash('sha256', 'flo-v1|' . $ip), 0, 32); $now = time();
$fh = @fopen($rl, 'c+');
if ($fh) { flock($fh, LOCK_EX); $hits = array_values(array_filter(array_map('intval', explode(',', (string)stream_get_contents($fh))), function ($t) use ($now) { return $t > $now - 60; }));
  if (count($hits) >= $LIMIT) { flock($fh, LOCK_UN); fclose($fh); header('Retry-After: 60'); out(429, ['ok' => false, 'error' => 'You have asked a lot of questions in a minute. Please wait a moment and try again.']); }
  $hits[] = $now; ftruncate($fh, 0); rewind($fh); fwrite($fh, implode(',', $hits)); flock($fh, LOCK_UN); fclose($fh); }
$in = json_decode(file_get_contents('php://input', false, null, 0, 4096), true);
$q = is_array($in) && isset($in['q']) && is_string($in['q']) ? trim($in['q']) : '';
$fb = is_array($in) && isset($in['fb']) ? max(0, min(9, (int)$in['fb'])) : 0;
if ($q === '') out(400, ['ok' => false, 'error' => 'Please type a question.']);
if (mb_strlen($q, 'UTF-8') > 300) out(413, ['ok' => false, 'error' => 'Please keep questions under 300 characters.']);
$kb = json_decode(@file_get_contents(__DIR__ . '/flo-kb.json'), true);
if (!$kb) out(503, ['ok' => false, 'error' => 'Flo is not available right now.']);
$L = $kb['links'];

/* ---------- normalising (English + Hindi/Hinglish) ---------- */
$DEV = ['क्या' => 'kya', 'कर सकते' => 'kar sakte', 'मदद' => 'help', 'सहायता' => 'help', 'नमस्ते' => 'namaste', 'नमस्कार' => 'namaste', 'धन्यवाद' => 'thanks', 'शुक्रिया' => 'shukriya', 'कीमत' => 'keemat', 'दाम' => 'daam', 'कितने' => 'kitne', 'कितना' => 'kitna', 'कौन' => 'kaun', 'सबसे' => 'sabse', 'अच्छा' => 'acha', 'टूल' => 'tool', 'टूल्स' => 'tools', 'प्रोडक्ट' => 'product', 'उत्पाद' => 'products', 'वेबसाइट' => 'website', 'बिल्डर' => 'builder', 'कैसे' => 'kaise', 'खरीद' => 'buy', 'खरीदें' => 'buy', 'संपर्क' => 'contact', 'नया' => 'new', 'नए' => 'new', 'नई' => 'new', 'तुम' => 'tum', 'आप' => 'aap', 'हो' => 'ho', 'है' => 'hai', 'हैं' => 'hai', 'बनाओ' => 'banao', 'बनाना' => 'banana', 'मुफ्त' => 'free', 'फ्री' => 'free', 'क्लॉड' => 'claude', 'क्लाउड' => 'claude', 'कोड' => 'code', 'कर्सर' => 'cursor', 'चैटजीपीटी' => 'chatgpt', 'चैट जीपीटी' => 'chatgpt', 'जेमिनी' => 'gemini', 'लवेबल' => 'lovable', 'कैनवा' => 'canva', 'रनवे' => 'runway', 'पर्प्लेक्सिटी' => 'perplexity', 'मिडजर्नी' => 'midjourney', 'करता' => 'karta', 'क्यों' => 'kyon', 'ये' => 'ye', 'यह' => 'yeh', 'प्राइस' => 'price', 'प्राइसिंग' => 'pricing'];
$q2 = strtr($q, $DEV);
$raw = ' ' . trim(preg_replace('/[^a-z0-9₹]+/u', ' ', mb_strtolower($q2, 'UTF-8'))) . ' ';
if (trim($raw) === '' && preg_match('/\p{Devanagari}/u', $q)) $raw = ' help ';
$SYN = ['price' => 'kitne kitna kitni daam dam rate keemat kimat mulya paise paisa cost costs charges fee fees pricing prise prize',
  'buy' => 'kharid kharide kharidna kharidu khareed khareedna lena lu purchase order checkout',
  'how' => 'kaise kese kaisa kyse',
  'make' => 'banaye banana banao banau banwana bnaye bnana banani banta create build',
  'new' => 'naya naye nayi latest newest recent recently',
  'best' => 'acha accha achha badhiya sabse behtareen top konsa kaunsa recommend suggest',
  'refund' => 'wapas vapas return cancel cancellation moneyback',
  'contact' => 'number phone mobile call whatsapp sampark email mail gmail reach',
  'help' => 'madad sahayata menu options start',
  'owner' => 'malik founder owns owned chalata chalate',
  'download' => 'downlod dwnld downloading file',
  'video' => 'videos vdo',
  'image' => 'images tasveer photo photos picture pictures pic pics',
  'voice' => 'awaz awaaz audio speech tts podcast',
  'coding' => 'code coder programming programmer developer',
  'website' => 'site webside wesite websites webpage',
  'free' => 'muft mufat freemium'];
$n = $raw;
foreach ($SYN as $canon => $words) foreach (explode(' ', $words) as $w) if ($w !== '' && strpos($n, ' ' . $w . ' ') !== false) $n .= $canon . ' ';
$FILL = ' mein me ka ki ke hai h ho hain se ko par pe bhai ji yaar please pls plz flo the a an is are i you u me my for of to in on and or tell about kya kiya kia what whats which do does can could would want need hey hi hello much does cost costs price pricing how kaise kese karna kare karein karu karo lagaye lagana lagaen use using best new tool tools ai with without get batao bataye bata samjhao '; 
function has($n, $re) { return preg_match($re, $n) === 1; }
function words($s) { return array_values(array_filter(explode(' ', trim($s)), 'strlen')); }
function lev_ok($a, $b) { $l = strlen($b); if ($a === $b) return true; if ($l < 5 || abs(strlen($a) - $l) > 2) return false; return levenshtein($a, $b) <= ($l >= 8 ? 2 : 1); }
$qw = words($raw);
function wordhit($qw, $t) { foreach ($qw as $w) if (lev_ok($w, $t) || lev_ok($w, rtrim($t, 's'))) return true; return false; }
function price($p) { return $p['price_text'] . (!empty($p['usd']) ? ' (about $' . $p['usd'] . ' USD via PayPal)' : ''); }
function cut($s, $n) { return mb_strlen($s) > $n ? rtrim(mb_substr($s, 0, $n - 1)) . '…' : $s; }
function pcard($p) { return ['img' => $p['img'] ?? null, 'title' => $p['name'], 'meta' => price($p), 'sub' => $p['short'], 'url' => $p['url'], 'btn' => 'View', 'url2' => $p['checkout'], 'btn2' => 'Buy now']; }
function catname($c) { $m = ['DeveloperApplication' => 'Developer tool', 'BusinessApplication' => 'Business tool', 'DesignApplication' => 'Design tool', 'MultimediaApplication' => 'Media tool', 'EducationalApplication' => 'Education', 'UtilitiesApplication' => 'Utility', 'WebApplication' => 'Web app', 'SocialNetworkingApplication' => 'Social', 'CommunicationApplication' => 'Communication', 'EntertainmentApplication' => 'Entertainment', 'FinanceApplication' => 'Finance', 'HealthApplication' => 'Health', 'SecurityApplication' => 'Security', 'ProductivityApplication' => 'Productivity']; return $m[$c] ?? preg_replace('/Application$/', '', (string)$c); }
function tcard($t) { if (preg_match('/\b(slot|judi|togel|casino|gacor|situs|resmi|bonus harian)\b/i', $t['desc'] ?? '')) $t['desc'] = ''; return ['img' => $t['img'] ?? null, 'title' => $t['name'], 'meta' => catname($t['cat'] ?? ''), 'sub' => cut(preg_replace('/^' . preg_quote($t['name'], '/') . '\s*:\s*/i', '', $t['desc'] ?? ''), 120), 'url' => $t['url'], 'btn' => 'Open']; }
function bcard($b) { return ['img' => $b['img'] ?? null, 'title' => $b['title'], 'meta' => '', 'sub' => cut($b['desc'] ?? '', 110), 'url' => $b['url'], 'btn' => 'Read']; }
$MENU_LINKS = [['t' => 'Our AI products', 'u' => $L['products']], ['t' => 'Tool directory', 'u' => $L['directory']], ['t' => 'Newest tools', 'u' => $L['recent']], ['t' => 'Website builder', 'u' => $L['builder']], ['t' => 'Contact', 'u' => $L['contact']]];
$EXAMPLES = ['AI Learning Kit price', 'best tool for video', 'cursor vs claude code', 'how to buy', 'website kaise banaye', 'newest AI tools'];
function reply($intent, $text, $links = [], $cards = [], $suggest = []) { out(200, ['ok' => true, 'intent' => $intent, 'answer' => $text, 'links' => $links, 'cards' => array_slice($cards, 0, 6), 'suggest' => $suggest]); }
$by = []; foreach ($kb['products'] as $p) $by[$p['id']] = $p;
$toolByUrl = []; foreach ($kb['tools'] as $t) $toolByUrl[$t['url']] = $t;
$toolByName = []; foreach ($kb['tools'] as $t) { $k = strtolower($t['name']); if (!isset($toolByName[$k])) $toolByName[$k] = $t; }
function toolFor($x, $toolByUrl, $toolByName) { if (isset($toolByUrl[$x['url']])) { $t = $toolByUrl[$x['url']]; $t['name'] = $x['name']; if (!empty($x['desc'])) $t['desc'] = $x['desc']; return $t; } $k = strtolower($x['name']); if (isset($toolByName[$k])) { $t = $toolByName[$k]; if (!empty($x['desc'])) $t['desc'] = $x['desc']; $t['url'] = $x['url']; return $t; } return $x + ['cat' => '', 'img' => null]; }

/* ---------- entity detection ---------- */
// tools mentioned (longest names first, non-overlapping)
$SKIPN = ['what','free','best','tool','tools','chat','code','help','agent','agents','website','builder','price','pricing','compare','blog','products','product','directory','newsletter','contact','about','skills','playground','video','voice','image','design','data','notes','learning','training','membership','search','meeting','write','writing','image generation'];
$cands = [];
foreach ($kb['picks'] as $t) $cands[] = toolFor($t, $toolByUrl, $toolByName) + ['pick' => 1];
foreach ($kb['tools'] as $t) $cands[] = $t;
usort($cands, function ($a, $b) { return strlen($b['name']) - strlen($a['name']); });
$found = []; $rest = $raw;
$al = [];
foreach ($cands as $t) { $nm0 = trim(preg_replace('/[^a-z0-9]+/', ' ', strtolower($t['name'])));
  $nm1 = preg_replace('/ (review|api|app|ai)$/', '', $nm0); if ($nm1 !== $nm0 && strlen($nm1) >= 4) $al[] = ['alias' => $nm1] + $t;
  if (preg_match('/^(google|openai|microsoft|meta|adobe|amazon|anthropic|aws) (.{4,})$/', $nm1, $mm)) { $al[] = ['alias' => $mm[2]] + $t; $nm2 = preg_replace('/ (review|api|app|ai)$/', '', $mm[2]); if ($nm2 !== $mm[2] && strlen($nm2) >= 4) $al[] = ['alias' => $nm2] + $t; } }
foreach (array_merge($cands, $al) as $t) { $nm = isset($t['alias']) ? $t['alias'] : trim(preg_replace('/[^a-z0-9]+/', ' ', strtolower($t['name'])));
  if (strlen($nm) < 3 || in_array($nm, $SKIPN, true)) continue;
  $hit = strpos($rest, ' ' . $nm . ' ') !== false;
  if (!$hit && strpos($nm, ' ') === false && strlen($nm) >= 6) foreach (words($rest) as $w) if (strlen($w) >= 6 && lev_ok($w, $nm)) { $hit = true; $nm = $w; break; }
  if ($hit) { $dup = false; foreach ($found as $f) if ($f['name'] === $t['name']) $dup = true; if (!$dup) { $found[] = $t; $rest = str_replace(' ' . $nm . ' ', ' ', $rest); } }
  if (count($found) >= 3) break; }
// product mentioned (fuzzy)
$stop = ['ai' => 1, 'kit' => 1, 'kits' => 1, 'pack' => 1, 'the' => 1, 'setup' => 1, 'job' => 1, 'and' => 1];
$best = null; $bs = 0;
foreach ($kb['products'] as $p) {
  $tok = array_values(array_filter(preg_split('/[^a-z0-9]+/', strtolower($p['name'])), function ($t) use ($stop) { return $t !== '' && !isset($stop[$t]); }));
  if (!$tok) continue; $m = 0; foreach ($tok as $t) if (wordhit($qw, $t)) $m++;
  $sc = $m / count($tok); if ($m >= 1 && $sc >= 0.5 && $sc > $bs) { $bs = $sc; $best = $p; } }
// category mentioned
$CATS = [['video', '/ (video|videos|vdo|reels|youtube) /', 'sc-video', ['Video']], ['voice', '/ (voice|audio|speech|tts|podcast|awaz|awaaz|transcribe|transcription) /', 'sc-voice', ['Audio & voice']],
  ['image', '/ (image|images|photo|photos|picture|pictures|logo|logos|art|tasveer) /', '', ['Image generation']], ['vibe coding', '/ vibe coding /', 'sc-vibe-coding', []],
  ['coding', '/ (coding|code|coder|programming|programmer|ide|editor) /', 'sc-coding-agents', ['Coding agents', 'AI IDEs & editors']], ['app builders', '/ (app builder|app builders|no code|nocode|apps|app) /', 'sc-app-builders', ['App builders']],
  ['databases', '/ (database|databases|db|backend) /', 'sc-databases', ['Databases & backend']], ['hosting', '/ (hosting|deploy|deployment|host|server) /', 'sc-hosting', ['Hosting & deployment']],
  ['AI APIs', '/ (api|apis|llm|llms|model|models) /', 'sc-ai-apis', ['AI APIs & models']], ['agent frameworks', '/ agent (framework|frameworks|sdk) /', 'sc-agent-frameworks', []],
  ['automation', '/ (automation|automate|workflow|workflows|agents|agent) /', '', ['Automation & agents']], ['writing', '/ (writing|writer|content|copywriting|copy|essay) /', '', ['Writing']],
  ['marketing', '/ (marketing|seo|ads|social media) /', '', ['Marketing & SEO']], ['research', '/ (research|search engine) /', '', ['Research & search']],
  ['chatbots', '/ (chatbot|chatbots|assistant|assistants) /', '', ['Chatbots & assistants']], ['design', '/ (design|designer|ui|ux|presentation|presentations|slides) /', '', ['Design']],
  ['education', '/ (study|studying|education|student|students|teacher|exam) /', '', ['Education']], ['productivity', '/ (productivity|notes|meeting|meetings|email) /', '', ['Productivity']],
  ['data', '/ (data|analytics|excel|spreadsheet|sheets) /', '', ['Data & analytics']], ['developer tools', '/ developer tools /', '', ['Developer tools']]];
$cat = null; foreach ($CATS as $c) if (has($raw, $c[1])) { $cat = $c; break; }
$catAsk = $cat && has($n, '/ (best|tool|tools|ai|app|apps|software|generator|generators|maker|recommend|which|for|options|list) /');
$prodWords = has($n, '/ (kit|toolkit|pack|membership|training|library|setup|kits|course) /');
$buildq = !has($raw, '/ (app|apps) /') && (has($n, '/ (layout builder|website builder|site builder|instant layout|builder) /') || (has($n, '/ (make|builder|design|generate) /') && has($n, '/ (website|layout|landing page|homepage|web page) /')));
$menuq = has($raw, '/ (help|menu|options|start|madad|kya kar sakte|kya kar sakti|kya karte|kiya kiya|kya kya|kia kia|what can you do|what do you do|who are you|what are you|tum kaun|aap kaun|kaun ho|who is flo|about you|introduce) /')
  || has($raw, '/^ (hi|hii|hiii|hello|helo|hey|heya|namaste|namaskar|hola|yo|good (morning|afternoon|evening)|flo|start)( flo| there| ji| bhai)? $/');


/* ---------- official-site facts (preview layer): flo-sites.json, made offline by a polite crawler ---------- */
$HI = preg_match('/\p{Devanagari}/u', $q) || has($raw, '/ (kya|kia|kiya|hai|hain|kaise|kese|kitne|kitna|kitni|batao|bata|bataye|ka|ki|ke|mein|hota|chahiye|kaun|kon|konsa|kaunsa|acha|accha|sabse|kar|karo|karta|ho|hoga|wala|wali|yaar|bhai|samjhao|kaam) /');
function facts($t) { static $F = null; if ($F === null) { $F = json_decode(@file_get_contents(__DIR__ . '/flo-sites.json'), true) ?: []; } return $F[$t['url']] ?? null; }
function fdate($d) { $x = strtotime($d); return $x ? date('j M Y', $x) : $d; }
function fhost($u) { return preg_replace('/^www\./', '', (string)parse_url($u, PHP_URL_HOST)); }
function grounded($t, $HI, $priceAsk, $short = false) {
  $f = facts($t); $nm = $t['name'];
  $ours = preg_replace('/^' . preg_quote($nm, '/') . '\s*:\s*/i', '', $t['desc'] ?? '');
  if (preg_match('/\b(slot|judi|togel|casino|gacor|situs|resmi|bonus harian)\b/i', $ours)) $ours = '';
  if (!$f || empty($f['ok'])) {
    $txt = $HI ? 'Yeh AIUseFlow ke ' . $nm . ' page se hai: ' . ($ours ?: 'is tool ka page hamari directory mein hai.') . ($short ? '' : (!empty($f['moved_to']) ? "\n(Official link ab doosri site par redirect hota hai, isliye hamare page ki jaankari di hai.)" : "\n(Official site automatically check nahi ho payi, isliye hamare page ki jaankari di hai.)"))
               : 'From AIUseFlow\'s own ' . $nm . ' page: ' . ($ours ?: 'we list it in our directory.') . ($short ? '' : (!empty($f['moved_to']) ? "\n(The listed official link now redirects to a different site, so this is from our page.)" : "\n(The official site couldn't be checked automatically, so this is from our page.)"));
    return [$txt, null]; }
  $host = fhost($f['final'] ?? $f['src']); $date = fdate($f['checked']);
  $say = $f['desc'] ?: (str_word_count($f['h1'] ?? '') >= 4 ? $f['h1'] : ($f['title'] ?: $f['h1'])); $say = cut($say, $short ? 150 : 240);
  $pr = array_values(array_filter($f['price'] ?? [], function ($x) use ($f) { $x = trim($x);
    return preg_match('/([$₹€£]\s?\d|\d\s?(usd|inr)\b|free (plan|tier|forever|trial|version|to start|to use)|open[- ]source|pay as you go)/iu', $x) && str_word_count($x) >= 3 && !preg_match('/[(\[:,?-]$/', $x) && strcasecmp($x, $f['title'] ?? '') !== 0 && stripos($x, '|') === false; }));
  $pr = array_slice($pr, 0, $short ? 1 : 2);
  $pq = $pr ? implode(' · ', array_map(function ($x) { return '“' . trim(preg_replace('/[†‡*]+/u', '', $x)) . '”'; }, $pr)) : '';
  if ($HI) {
    $txt = ($short ? $nm . ' (' . $host . '): ' : 'Maine ' . $date . ' ko ' . $nm . ' ki official site (' . $host . ') check ki: wahan likha hai ') . '“' . $say . '”';
    if (!$short) $txt .= $pr ? "\n" . (!empty($f['pricing_url']) ? 'Pricing page par: ' : 'Site par pricing ke baare mein: ') . $pq : "\nJo page maine check kiya, us par pricing saaf nahi likhi thi" . ($priceAsk ? '; latest price ke liye official pricing page dekhein.' : '.');
  } else {
    $txt = ($short ? $nm . ' (' . $host . '): ' : 'I checked ' . $nm . (substr($nm, -1) === 's' ? '\'' : '\'s') . ' official site (' . $host . ') on ' . $date . '. It says: ') . '“' . $say . '”';
    if (!$short) $txt .= $pr ? "\n" . (!empty($f['pricing_url']) ? 'On its pricing page: ' : 'About pricing, the site says: ') . $pq : "\nThe page I checked didn't clearly list pricing" . ($priceAsk ? '; see the official pricing page for current prices.' : '.');
  }
  if (!$short) $txt .= "\nSource: " . $host . ' (checked ' . $date . ')';
  $src = ['t' => 'Source: ' . $host, 'u' => $f['final'] ?? $f['src'], 'ext' => 1, 'd' => $date];
  if ($pr && !$short && !empty($f['pricing_url'])) $src = ['t' => 'Source: ' . $host . ' pricing', 'u' => $f['pricing_url'], 'ext' => 1, 'd' => $date, 'home' => $f['final'] ?? $f['src']];
  return [$txt, $src]; }
/* ---------- intents ---------- */
// greetings / help / who are you -> friendly menu
if ($menuq && !$best && !$found) {
  reply('menu', "Hi, I'm Flo 👋 AIUseFlow's automated assistant. I can help you with:\n• Our AI products and their prices\n• Any AI tool in our directory (e.g. \"what is Cursor\")\n• Best tools for a task (e.g. \"best tool for video\")\n• Comparing tools (e.g. \"cursor vs claude code\")\n• The newest tools and Editor's picks\n• The free website layout builder\n• Buying, downloads, refunds and contact\nJust type your question, in English or Hinglish.", $MENU_LINKS, [], array_slice($EXAMPLES, 0, 4)); }
if (has($raw, '/^ (thanks|thank you|thankyou|thx|ty|shukriya|dhanyavad|dhanyawad|ok|okay|okk|acha|accha|theek hai|thik hai|cool|great|nice|bye|good|perfect|done|hmm|hm)( flo| ji| bhai| so much)? $/'))
  reply('smalltalk', has($raw, '/ (bye) /') ? 'Bye! Come back any time.' : "You're welcome! Anything else? Ask about a product, a tool or the website builder.", [], [], array_slice($EXAMPLES, 0, 3));
// compare two tools
if (count($found) >= 2 && has($n, '/ (vs|v|versus|or|ya|compare|comparison|better|difference|differ|ya phir|against|which) /')) {
  $a = $found[0]; $b = $found[1];
  $da = cut(preg_replace('/^' . preg_quote($a['name'], '/') . '\s*:\s*/i', '', $a['desc']), 160); $db = cut(preg_replace('/^' . preg_quote($b['name'], '/') . '\s*:\s*/i', '', $b['desc']), 160);
  $ga = grounded($a, $HI, false, true); $gb = grounded($b, $HI, false, true);
  $src = array_values(array_filter([$ga[1], $gb[1]]));
  $tail = $src ? ($HI ? "\nYeh dono ki official sites se hai (checked " . $src[0]['d'] . '). Pricing aur free plans side by side dekhne ke liye Compare kholein.' : "\nFrom their official sites (checked " . $src[0]['d'] . '). Open Compare to see pricing and free plans side by side.') : ($HI ? "\nPricing aur free plans side by side dekhne ke liye Compare kholein." : "\nOpen Compare to see pricing and free plans side by side.");
  reply('compare', $ga[0] . "\n" . $gb[0] . $tail, array_merge([['t' => 'Compare side by side', 'u' => '/compare.html']], $src), [tcard($a), tcard($b)]); }
// a specific product
if ($best && !$buildq && !has($n, '/ solutions? /') && !($catAsk && !$prodWords && !has($n, '/ (price|buy) /'))) {
  $p = $best; reply('product', $p['name'] . ': ' . price($p) . ".\n" . cut($p['features'], 300) . "\nPay by UPI or PayPal; after payment verification the download link is emailed.", [['t' => 'All products', 'u' => $L['products']]], [pcard($p)]); }
// website builder
if ($buildq || has($n, '/ website .*make|make .*website /')) { $b = $kb['builder'];
  reply('builder', 'Use the free instant layout builder ("' . $b['title'] . '") on the homepage. ' . implode(' ', $b['facts']) . "\nLimits: " . implode(' ', $b['limits']), [['t' => 'Try the builder', 'u' => $b['url']]], [], ['how to buy', 'AI Business Toolkit price']); }
// category: best tools for X
if ($catAsk && !$found) {
  $items = []; $title = ''; $more = '';
  if ($cat[2] !== '') foreach ($kb['rankings'] as $r) if ($r['id'] === $cat[2]) { $title = $r['title']; foreach ($r['items'] as $x) $items[] = toolFor($x, $toolByUrl, $toolByName); $more = $r['more']; }
  if (!$items) { $qt0 = array_values(array_filter($qw, function ($w) { return strlen($w) > 3 && !in_array($w, ['best','tool','tools','free','what','which','sabse','acha','for','with'], true); })); $sc = [];
    foreach ($kb['tools'] as $i => $t) if (in_array($t['cat'], $cat[3], true)) { $d = ' ' . strtolower($t['name'] . ' ' . $t['desc']) . ' '; $m = 0; foreach ($qt0 as $w) if (strpos($d, $w) !== false) $m++; $sc[] = [$m * 10 + (!empty($t['img']) ? 1 : 0) - $i / 10000, $t]; }
    usort($sc, function ($a, $b) { return $b[0] <=> $a[0]; }); $items = array_map(function ($x) { return $x[1]; }, array_slice($sc, 0, 5)); }
  if ($items) { $names = array_map(function ($x) { return $x['name']; }, $items);
    reply('category', ($title ? 'Our ranking for ' . $title : 'AI tools for ' . $cat[0] . ' in our directory') . ': ' . implode(', ', $names) . '.' . ($title ? "\nThese are editorial picks, ranked by us." : ''),
      array_values(array_filter([!empty($more) && $title && $more !== $L['directory'] ? ['t' => 'See the full ranking', 'u' => $more] : null, ['t' => 'Browse the directory', 'u' => $L['directory']]])), array_map(function ($t) use ($title) { $c = tcard($t); if ($title) $c['meta'] = preg_replace('/:.*$/', '', $title); return $c; }, $items)); } }
// site FAQ (questions asked in other words)
$qtf = array_values(array_unique(array_filter($qw, function ($w) use ($FILL) { return strlen($w) > 2 && strpos($FILL, ' ' . $w . ' ') === false; })));
if (count($qtf) >= 2 && !$best) { $bf = null; $bfs = 0; foreach ($kb['faqs'] as $f) { $t = ' ' . preg_replace('/[^a-z0-9]+/', ' ', strtolower($f['q'])) . ' '; $m = 0; foreach ($qtf as $w) if (strpos($t, ' ' . $w . ' ') !== false || strpos($t, ' ' . $w . 's ') !== false) $m++;
  if ($m >= 2 && $m >= 0.6 * count($qtf) && $m > $bfs) { $bfs = $m; $bf = $f; } }
  if ($bf) reply('faq', cut($bf['a'], 450), [['t' => 'Read more', 'u' => $bf['src']]]); }
// buying / download / refund / payment (from site FAQs)
function faqFind($kb, $needle) { foreach ($kb['faqs'] as $f) if (stripos($f['q'], $needle) !== false) return $f; return null; }
if (has($n, '/ (buy|download|delivery|deliver|receive|instant|transaction|checkout) /') && !$found) {
  $f = faqFind($kb, 'download'); reply('faq', ($f ? $f['a'] : '') . "\n" . $kb['payment'], [['t' => 'All products', 'u' => $L['products']], ['t' => 'Contact', 'u' => $L['contact']]]); }
if (has($n, '/ refund /')) { $f = faqFind($kb, 'refund'); reply('faq', ($f ? $f['a'] : 'Please read the refund policy before ordering.'), [['t' => 'Refund policy', 'u' => '/refund.html'], ['t' => 'Contact', 'u' => $L['contact']]]); }
if (has($n, '/ (upi|paypal|pay|payment) /') && !$found) reply('payment', $kb['payment'] . "\nAfter payment verification, the download link is emailed. For payment problems, use the contact form.", [['t' => 'All products', 'u' => $L['products']], ['t' => 'Contact', 'u' => $L['contact']]]);
// contact
if (has($n, '/ contact /') || has($raw, '/ (support|human|person|talk to) /')) { $em = $kb['contact']['emails'][0] ?? '';
  $ph = has($raw, '/ (number|phone|mobile|call|whatsapp) /') ? "I don't see a phone or WhatsApp number on AIUseFlow pages. " : '';
  reply('contact', $ph . 'You can reach AIUseFlow through the contact form' . ($em ? ' or by email at ' . $em : '') . '.', [['t' => 'Contact form', 'u' => $L['contact']]]); }
// owner / about
if (has($n, '/ (owner|who made|who built|who created|about aiuseflow|aiuseflow kya|what is aiuseflow) /') || has($raw, '/^ about( us)? $/')) { foreach ($kb['pages'] as $p) if ($p['key'] === 'about') reply('page', $p['title'] . "\n" . cut($p['desc'], 300), [['t' => 'About AIUseFlow', 'u' => $p['url']]], [bcard($p)]); }
// strong page phrases
$PP = ['agent-skills' => '/ (agent skills|claude skills|skills directory) /', 'free-tools' => '/ free tools /', 'compare' => '/ compare (page|tool|tools) /', 'playground' => '/ playground /', 'newsletter' => '/ newsletter /', 'blog' => '/ (blog|blogs|guides) $/', 'privacy' => '/ privacy /', 'terms' => '/ (terms|conditions) /', 'submit' => '/ (submit|list my tool|add my tool) /', 'advertise' => '/ (advertise|advertising|sponsor) /'];
foreach ($PP as $key => $re) if (has($raw, $re) && count($found) < 2) foreach ($kb['pages'] as $p) if ($p['key'] === $key) reply('page', $p['title'] . ($p['desc'] ? "\n" . cut($p['desc'], 300) : ''), [['t' => 'Open the page', 'u' => $p['url']]], [bcard($p)]);
// full-site search (used now if the question has more in it than a tool name, and later as a general fallback)
$qt = array_values(array_unique(array_filter($qw, function ($w) use ($FILL) { return strlen($w) > 2 && strpos($FILL, ' ' . $w . ' ') === false; })));
function score($qt, $text) { $t = ' ' . preg_replace('/[^a-z0-9]+/', ' ', strtolower($text)) . ' '; $m = 0; foreach ($qt as $w) if (strpos($t, ' ' . $w . ' ') !== false || (strlen($w) > 4 && strpos($t, ' ' . rtrim($w, 's') . ' ') !== false)) $m++; return $m; }
function search($kb, $qt) { $hits = []; $need = count($qt) <= 2 ? count($qt) : (int)ceil(count($qt) * 0.6);
  if (!$qt) return [];
  foreach ($kb['blog'] as $b) { $d = max(score($qt, $b['title']), score($qt, $b['title'] . ' ' . $b['desc'])); if ($d >= $need) $hits[] = [$d + score($qt, $b['title']) * 0.5, $b, 'blog']; }
  foreach ($kb['site'] as $b) { $d = score($qt, $b['title'] . ' ' . $b['desc']); if ($d >= $need) $hits[] = [$d + score($qt, $b['title']) * 0.5 - 0.3, $b, 'site']; }
  foreach ($kb['tools'] as $t) { $d = score($qt, $t['name'] . ' ' . $t['desc']); if (count($qt) >= 2 && $d >= $need) $hits[] = [$d - 0.5, $t, 'tool']; }
  usort($hits, function ($a, $b) { return $b[0] <=> $a[0]; }); return array_slice($hits, 0, 3); }
function searchReply($hits, $L) { $cards = []; foreach ($hits as $h) $cards[] = $h[2] === 'tool' ? tcard($h[1]) : bcard($h[1]);
  reply('search', 'Here is what I found on AIUseFlow:', [['t' => 'Browse the directory', 'u' => $L['directory']]], $cards); }
if ($found && count($qt) >= 3) { $h = search($kb, $qt); if ($h && $h[0][0] >= count($qt)) searchReply($h, $L); }
// a single tool
if ($found) { $t = $found[0]; $g = grounded($t, $HI, has($n, '/ price /'));
  reply('tool', $g[0] . (!empty($t['pick']) ? ($HI ? "\nYeh is hafte ke Editor's picks mein se hai." : "\nIt is one of this week's Editor's picks.") : ''),
    array_values(array_filter([$g[1], ['t' => ($HI ? 'AIUseFlow par ' : 'Our page: ') . $t['name'], 'u' => $t['url']]])), [tcard($t)]); }
// newest tools
if (has($n, '/ new /') && !has($n, '/ (newsletter|blog|post|guide) /')) { $w = $kb['newest'];
  reply('newest', 'The newest tools added to the directory (latest: ' . $w['date'] . '): ' . implode(', ', array_map(function ($x) { return $x['name']; }, $w['items'])) . '.', [['t' => 'Recently added', 'u' => $L['recent']]],
    array_map(function ($x) use ($toolByUrl, $toolByName) { return tcard(toolFor($x, $toolByUrl, $toolByName)); }, $w['items'])); }
// editor's picks
if (has($n, '/ (editor|editors|pick|picks|best|recommendation) /')) { $items = array_map(function ($x) use ($toolByUrl, $toolByName) { return toolFor($x, $toolByUrl, $toolByName); }, $kb['picks']);
  reply('picks', "This week's Editor's picks (our #1 per use case): " . implode(', ', array_map(function ($x) { return $x['name']; }, $items)) . '.', [['t' => 'Browse the directory', 'u' => $L['directory']]], array_map('tcard', $items)); }
// main pages by keyword
$bp = null; $bps = 0;
foreach ($kb['pages'] as $p) { $m = 0; foreach (explode(' ', $p['kw']) as $w) if (strlen($w) > 2 && !in_array($w, ['tools','tool','all','site','add','try','ai','who','what','how','runs','team','about','page'], true) && strpos($n, ' ' . $w . ' ') !== false) $m++; if ($m > $bps) { $bps = $m; $bp = $p; } }
if ($bp && !(count($qt) >= 3 && $bps < 2) && !in_array($bp['key'], ['products', 'home', 'contact'], true)) reply('page', $bp['title'] . ($bp['desc'] ? "\n" . cut($bp['desc'], 300) : ''), [['t' => 'Open the page', 'u' => $bp['url']]], [bcard($bp)]);
// product list
if (has($n, '/ (product|products|sell|price|shop|store|kits|courses|course) /') && count($qt) <= 3) {
  $cards = []; $lines = []; foreach ($kb['homepage_products'] as $id) if (isset($by[$id])) { $lines[] = $by[$id]['name'] . ' – ' . $by[$id]['price_text']; $cards[] = pcard($by[$id]); }
  reply('products', "Our AI products:\n" . implode("\n", $lines) . "\n" . count($kb['products']) . ' products in total on the products page. ' . $kb['payment'], [['t' => 'All products', 'u' => $L['products']]], $cards); }
// full-site search: blog posts, then every other page
$h = search($kb, $qt); if ($h) searchReply($h, $L);
// off-site or not found: polite redirect + examples (different wording after the first miss)
if ($fb >= 1) reply('fallback', "I couldn't match that to anything on AIUseFlow. Here are questions I can answer well. Tap one, or ask in your own words:", $MENU_LINKS, [], $EXAMPLES);
reply('fallback', "That doesn't seem to be about AIUseFlow, so I can't answer it here. I can help with our AI products, AI tools in the directory, the website builder, buying and contact.", $MENU_LINKS, [], array_slice($EXAMPLES, 0, 4));
