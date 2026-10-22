<?php
// Fake OpenAI-compatible upstream for tests. Model "fail-*" or Aiqana port => behaviour from env MOCK_MODE (ok|500|429).
$b = json_decode(file_get_contents('php://input'), true) ?: []; $mode = getenv('MOCK_MODE') ?: 'ok';
header('Content-Type: application/json');
if (!str_starts_with($_SERVER['HTTP_AUTHORIZATION'] ?? '', 'Bearer ')) { http_response_code(401); echo '{"error":"no auth"}'; return; }
if ($mode !== 'ok') { http_response_code((int) $mode); echo '{"error":{"message":"mock"}}'; return; }
echo json_encode(['choices' => [['message' => ['role' => 'assistant', 'content' => 'upstream-ok model=' . ($b['model'] ?? '?') . ' max=' . ($b['max_tokens'] ?? $b['max_completion_tokens'] ?? '?')]]], 'usage' => ['prompt_tokens' => 100, 'completion_tokens' => 50]]);
