<?php
// Unit tests for _ai.php. Run: VS_PRIVATE_DIR=<dir with config.php> php ai_unit.php
define('VS_API', 1); require getenv('API_DIR') . '/_lib.php'; require getenv('API_DIR') . '/_ai.php';
$fail = 0; $n = 0; function ok($c, $m) { global $fail, $n; $n++; echo ($c ? "  PASS " : "  FAIL ") . $m . "\n"; if (!$c) $fail++; }
$case = getenv('CASE');
if ($case === 'mock') {
  ok(ai_mode() === 'mock', 'mode mock');
  ok(abs(ai_cost(AI_MODELS['deepseek-v4.1-flash'], 1000000, 1000000) - 1.0) < 1e-9, 'cost deepseek 1M in+1M out = $1.00 (0.2+0.8)');
  ok(ai_cost(AI_MODELS['groq-oss-20b'], 5000, 5000) == 0.0, 'groq cost 0');
  ok(count(ai_enabled_models()) === count(AI_MODELS), 'mock enables full allowlist');
  $r = ai_complete('deepseek-v4.1-flash', [['role' => 'user', 'content' => 'hi']], 'chat', 100); ok($r['ok'] && $r['provider'] === 'mock', 'mock completion');
  $r = ai_complete('deepseek-v4.1-flash', [['role' => 'user', 'content' => 'x [[fail]]']], 'chat', 100); ok(!$r['ok'], 'mock failure path');
  $r = ai_complete('glm-5.3-flash', [['role' => 'user', 'content' => 'page']], 'site', 100); ok(str_contains($r['text'], '```html'), 'mock site returns html block');
  ok(ai_reserve(1.5, 2.0), 'reserve 1.5 under cap 2'); ok(!ai_reserve(0.6, 2.0), 'reserve 0.6 more refused (2.1 > 2)');
  ai_settle(1.5, 0.1); $s = ai_spend_today(); ok(abs($s['usd'] - 0.1) < 1e-9 && abs($s['reserved']) < 1e-9, 'settle frees reservation, records actual');
  ok(ai_reserve(1.8, 2.0), 'after settle, budget available again');
  ok(str_contains(ai_system('code'), 'fenced code blocks') && str_contains(ai_system('site'), 'ONE complete'), 'system prompts per tool');
  ok(ai_limits()['spend_cap'] == 2.0 && ai_limits()['max_tokens']['site'] === 4000, 'default limits');
}
if ($case === 'fallback') { // aiqana -> mock upstream returning 500, groq -> mock upstream ok
  ok(ai_mode() === 'aiqana', 'mode aiqana');
  $r = ai_complete('deepseek-v4.1-flash', [['role' => 'user', 'content' => 'hi']], 'chat', 123);
  ok($r['ok'] && $r['provider'] === 'groq' && $r['fallback'] === 1, 'aiqana 500 -> fell back to groq');
  ok(str_contains($r['text'], 'model=openai/gpt-oss-20b') && $r['cost'] == 0.0, 'fallback used groq model, cost 0');
}
if ($case === 'aiqana_ok') {
  $r = ai_complete('deepseek-v4.1-flash', [['role' => 'user', 'content' => 'hi']], 'code', 321);
  ok($r['ok'] && $r['provider'] === 'aiqana' && !$r['fallback'], 'aiqana ok, no fallback');
  ok(str_contains($r['text'], 'model=deepseek-v4.1-flash max=321'), 'sends verified model id + max_tokens');
  ok(abs($r['cost'] - (100 * 0.2 + 50 * 0.8) / 1e6) < 1e-12, 'cost from usage');
}
if ($case === 'nokeys') { ok(ai_enabled_models() === [], 'no keys -> no models'); }
echo "$case: " . ($n - $fail) . "/$n passed\n"; exit($fail ? 1 : 0);
