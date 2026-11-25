<?php
/**
 * Optional AI hook for the AIUseFlow layout preview.
 * DISABLED on purpose. Do not put API keys in this file.
 * This script must not call any paid API.
 */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
http_response_code(503);
echo json_encode([
  'ok' => false,
  'enabled' => false,
  'message' => 'The optional AI hook is disabled. The layout preview runs in the browser from templates only.'
], JSON_UNESCAPED_SLASHES);
