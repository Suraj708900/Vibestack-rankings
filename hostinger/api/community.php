<?php
// /api/community: per-tool upvotes and reviews from real, logged-in users only (one upvote + one review per account; nothing seeded).
// GET ?slug=x -> {upvotes, voted, count, avg (null below 3 reviews), reviews[]}. POST {action:'upvote'|'unvote'|'review'|'delete_review', slug, ...}.
require __DIR__ . '/_boot.php';
function cm_db(): PDO { $db = vs_db(); $db->exec('CREATE TABLE IF NOT EXISTS upvotes (slug TEXT NOT NULL, user_k TEXT NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY(slug, user_k));
  CREATE TABLE IF NOT EXISTS reviews (slug TEXT NOT NULL, user_k TEXT NOT NULL, name TEXT NOT NULL, stars INTEGER NOT NULL, title TEXT NOT NULL, body TEXT NOT NULL, used_for TEXT NOT NULL, ts TEXT NOT NULL, PRIMARY KEY(slug, user_k));'); return $db; }
function cm_valid_slug(string $s): bool { static $set = null; if (!preg_match('/^[a-z0-9-]{1,80}$/', $s)) return false;
  $set ??= array_flip(vs_read_json_file(vs_public_dir() . '/data/tool-slugs.json') ?? []); return isset($set[$s]); }
function cm_display_name(string $n): string { $p = preg_split('/\s+/', trim($n)) ?: ['User']; $f = mb_substr($p[0], 0, 30); return count($p) > 1 ? $f . ' ' . mb_substr(end($p), 0, 1) . '.' : $f; }
$m = vs_method(); $u = vs_current_user();
if ($m === 'GET') {
  $slug = strtolower((string) ($_GET['slug'] ?? '')); if (!cm_valid_slug($slug)) vs_send_json(404, ['error' => 'Unknown tool.']);
  $db = cm_db(); $st = $db->prepare('SELECT COUNT(*) FROM upvotes WHERE slug=?'); $st->execute([$slug]); $n = (int) $st->fetchColumn();
  $voted = false; if ($u) { $st = $db->prepare('SELECT 1 FROM upvotes WHERE slug=? AND user_k=?'); $st->execute([$slug, $u['k']]); $voted = (bool) $st->fetchColumn(); }
  $st = $db->prepare('SELECT user_k,name,stars,title,body,used_for,ts FROM reviews WHERE slug=? ORDER BY ts DESC LIMIT 100'); $st->execute([$slug]);
  $rv = []; $sum = 0; foreach ($st->fetchAll(PDO::FETCH_ASSOC) as $r) { $sum += (int) $r['stars']; $rv[] = ['name' => $r['name'], 'stars' => (int) $r['stars'], 'title' => $r['title'], 'body' => $r['body'], 'used_for' => $r['used_for'], 'ts' => $r['ts'], 'mine' => $u && hash_equals($u['k'], $r['user_k'])]; }
  $c = count($rv); vs_send_json(200, ['slug' => $slug, 'upvotes' => $n, 'voted' => $voted, 'count' => $c, 'avg' => $c >= 3 ? round($sum / $c, 2) : null, 'reviews' => $rv]);
}
if ($m !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
if (!$u) vs_send_json(401, ['error' => 'Please log in to upvote or review.']);
$b = vs_body(); $slug = strtolower((string) ($b['slug'] ?? '')); if (!cm_valid_slug($slug)) vs_send_json(400, ['error' => 'Unknown tool.']);
if (vs_rate_limited('community', 60, 3600)) vs_send_json(429, ['error' => 'Too many actions. Try again later.']);
$db = cm_db(); $act = (string) ($b['action'] ?? '');
if ($act === 'upvote') { $db->prepare('INSERT OR IGNORE INTO upvotes(slug,user_k,ts) VALUES(?,?,?)')->execute([$slug, $u['k'], time()]); vs_send_json(200, ['ok' => true]); }
if ($act === 'unvote') { $db->prepare('DELETE FROM upvotes WHERE slug=? AND user_k=?')->execute([$slug, $u['k']]); vs_send_json(200, ['ok' => true]); }
if ($act === 'delete_review') { $db->prepare('DELETE FROM reviews WHERE slug=? AND user_k=?')->execute([$slug, $u['k']]); vs_send_json(200, ['ok' => true]); }
if ($act === 'review') {
  if (vs_rate_limited('review', 10, 86400)) vs_send_json(429, ['error' => 'Review limit reached for today.']);
  $stars = (int) ($b['stars'] ?? 0); $title = trim(preg_replace('/\s+/', ' ', (string) ($b['title'] ?? ''))); $body = trim(str_replace("\r", '', (string) ($b['body'] ?? '')));
  $used = (string) ($b['used_for'] ?? 'side'); if (!in_array($used, ['side', 'client', 'learning', 'team'], true)) $used = 'side';
  if ($stars < 1 || $stars > 5) vs_send_json(400, ['error' => 'Choose a rating from 1 to 5.']);
  if ($title === '' || mb_strlen($title) > 80) vs_send_json(400, ['error' => 'Add a title (up to 80 characters).']);
  if (mb_strlen($body) < 40 || mb_strlen($body) > 1500) vs_send_json(400, ['error' => 'Your review should be 40 to 1500 characters.']);
  if (preg_match_all('#https?://#i', $body) > 2) vs_send_json(400, ['error' => 'Please keep links to a minimum.']);
  $db->prepare('INSERT INTO reviews(slug,user_k,name,stars,title,body,used_for,ts) VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(slug,user_k) DO UPDATE SET name=excluded.name,stars=excluded.stars,title=excluded.title,body=excluded.body,used_for=excluded.used_for,ts=excluded.ts')
     ->execute([$slug, $u['k'], cm_display_name((string) $u['name']), $stars, $title, $body, $used, gmdate('Y-m-d\TH:i:s\Z')]);
  vs_send_json(200, ['ok' => true]);
}
vs_send_json(400, ['error' => 'Invalid action.']);
