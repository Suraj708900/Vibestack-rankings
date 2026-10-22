<?php
// /api/ai (preview): Chat Playground, Coding Assistant, Website Builder.
// GET -> {enabled, models:[{key,label,tier,login}], user, limits}. POST {tool:'chat'|'code'|'site', model, messages:[{role,content}]} -> {reply, model, provider, fallback, usage}.
// Aiqana models need login; anonymous visitors get the free Groq model with per-IP limits. Per-user daily limit, site-wide daily spend estimate cap,
// max tokens per request. Logs metadata only (no prompt or reply text).
require __DIR__ . '/_boot.php';
require __DIR__ . '/_ai.php';
const AI_MAX_MSG = 16; const AI_MAX_CHARS = 6000; const AI_MAX_TOTAL = 24000;
$u = vs_current_user(); $L = ai_limits(); $models = ai_enabled_models();
if (vs_method() === 'GET') {
  header('Cache-Control: no-store');
  $out = []; foreach ($models as $k => $m) $out[] = ['key' => $k, 'label' => $m['label'], 'tier' => $m['provider'] === 'groq' ? 'free' : 'pro', 'login' => $m['provider'] !== 'groq',
    'price' => $m['provider'] === 'groq' ? null : ['in' => $m['in'], 'out' => $m['out'], 'unit' => 'USD per 1M tokens']];
  $used = $u ? ai_user_count_today(ai_who($u)) : null;
  vs_send_json(200, ['enabled' => (bool) $out, 'mode' => ai_mode() === 'mock' ? 'mock' : 'live', 'models' => $out, 'user' => $u ? ['name' => $u['name'], 'used_today' => $used] : null,
    'limits' => ['anon_hour' => $L['anon_hour'], 'anon_day' => $L['anon_day'], 'user_day' => $L['user_day']]]);
}
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (($_SERVER['HTTP_ORIGIN'] ?? '') === '' || !vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
if (vs_is_bot()) vs_send_json(403, ['error' => 'Forbidden.']);
if (!$models) vs_send_json(503, ['error' => 'AI tools are coming soon.', 'coming_soon' => true]);
$b = vs_body(); $tool = in_array($b['tool'] ?? '', AI_TOOLS, true) ? $b['tool'] : 'chat';
$mk = (string) ($b['model'] ?? ''); if (!isset($models[$mk])) $mk = $u ? (string) (vs_cfg('AI_DEFAULT_MODEL', 'deepseek-v4.1-flash')) : 'groq-oss-20b';
if (!isset($models[$mk])) $mk = (string) array_key_first($models);
$m = $models[$mk]; $pro = $m['provider'] === 'aiqana';
if ($pro && !$u) vs_send_json(401, ['error' => 'Please log in to use this model. Free model works without login. / इस मॉडल के लिए लॉग इन करें।', 'login' => true]);
$msgs = []; $total = 0;
foreach (array_slice(is_array($b['messages'] ?? null) ? $b['messages'] : [], -AI_MAX_MSG) as $x) {
  $role = ($x['role'] ?? '') === 'assistant' ? 'assistant' : 'user'; $c = trim((string) ($x['content'] ?? ''));
  if ($c === '') continue; $c = mb_substr($c, 0, AI_MAX_CHARS); $total += mb_strlen($c); $msgs[] = ['role' => $role, 'content' => $c];
}
if (!$msgs || end($msgs)['role'] !== 'user') vs_send_json(400, ['error' => 'Please type a message.']);
if ($total > AI_MAX_TOTAL) vs_send_json(400, ['error' => 'The conversation is too long. Start a new chat.']);
$who = ai_who($u); $anon = $u ? 0 : 1;
// limits: anonymous per IP (hour + day); logged-in per user per day for paid models; site-wide request cap
if (!$u && vs_rate_limited('ai_h', $L['anon_hour'], 3600)) vs_send_json(429, ['error' => "You've hit the hourly limit. Log in for more, or try again later."]);
if (!$u && vs_rate_limited('ai_d', $L['anon_day'], 86400)) vs_send_json(429, ['error' => "You've hit today's limit. Come back tomorrow."]);
if ($u && vs_rate_limited('ai_uh', max($L['anon_hour'], 30), 3600)) vs_send_json(429, ['error' => 'Too many requests this hour. Try again later.']);
if ($pro && ai_user_count_today($who) >= $L['user_day']) vs_send_json(429, ['error' => "You've used today's {$L['user_day']} requests on premium models. The free model is still available. / आज की सीमा पूरी हुई।", 'limit' => 'user_day']);
$sp = ai_spend_today(); if ((int) $sp['n'] >= $L['site_day']) vs_send_json(429, ['error' => 'The AI tools reached their daily limit for everyone. Please come back tomorrow.']);
$maxTok = $L['max_tokens'][$tool];
$conv = array_merge([['role' => 'system', 'content' => ai_system($tool)]], $msgs);
$worst = $pro ? ai_cost($m, ai_est_tokens($conv), $maxTok) : 0.0;
if (!ai_reserve($worst, $L['spend_cap'])) vs_send_json(429, ['error' => 'Premium models reached today\'s budget for the whole site. The free model is still available.', 'limit' => 'spend']);
$t0 = microtime(true); $r = ai_complete($mk, $conv, $tool, $maxTok); $ms = (int) ((microtime(true) - $t0) * 1000);
ai_settle($worst, (float) $r['cost']);
ai_log(['who' => $who, 'anon' => $anon, 'tool' => $tool, 'model' => $r['model'], 'provider' => $r['provider'], 'fallback' => $r['fallback'], 'status' => $r['ok'] ? 'ok' : 'error',
  'http' => (int) $r['http'], 'in_tok' => (int) ($r['in'] ?? 0), 'out_tok' => (int) ($r['out'] ?? 0), 'est_usd' => (float) $r['cost'], 'ms' => $ms]);
if (!$r['ok']) vs_send_json(502, ['error' => ($r['error'] ?? '') === 'busy' ? 'The model is busy right now. Try again in a minute.' : 'The AI service had a problem. Please try again.']);
vs_send_json(200, ['reply' => $r['text'], 'model' => $r['model'], 'label' => AI_MODELS[$r['model']]['label'] ?? $r['model'], 'provider' => $r['provider'] === 'mock' ? 'mock' : ($r['provider'] === 'groq' ? 'groq' : 'aiqana'),
  'fallback' => (bool) $r['fallback'], 'usage' => ['in' => (int) $r['in'], 'out' => (int) $r['out']]]);
