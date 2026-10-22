<?php
// AI provider layer (preview): aiqana | groq | mock, with fallback to Groq when Aiqana fails.
// Keys are read server-side only (private config.php, then env). Nothing here is sent to the browser except model ids/labels.
// Logging is metadata only (no prompt or reply text) in SQLite table ai_log.
if (!defined('VS_API')) { http_response_code(404); exit; }

// Allowlist: ids and USD per 1M token prices exactly as returned by GET https://aiqana.com/v1/models on 2026-10-22.
// 'groq' tier = free open model through Groq (anonymous OK). 'aiqana' tier = login required.
const AI_MODELS = [
  'groq-oss-20b'        => ['provider' => 'groq',   'id' => 'openai/gpt-oss-20b', 'label' => 'GPT-OSS 20B (free, Groq)', 'in' => 0.0, 'out' => 0.0],
  'deepseek-v4.1-flash' => ['provider' => 'aiqana', 'id' => 'deepseek-v4.1-flash', 'label' => 'DeepSeek V4.1 Flash', 'in' => 0.2, 'out' => 0.8],
  'mimo-v2.6-flash'     => ['provider' => 'aiqana', 'id' => 'mimo-v2.6-flash', 'label' => 'MiMo V2.6 Flash', 'in' => 0.2, 'out' => 0.8],
  'glm-5.3-flash'       => ['provider' => 'aiqana', 'id' => 'glm-5.3-flash', 'label' => 'GLM 5.3 Flash', 'in' => 0.6, 'out' => 2.4],
  'kimi-k2.7-code'      => ['provider' => 'aiqana', 'id' => 'kimi-k2.7-code', 'label' => 'Kimi K2.7 Code', 'in' => 1.8, 'out' => 7.2],
  'claude-haiku-4-5'    => ['provider' => 'aiqana', 'id' => 'claude-haiku-4-5', 'label' => 'Claude Haiku 4.5', 'in' => 1.8, 'out' => 7.2],
];
const AI_TOOLS = ['chat', 'code', 'site'];

function ai_secret(string $k): string { $v = (string) vs_cfg($k, ''); if ($v === '') $v = (string) (getenv($k) ?: ''); return $v; }
function ai_mode(): string { $m = strtolower((string) vs_cfg('AI_PROVIDER', getenv('AI_PROVIDER') ?: 'aiqana')); return in_array($m, ['aiqana', 'groq', 'mock'], true) ? $m : 'aiqana'; }
function ai_enabled_models(): array { // config AI_MODELS may narrow the allowlist (never widen it)
  $want = vs_cfg('AI_MODELS', null); $all = AI_MODELS;
  if (is_array($want) && $want) $all = array_intersect_key($all, array_flip($want));
  if (ai_mode() === 'groq') $all = array_filter($all, fn($m) => $m['provider'] === 'groq');
  if (ai_mode() !== 'mock') { if (ai_secret('GROQ_API_KEY') === '') $all = array_filter($all, fn($m) => $m['provider'] !== 'groq');
    if (ai_secret('AIQANA_API_KEY') === '') $all = array_filter($all, fn($m) => $m['provider'] !== 'aiqana'); }
  return $all;
}
function ai_limits(): array {
  $i = fn($k, $d) => (int) vs_cfg($k, $d) ?: $d; $f = fn($k, $d) => (float) vs_cfg($k, $d) ?: $d;
  return ['anon_hour' => $i('CHAT_PER_IP_HOUR', 20), 'anon_day' => $i('CHAT_PER_IP_DAY', 60), 'user_day' => $i('AI_USER_DAILY', 40),
    'site_day' => $i('CHAT_DAILY_CAP', 800), 'spend_cap' => $f('AI_DAILY_SPEND_CAP_USD', 2.0),
    'max_tokens' => ['chat' => $i('AI_MAX_TOKENS_CHAT', 800), 'code' => $i('AI_MAX_TOKENS_CODE', 1500), 'site' => $i('AI_MAX_TOKENS_SITE', 4000)]];
}
function ai_cost(array $m, int $in, int $out): float { return ($in * $m['in'] + $out * $m['out']) / 1e6; }
function ai_est_tokens(array $msgs): int { $n = 0; foreach ($msgs as $x) $n += (int) ceil(strlen((string) $x['content']) / 3) + 8; return $n; } // pessimistic (bytes/3)

function ai_db(): PDO {
  $db = vs_db();
  $db->exec('CREATE TABLE IF NOT EXISTS ai_log (ts INTEGER NOT NULL, day TEXT NOT NULL, who TEXT NOT NULL, anon INTEGER NOT NULL, tool TEXT NOT NULL, model TEXT NOT NULL,
      provider TEXT NOT NULL, fallback INTEGER NOT NULL DEFAULT 0, status TEXT NOT NULL, http INTEGER NOT NULL DEFAULT 0, in_tok INTEGER NOT NULL DEFAULT 0,
      out_tok INTEGER NOT NULL DEFAULT 0, est_usd REAL NOT NULL DEFAULT 0, ms INTEGER NOT NULL DEFAULT 0);
    CREATE INDEX IF NOT EXISTS ai_log_day ON ai_log(day, who);
    CREATE TABLE IF NOT EXISTS ai_spend (day TEXT PRIMARY KEY, usd REAL NOT NULL DEFAULT 0, reserved REAL NOT NULL DEFAULT 0, n INTEGER NOT NULL DEFAULT 0);');
  return $db;
}
function ai_who(?array $u): string { return substr(hash('sha256', ($u ? 'u:' . $u['k'] : 'ip:' . vs_ip()) . '|' . (string) vs_cfg('AUTH_SECRET', 'x')), 0, 16); }
function ai_user_count_today(string $who): int { $st = ai_db()->prepare("SELECT COUNT(*) FROM ai_log WHERE day=? AND who=? AND model<>'groq-oss-20b' AND status='ok'"); $st->execute([gmdate('Y-m-d'), $who]); return (int) $st->fetchColumn(); } // premium-tier successes (aiqana, or mock in tests)
function ai_spend_today(): array { $st = ai_db()->prepare('SELECT usd, reserved, n FROM ai_spend WHERE day=?'); $st->execute([gmdate('Y-m-d')]); $r = $st->fetch(PDO::FETCH_ASSOC); return $r ?: ['usd' => 0.0, 'reserved' => 0.0, 'n' => 0]; }
// Reserve worst-case cost atomically; false if it would cross the cap.
function ai_reserve(float $usd, float $cap): bool {
  $db = ai_db(); $d = gmdate('Y-m-d'); $db->beginTransaction();
  try { $db->prepare('INSERT OR IGNORE INTO ai_spend(day) VALUES(?)')->execute([$d]);
    $st = $db->prepare('SELECT usd + reserved FROM ai_spend WHERE day=?'); $st->execute([$d]);
    if ((float) $st->fetchColumn() + $usd > $cap) { $db->commit(); return false; }
    $db->prepare('UPDATE ai_spend SET reserved = reserved + ?, n = n + 1 WHERE day=?')->execute([$usd, $d]); $db->commit(); return true;
  } catch (Throwable $e) { $db->rollBack(); throw $e; }
}
function ai_settle(float $reserved, float $actual): void { ai_db()->prepare('UPDATE ai_spend SET reserved = MAX(0, reserved - ?), usd = usd + ? WHERE day=?')->execute([$reserved, $actual, gmdate('Y-m-d')]); }
function ai_log(array $r): void {
  try { ai_db()->prepare('INSERT INTO ai_log(ts,day,who,anon,tool,model,provider,fallback,status,http,in_tok,out_tok,est_usd,ms) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)')
    ->execute([time(), gmdate('Y-m-d'), $r['who'], $r['anon'], $r['tool'], $r['model'], $r['provider'], $r['fallback'], $r['status'], $r['http'], $r['in_tok'], $r['out_tok'], $r['est_usd'], $r['ms']]);
  } catch (Throwable $e) { error_log('ai log: ' . $e->getMessage()); }
}

function ai_http(string $base, string $key, array $payload, int $timeout): array {
  $proto = str_starts_with($base, 'http://127.0.0.1') ? (CURLPROTO_HTTP | CURLPROTO_HTTPS) : CURLPROTO_HTTPS; // plain http only for a local test mock
  $ch = curl_init(rtrim($base, '/') . '/chat/completions');
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => $timeout, CURLOPT_CONNECTTIMEOUT => 6, CURLOPT_PROTOCOLS => $proto,
    CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $key, 'Content-Type: application/json', 'User-Agent: aiuseflow-ai/1'], CURLOPT_POSTFIELDS => json_encode($payload)]);
  $r = curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE); curl_close($ch);
  return [$code, is_string($r) ? json_decode($r, true) : null];
}
function ai_mock(array $msgs, string $tool): array {
  $last = (string) end($msgs)['content'];
  if (str_contains($last, '[[fail]]')) return ['ok' => false, 'http' => 500, 'error' => 'mock failure'];
  $t = $tool === 'site' ? "```html\n<!doctype html><html><head><meta charset=\"utf-8\"><title>Mock</title></head><body><h1>Mock page</h1><p>" . htmlspecialchars(mb_substr($last, 0, 60)) . "</p><script>document.body.dataset.ok='1'</script></body></html>\n```"
    : ($tool === 'code' ? "Here is the code:\n```js\nconsole.log('mock');\n```" : 'Mock reply (' . count($msgs) . ' messages).');
  return ['ok' => true, 'http' => 200, 'text' => $t, 'in' => ai_est_tokens($msgs), 'out' => (int) ceil(strlen($t) / 3)];
}
function ai_upstream(string $provider, string $modelId, array $msgs, int $maxTok): array {
  if ($provider === 'aiqana') { $base = (string) vs_cfg('AIQANA_BASE_URL', 'https://aiqana.com/v1') ?: 'https://aiqana.com/v1'; $key = ai_secret('AIQANA_API_KEY'); $tokField = 'max_tokens'; $to = (int) vs_cfg('AIQANA_TIMEOUT', 45) ?: 45; }
  else { $base = (string) vs_cfg('GROQ_BASE_URL', 'https://api.groq.com/openai/v1') ?: 'https://api.groq.com/openai/v1'; $key = ai_secret('GROQ_API_KEY'); $tokField = 'max_completion_tokens'; $to = 25; }
  if ($key === '') return ['ok' => false, 'http' => 0, 'error' => 'no key'];
  [$code, $j] = ai_http($base, $key, ['model' => $modelId, 'messages' => $msgs, 'temperature' => 0.4, $tokField => $maxTok], $to);
  $text = is_array($j) ? (string) ($j['choices'][0]['message']['content'] ?? '') : '';
  if ($code !== 200 || $text === '') return ['ok' => false, 'http' => $code, 'error' => $code === 429 ? 'busy' : 'upstream'];
  return ['ok' => true, 'http' => 200, 'text' => $text, 'in' => (int) ($j['usage']['prompt_tokens'] ?? ai_est_tokens($msgs)), 'out' => (int) ($j['usage']['completion_tokens'] ?? ceil(strlen($text) / 3))];
}
// One completion with fallback: Aiqana error -> Groq free model (if a Groq key exists). Returns ok/text/usage/provider/model/fallback/cost.
function ai_complete(string $modelKey, array $msgs, string $tool, int $maxTok): array {
  $m = AI_MODELS[$modelKey]; $mode = ai_mode();
  if ($mode === 'mock') { $r = ai_mock($msgs, $tool); return $r + ['provider' => 'mock', 'model' => $modelKey, 'fallback' => 0, 'cost' => $r['ok'] ? ai_cost($m, $r['in'], $r['out']) : 0.0]; }
  $r = ai_upstream($m['provider'], $m['id'], $msgs, $maxTok);
  if ($r['ok']) return $r + ['provider' => $m['provider'], 'model' => $modelKey, 'fallback' => 0, 'cost' => ai_cost($m, $r['in'], $r['out'])];
  if ($m['provider'] === 'aiqana' && ai_secret('GROQ_API_KEY') !== '' && vs_cfg('AI_FALLBACK_GROQ', true)) {
    $g = AI_MODELS['groq-oss-20b']; $r2 = ai_upstream('groq', $g['id'], $msgs, min($maxTok, 2000));
    if ($r2['ok']) return $r2 + ['provider' => 'groq', 'model' => 'groq-oss-20b', 'fallback' => 1, 'cost' => 0.0, 'primary_http' => $r['http']];
    return $r2 + ['provider' => 'groq', 'model' => 'groq-oss-20b', 'fallback' => 1, 'cost' => 0.0];
  }
  return $r + ['provider' => $m['provider'], 'model' => $modelKey, 'fallback' => 0, 'cost' => 0.0];
}
function ai_system(string $tool): string {
  $base = ' Reply in the user\'s language (Hindi, Hinglish or English). If you are not sure about a price, limit or fact, say so instead of guessing. Do not ask for personal data.';
  if ($tool === 'code') return 'You are the AIUseFlow Coding Assistant. Give correct, minimal, runnable code in fenced code blocks with a language tag, then a short explanation (under 150 words). Point out security issues. Never invent library APIs; say when you are unsure.' . $base;
  if ($tool === 'site') return 'You are the AIUseFlow Website Builder. Output ONE complete self-contained HTML5 file in a single ```html code block and nothing else: inline CSS and JS only, no external scripts, fonts, images or network requests (use CSS shapes, emoji or inline SVG), mobile-responsive, accessible, modern look. Text content in the language of the request.';
  return 'You are the AIUseFlow playground assistant on aiuseflow.com, helping vibe coders and indie builders. Be concise and practical (under 250 words unless code is needed).' . $base;
}
