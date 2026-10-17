<?php
// /api/account: GET profile + saved tools; POST {action:'save'|'unsave', slug}; DELETE {password} (or {confirm:'DELETE'} for social-only accounts) deletes the account plus its upvotes/reviews.
require __DIR__ . '/_boot.php';
$u = vs_current_user();
if (!$u) vs_send_json(401, ['error' => 'Please log in.']);
$m = vs_method();
if ($m === 'GET') vs_send_json(200, vs_public_user($u));
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
$b = vs_body();
if ($m === 'POST') {
  $slug = strtolower((string) ($b['slug'] ?? ''));
  if (!preg_match('/^[a-z0-9-]{1,60}$/', $slug)) vs_send_json(400, ['error' => 'Invalid tool.']);
  $s = array_values(array_unique(array_map('strval', $u['saved'] ?? [])));
  $act = $b['action'] ?? '';
  if ($act === 'save') { if (count($s) >= 500) vs_send_json(400, ['error' => 'Save limit reached.']); if (!in_array($slug, $s, true)) $s[] = $slug; }
  elseif ($act === 'unsave') $s = array_values(array_filter($s, fn($x) => $x !== $slug));
  else vs_send_json(400, ['error' => 'Invalid action.']);
  $u['saved'] = $s; vs_save_user($u); vs_send_json(200, ['saved' => $s]);
}
if ($m === 'DELETE') {
  if ((string) ($u['pw'] ?? '') === '') { // social-only account (Google/GitHub/Facebook): no password exists, confirm by typing DELETE
    if (trim((string) ($b['confirm'] ?? '')) !== 'DELETE') vs_send_json(400, ['error' => 'Type DELETE (in capitals) to confirm.']);
  } elseif (!vs_verify_password((string) ($b['password'] ?? ''), (string) $u['pw'])) vs_send_json(401, ['error' => 'Invalid password.']);
  try { $db = vs_db(); foreach (['upvotes', 'reviews'] as $tb) { $db->exec("CREATE TABLE IF NOT EXISTS $tb (slug TEXT, user_k TEXT)"); $db->prepare("DELETE FROM $tb WHERE user_k=?")->execute([$u['k']]); } } catch (Throwable $e) { error_log('vs delete community: ' . $e->getMessage()); }
  vs_delete_user($u['k']); vs_set_cookie('', 0); vs_send_json(200, ['ok' => true, 'deleted' => true]);
}
vs_send_json(405, ['error' => 'Method not allowed.']);
