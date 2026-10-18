<?php
// /api/moderate (Authorization: Bearer ADMIN_TOKEN): tool submissions queue + review removal.
// GET -> {submissions[], reviews[], pcomments[]}; POST {action:'status', id, status:'approved'|'rejected'|'pending'} | {action:'delete', id} | {action:'remove_review', slug, user_k}
//   | {action:'remove_pcomment', id} (product comments/reviews from api/product.php).
require __DIR__ . '/_boot.php';
header('X-Robots-Tag: noindex');
if (!vs_is_admin()) vs_send_json(401, ['error' => 'Unauthorized.']);
$sd = vs_storage('submissions'); $idok = fn($id) => (bool) preg_match('/^S[0-9]{12}[0-9A-F]{6}$/', (string) $id);
if (vs_method() === 'GET') {
  $s = []; foreach (array_slice(glob($sd . '/S*.json') ?: [], -1000) as $f) { $o = vs_read_json_file($f); if ($o) $s[] = $o; }
  usort($s, fn($a, $b) => strcmp((string) $b['created'], (string) $a['created']));
  $r = []; try { $db = vs_db(); $db->exec('CREATE TABLE IF NOT EXISTS reviews (slug TEXT NOT NULL, user_k TEXT NOT NULL, name TEXT NOT NULL, stars INTEGER NOT NULL, title TEXT NOT NULL, body TEXT NOT NULL, used_for TEXT NOT NULL, ts TEXT NOT NULL, PRIMARY KEY(slug, user_k))');
    $r = $db->query('SELECT slug,user_k,name,stars,title,body,ts FROM reviews ORDER BY ts DESC LIMIT 200')->fetchAll(PDO::FETCH_ASSOC); } catch (Throwable $e) {}
  $pc = []; try { $pc = vs_db()->query("SELECT id,slug,name,body,stars,verified,status,ts FROM pcomments ORDER BY id DESC LIMIT 300")->fetchAll(PDO::FETCH_ASSOC); } catch (Throwable $e) {}
  vs_send_json(200, ['submissions' => $s, 'reviews' => $r, 'pcomments' => $pc]);
}
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
$b = vs_body(); $act = (string) ($b['action'] ?? '');
if ($act === 'remove_review') { $slug = (string) ($b['slug'] ?? ''); $k = (string) ($b['user_k'] ?? '');
  if (!preg_match('/^[a-z0-9-]{1,80}$/', $slug) || !preg_match('/^[a-f0-9]{64}$/', $k)) vs_send_json(400, ['error' => 'Bad review.']);
  vs_db()->prepare('DELETE FROM reviews WHERE slug=? AND user_k=?')->execute([$slug, $k]); vs_send_json(200, ['ok' => true]); }
if ($act === 'remove_pcomment') { $pid = (int) ($b['id'] ?? 0); if ($pid < 1) vs_send_json(400, ['error' => 'Bad comment.']);
  try { vs_db()->prepare('DELETE FROM pcomments WHERE id=?')->execute([$pid]); } catch (Throwable $e) {} vs_send_json(200, ['ok' => true]); }
$id = (string) ($b['id'] ?? ''); if (!$idok($id)) vs_send_json(400, ['error' => 'Bad id.']); $p = $sd . '/' . $id . '.json'; $o = vs_read_json_file($p); if (!$o) vs_send_json(404, ['error' => 'Not found.']);
if ($act === 'delete') { @unlink($p); vs_send_json(200, ['ok' => true]); }
if ($act === 'status') { $st = (string) ($b['status'] ?? ''); if (!in_array($st, ['approved', 'rejected', 'pending'], true)) vs_send_json(400, ['error' => 'Bad status.']);
  $o['status'] = $st; $o['reviewed'] = vs_iso_now(); vs_write_json_file($p, $o); vs_send_json(200, ['ok' => true, 'submission' => $o]); }
vs_send_json(400, ['error' => 'Invalid action.']);
