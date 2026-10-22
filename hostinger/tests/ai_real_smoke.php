<?php
// REAL Aiqana smoke test (box only). Key from env AIQANA_API_KEY, never printed. Hard budget: stops when the estimated total would pass $BUDGET.
// Run: API_DIR=... VS_PRIVATE_DIR=<dir with config.php without keys> php ai_real_smoke.php
define('VS_API', 1); require getenv('API_DIR') . '/_lib.php'; require getenv('API_DIR') . '/_ai.php';
$BUDGET = 0.05; $spent = 0.0; $mk = getenv('MODEL') ?: 'deepseek-v4.1-flash'; $m = AI_MODELS[$mk];
$cases = [['chat', 'Reply in Hindi, one short sentence: what is an API?', 120], ['code', 'PHP function is_valid_pin(string $p): bool for 6-digit Indian PIN codes. Code only.', 300], ['site', 'Tiny landing page for a chai stall named Chai Point, one heading, one button.', 1500]];
foreach ($cases as [$tool, $q, $max]) {
  $conv = [['role' => 'system', 'content' => ai_system($tool)], ['role' => 'user', 'content' => $q]];
  $worst = ai_cost($m, ai_est_tokens($conv), $max); if ($spent + $worst > $BUDGET) { echo "skip $tool (budget)\n"; continue; }
  $t = microtime(true); $r = ai_complete($mk, $conv, $tool, $max); $ms = (int) ((microtime(true) - $t) * 1000);
  $spent += $r['cost'];
  $snip = preg_replace('/\s+/', ' ', mb_substr((string) ($r['text'] ?? ''), 0, $tool === 'site' ? 90 : 160));
  printf("%-4s ok=%s provider=%s model=%s fallback=%d http=%d in=%d out=%d est=$%.6f %dms | %s\n", $tool, $r['ok'] ? 'yes' : 'no', $r['provider'], $r['model'], $r['fallback'], $r['http'], $r['in'] ?? 0, $r['out'] ?? 0, $r['cost'], $ms, $snip);
  if ($tool === 'site' && $r['ok']) { preg_match('/```html\s*(.*?)```/s', $r['text'], $mm); echo '     site html: ' . (isset($mm[1]) && stripos($mm[1], '<html') !== false ? 'complete html block, ' . strlen($mm[1]) . " bytes\n" : "NO html block\n"); }
}
printf("TOTAL estimated cost (usage x /v1/models price): $%.6f (budget $%.2f)\n", $spent, $BUDGET);
