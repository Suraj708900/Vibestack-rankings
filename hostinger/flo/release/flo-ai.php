<?php
/* Disabled hook for a future free AI key. Intentionally returns 503 and calls nothing. Do not put keys in this file. */
header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); http_response_code(503);
echo json_encode(['ok' => false, 'enabled' => false, 'message' => 'The AI hook for Flo is disabled. Flo answers from site pages only.']);
