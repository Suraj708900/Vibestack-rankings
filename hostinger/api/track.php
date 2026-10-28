<?php
// POST /api/track {kind,type,id}: counts promo impressions/clicks, tool clicks, code/link copies. Helpful votes were removed from the site; 'vote' events are rejected. No personal data stored.
require __DIR__ . '/_boot.php';
if (vs_method() !== 'POST') vs_raw_json(405, ['ok' => false]);
$b = vs_body();
$kind = (string) ($b['kind'] ?? ''); $type = (string) ($b['type'] ?? ''); $id = (string) ($b['id'] ?? '');
$OK_KIND = ['promo', 'tool', 'code', 'link']; $OK_TYPE = ['impression', 'click', 'copy'];
if (!in_array($kind, $OK_KIND, true) || !in_array($type, $OK_TYPE, true) || !preg_match('/^[a-z0-9-]{1,60}$/', $id)) vs_raw_json(400, ['ok' => false]);
if (($kind === 'tool' && $type !== 'click') || (($kind === 'code' || $kind === 'link') && $type !== 'copy') || ($kind === 'promo' && !in_array($type, ['impression', 'click'], true))
  || ($kind === 'vote' && !in_array($type, ['up', 'down'], true)) || ($kind !== 'vote' && in_array($type, ['up', 'down'], true))) vs_raw_json(400, ['ok' => false]);
if (vs_is_bot()) { http_response_code(204); exit; }
if (vs_rate_limited('track', 120, 600)) { http_response_code(204); exit; }
try { vs_log_event($kind, $type, $id); http_response_code(204); exit; }
catch (Throwable $e) { error_log('track failed ' . $e->getMessage()); vs_raw_json(202, ['ok' => true, 'stored' => false]); }
