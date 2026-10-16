<?php
define('VS_API', 1);
require __DIR__ . '/_lib.php';
set_exception_handler(function ($e) { error_log('vs uncaught: ' . $e->getMessage()); if (!headers_sent()) vs_send_json(500, ['error' => 'Something went wrong. Please try again.']); });
