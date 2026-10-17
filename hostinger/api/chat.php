<?php
// /api/chat: AI Playground chat + agent demo via Groq (OpenAI-compatible). GROQ_API_KEY lives only in the private config.php.
// GET -> {enabled}. POST {mode:'chat'|'agent', messages:[{role,content}]} -> {reply, steps}. Same-origin only, per-IP hourly + daily limits,
// global daily cap on upstream calls, model allow-list (client cannot pick), prompts are never logged or stored.
require __DIR__ . '/_boot.php';
const CHAT_MAX_MSG = 12; const CHAT_MAX_CHARS = 4000; const CHAT_MAX_TOTAL = 16000; const CHAT_AGENT_STEPS = 3;
$key = (string) vs_cfg('GROQ_API_KEY');
$model = (string) vs_cfg('GROQ_MODEL', 'openai/gpt-oss-20b'); if ($model === '') $model = 'openai/gpt-oss-20b';
$perHour = (int) vs_cfg('CHAT_PER_IP_HOUR', 20) ?: 20; $perDay = (int) vs_cfg('CHAT_PER_IP_DAY', 60) ?: 60; $cap = (int) vs_cfg('CHAT_DAILY_CAP', 800) ?: 800;
if (vs_method() === 'GET') { header('Cache-Control: no-store'); vs_send_json(200, ['enabled' => $key !== '', 'limits' => ['per_ip_hour' => $perHour, 'per_ip_day' => $perDay]]); }
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (($_SERVER['HTTP_ORIGIN'] ?? '') === '' || !vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
if ($key === '') vs_send_json(503, ['error' => 'The live demo is coming soon.', 'coming_soon' => true]);
if (vs_is_bot()) vs_send_json(403, ['error' => 'Forbidden.']);
if (vs_rate_limited('chat_h', $perHour, 3600)) vs_send_json(429, ['error' => "You've hit the hourly limit for the free demo. Try again in a while."]);
if (vs_rate_limited('chat_d', $perDay, 86400)) vs_send_json(429, ['error' => "You've hit today's limit for the free demo. Come back tomorrow."]);
$b = vs_body(); $mode = ($b['mode'] ?? '') === 'agent' ? 'agent' : 'chat';
$msgs = []; $total = 0;
foreach (array_slice(is_array($b['messages'] ?? null) ? $b['messages'] : [], -CHAT_MAX_MSG) as $m) {
  $role = ($m['role'] ?? '') === 'assistant' ? 'assistant' : 'user'; $c = trim((string) ($m['content'] ?? ''));
  if ($c === '') continue; $c = mb_substr($c, 0, CHAT_MAX_CHARS); $total += mb_strlen($c); $msgs[] = ['role' => $role, 'content' => $c];
}
if (!$msgs || end($msgs)['role'] !== 'user') vs_send_json(400, ['error' => 'Please type a message.']);
if ($total > CHAT_MAX_TOTAL) vs_send_json(400, ['error' => 'The conversation is too long. Refresh the page to start over.']);

function chat_cap_hit(int $cap): bool { // atomic per-day counter of upstream calls (all visitors)
  $db = vs_db(); $db->exec('CREATE TABLE IF NOT EXISTS chat_daily (day TEXT PRIMARY KEY, n INTEGER NOT NULL)');
  $d = gmdate('Y-m-d'); $db->prepare('INSERT INTO chat_daily(day,n) VALUES(?,1) ON CONFLICT(day) DO UPDATE SET n=n+1')->execute([$d]);
  $st = $db->prepare('SELECT n FROM chat_daily WHERE day=?'); $st->execute([$d]); return (int) $st->fetchColumn() > $cap;
}
function chat_call(string $key, array $payload): array {
  $base = rtrim((string) vs_cfg('GROQ_BASE_URL', 'https://api.groq.com/openai/v1'), '/') ?: 'https://api.groq.com/openai/v1';
  $proto = str_starts_with($base, 'http://127.0.0.1') ? (CURLPROTO_HTTP | CURLPROTO_HTTPS) : CURLPROTO_HTTPS; // plain http only for a local test mock
  $ch = curl_init($base . '/chat/completions');
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 25, CURLOPT_CONNECTTIMEOUT => 6, CURLOPT_PROTOCOLS => $proto,
    CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $key, 'Content-Type: application/json', 'User-Agent: aiuseflow-playground/1'], CURLOPT_POSTFIELDS => json_encode($payload)]);
  $r = curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE); curl_close($ch);
  return [$code, is_string($r) ? json_decode($r, true) : null];
}
// ---- read-only agent tools (no network, no eval) ----
function tool_search(string $q): array {
  $idx = vs_read_json_file(vs_public_dir() . '/search-index.json') ?? []; $w = array_values(array_filter(preg_split('/\W+/u', mb_strtolower($q)) ?: [], fn($x) => mb_strlen($x) > 1));
  if (!$w) return ['results' => []]; $out = [];
  foreach ($idx as $d) { $t = mb_strtolower((string) ($d['t'] ?? '')); $k = mb_strtolower(($d['t'] ?? '') . ' ' . ($d['d'] ?? '') . ' ' . ($d['k'] ?? '')); $s = 0;
    foreach ($w as $x) { if (str_contains($t, $x)) $s += 4; elseif (str_contains($k, $x)) $s += 1; }
    if ($s > 0) $out[] = [$s, ['name' => $d['t'], 'type' => $d['y'], 'url' => vs_site_url() . $d['u'], 'about' => mb_substr((string) ($d['d'] ?? ''), 0, 140)]]; }
  usort($out, fn($a, $b) => $b[0] <=> $a[0]); return ['results' => array_map(fn($x) => $x[1], array_slice($out, 0, 6))];
}
function tool_apis(string $q): array {
  $j = vs_read_json_file(vs_public_dir() . '/data/free-apis.json') ?? []; $q = mb_strtolower(trim($q)); $out = [];
  foreach (($j['apis'] ?? []) as $a) { $n = mb_strtolower($a['name']); $c = mb_strtolower($a['category']);
    if ($q === '' || str_contains($n, $q) || str_contains($q, explode(' ', $n)[0]) || $c === $q || str_contains($q, $c))
      $out[] = ['name' => $a['name'], 'category' => $a['category'], 'free_tier' => $a['free_tier'], 'auth' => $a['auth'], 'checked_on' => $a['verified'], 'signup' => $a['signup_url'], 'source' => $a['pricing_source'][0] ?? ''];
  }
  return ['matches' => array_slice($out, 0, 4), 'note' => 'Free-tier text read from official pricing pages on the checked_on date.'];
}
function calc_eval(string $e): float { $e = str_replace(['×', '÷', ','], ['*', '/', ''], $e); if (!preg_match('/^[0-9+\-*\/%^(). ]{1,200}$/', $e)) throw new InvalidArgumentException('Only numbers and + - * / % ^ ( ) are allowed.');
  $t = []; preg_match_all('/\d+(?:\.\d+)?|[+\-*\/%^()]/', $e, $m); $t = $m[0]; $i = 0;
  $expr = null; $term = null; $fac = null; $pow = null;
  $pow = function () use (&$t, &$i, &$expr, &$pow): float { $tk = $t[$i] ?? null;
    if ($tk === '(') { $i++; $v = $expr(); if (($t[$i] ?? null) !== ')') throw new InvalidArgumentException('Missing )'); $i++; }
    elseif ($tk === '-') { $i++; return -$pow(); } elseif ($tk !== null && is_numeric($tk)) { $i++; $v = (float) $tk; } else throw new InvalidArgumentException('Bad expression');
    if (($t[$i] ?? null) === '^') { $i++; $v = $v ** $pow(); } return $v; };
  $term = function () use (&$t, &$i, &$pow): float { $v = $pow(); while (in_array($t[$i] ?? null, ['*', '/', '%'], true)) { $op = $t[$i++]; $r = $pow();
    if ($op !== '*' && $r == 0) throw new InvalidArgumentException('Division by zero'); $v = $op === '*' ? $v * $r : ($op === '/' ? $v / $r : fmod($v, $r)); } return $v; };
  $expr = function () use (&$t, &$i, &$term): float { $v = $term(); while (in_array($t[$i] ?? null, ['+', '-'], true)) { $op = $t[$i++]; $r = $term(); $v = $op === '+' ? $v + $r : $v - $r; } return $v; };
  $v = $expr(); if ($i !== count($t)) throw new InvalidArgumentException('Bad expression'); if (!is_finite($v)) throw new InvalidArgumentException('Result is not finite'); return $v; }
function tool_run(string $name, array $args): array {
  try {
    if ($name === 'search_aiuseflow_tools') { $r = tool_search((string) ($args['query'] ?? '')); return [$r, count($r['results']) . ' results']; }
    if ($name === 'get_free_api_limits') { $r = tool_apis((string) ($args['name'] ?? '')); return [$r, count($r['matches']) . ' matching APIs']; }
    if ($name === 'calculator') { $v = calc_eval((string) ($args['expression'] ?? '')); $v = round($v, 10); return [['result' => $v], '= ' . $v]; }
  } catch (Throwable $e) { return [['error' => $e->getMessage()], 'error: ' . $e->getMessage()]; }
  return [['error' => 'unknown tool'], 'unknown tool'];
}
$TOOLS = [
  ['type' => 'function', 'function' => ['name' => 'search_aiuseflow_tools', 'description' => 'Search the AIUseFlow directory (AI tools, open-source projects, free APIs, guides). Returns names, types and URLs.', 'parameters' => ['type' => 'object', 'properties' => ['query' => ['type' => 'string', 'description' => 'Keywords, e.g. "open source cursor alternative"']], 'required' => ['query']]]],
  ['type' => 'function', 'function' => ['name' => 'get_free_api_limits', 'description' => 'Look up checked free-tier limits for an API provider or category (llm, speech, search, scraping, database, auth, email, embeddings, image).', 'parameters' => ['type' => 'object', 'properties' => ['name' => ['type' => 'string', 'description' => 'Provider name like "Groq" or a category like "llm"']], 'required' => ['name']]]],
  ['type' => 'function', 'function' => ['name' => 'calculator', 'description' => 'Evaluate an arithmetic expression with + - * / % ^ and parentheses.', 'parameters' => ['type' => 'object', 'properties' => ['expression' => ['type' => 'string']], 'required' => ['expression']]]],
];
$SYS = $mode === 'agent'
  ? 'You are the AIUseFlow agent demo on aiuseflow.com. Use the tools to answer questions about AI tools, open-source projects and free API limits; never invent limits, prices or numbers, and cite the URL or checked_on date the tools return. Use calculator for any arithmetic. Keep answers under 180 words. Today is ' . gmdate('Y-m-d') . '.'
  : 'You are the AIUseFlow playground assistant on aiuseflow.com, helping vibe coders and indie builders. Be concise and practical (under 250 words unless code is needed). If you are not sure about a price, limit or fact, say so instead of guessing. Do not ask for personal data.';
$conv = array_merge([['role' => 'system', 'content' => $SYS]], $msgs); $steps = [];
$base = ['model' => $model, 'temperature' => 0.4, 'max_completion_tokens' => 800];
for ($step = 0; $step <= CHAT_AGENT_STEPS; $step++) {
  if (chat_cap_hit($cap)) vs_send_json(429, ['error' => 'The free demo has reached its daily limit for everyone. Please come back tomorrow.']);
  $p = $base + ['messages' => $conv];
  if ($mode === 'agent') { $p['tools'] = $TOOLS; $p['tool_choice'] = $step < CHAT_AGENT_STEPS ? 'auto' : 'none'; }
  [$code, $j] = chat_call($key, $p);
  if ($code === 429) vs_send_json(429, ['error' => 'The model is busy right now (provider rate limit). Try again in a minute.']);
  if ($code < 200 || $code >= 300 || !is_array($j)) { error_log('vs chat upstream ' . $code); vs_send_json(502, ['error' => 'The model did not answer. Please try again.']); }
  $msg = $j['choices'][0]['message'] ?? []; $calls = $msg['tool_calls'] ?? [];
  if ($mode !== 'agent' || !$calls) vs_send_json(200, ['reply' => (string) ($msg['content'] ?? ''), 'steps' => $steps, 'model' => $model]);
  $conv[] = ['role' => 'assistant', 'content' => $msg['content'] ?? null, 'tool_calls' => $calls];
  foreach (array_slice($calls, 0, 3) as $c) {
    $fn = (string) ($c['function']['name'] ?? ''); $args = json_decode((string) ($c['function']['arguments'] ?? '{}'), true); if (!is_array($args)) $args = [];
    [$res, $sum] = tool_run($fn, $args); $steps[] = ['tool' => $fn, 'args' => $args, 'summary' => $sum];
    $conv[] = ['role' => 'tool', 'tool_call_id' => (string) ($c['id'] ?? ''), 'content' => json_encode($res, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)];
  }
}
vs_send_json(200, ['reply' => 'I could not finish within the step limit. Try a simpler question.', 'steps' => $steps, 'model' => $model]);
