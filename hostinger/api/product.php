<?php
// /api/product: per-product engagement for /product/<slug>.html (preview build). Real visitors only; counts start at 0, nothing is seeded.
// GET ?slug=x -> {views, likes, liked, comments[], rating:{count,avg}|null}; GET ?all=1 -> {counts:{slug:{views,likes,comments}}}
// POST {action, slug, ...}: 'view' (1 per IP-hash per product per UTC day, bots skipped) | 'like' / 'unlike' (1 per browser, cookie pf_bid)
//   | 'comment' {name, body, website (honeypot), t (ms on page), stars?, order_id?, email?} | 'delete_comment' {id} (own browser only)
//   | 'forget' (removes this browser's views, like and comments for the product).
// Stars (1-5) are accepted only from verified buyers: order_id + checkout email of an order in storage/orders with status 'paid' for this product; one rated review per order.
// Comments are shown immediately (same as /api/community reviews); the owner removes any comment via /api/moderate {action:'remove_pcomment', id}.
require __DIR__ . '/_boot.php';
function pe_db(): PDO { $db = vs_db(); $db->exec('CREATE TABLE IF NOT EXISTS pviews (slug TEXT NOT NULL, day TEXT NOT NULL, ip_hash TEXT NOT NULL, bid TEXT NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY(slug, day, ip_hash));
  CREATE TABLE IF NOT EXISTS plikes (slug TEXT NOT NULL, bid TEXT NOT NULL, ip_hash TEXT NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY(slug, bid));
  CREATE TABLE IF NOT EXISTS pcomments (id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT NOT NULL, name TEXT NOT NULL, body TEXT NOT NULL, stars INTEGER, order_id TEXT, verified INTEGER NOT NULL DEFAULT 0,
    av TEXT NOT NULL, bid TEXT NOT NULL, ip_hash TEXT NOT NULL, status TEXT NOT NULL DEFAULT \'visible\', ts TEXT NOT NULL);
  CREATE INDEX IF NOT EXISTS pcomments_slug ON pcomments(slug, status);
  CREATE UNIQUE INDEX IF NOT EXISTS pcomments_order ON pcomments(order_id) WHERE order_id IS NOT NULL;'); return $db; }
function pe_valid_slug(string $s): bool { return (bool) preg_match('/^[a-z0-9-]{1,80}$/', $s) && isset(vs_products_cfg()['products'][$s]); }
function pe_ip_hash(): string { return substr(vs_hmac('pip:' . vs_ip()), 0, 22); }
function pe_bid(bool $create): string {
  $b = (string) ($_COOKIE['pf_bid'] ?? '');
  if (preg_match('/^[a-f0-9]{32}$/', $b)) return $b;
  if (!$create) return '';
  $b = bin2hex(random_bytes(16));
  header('Set-Cookie: pf_bid=' . $b . '; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=31536000', false); $_COOKIE['pf_bid'] = $b; return $b;
}
// Avatar seed: short one-way hash, distinct per customer (buyer email for verified reviews, else browser id + name). Raw email/ids never leave the server.
function pe_av(string $who, string $name): string { return substr(hash('sha256', 'av:' . $who . ':' . mb_strtolower($name)), 0, 10); }
function pe_clean(string $s, bool $multiline): string {
  $s = str_replace("\r", '', $s); $s = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $s) ?? '';
  $s = $multiline ? preg_replace("/\n{3,}/", "\n\n", $s) : preg_replace('/\s+/u', ' ', $s);
  return trim((string) $s);
}
function pe_counts(PDO $db, string $slug): array {
  $q = fn($sql) => (function () use ($db, $sql, $slug) { $st = $db->prepare($sql); $st->execute([$slug]); return (int) $st->fetchColumn(); })();
  return ['views' => $q('SELECT COUNT(*) FROM pviews WHERE slug=?'), 'likes' => $q('SELECT COUNT(*) FROM plikes WHERE slug=?'),
    'comments' => $q("SELECT COUNT(*) FROM pcomments WHERE slug=? AND status='visible'")];
}
function pe_reviews(PDO $db, string $slug, string $bid = ''): array { // public shape, used by GET and by product_page.php (schema)
  $st = $db->prepare("SELECT id,name,body,stars,verified,av,bid,ts FROM pcomments WHERE slug=? AND status='visible' ORDER BY id DESC LIMIT 200"); $st->execute([$slug]);
  $out = []; foreach ($st->fetchAll(PDO::FETCH_ASSOC) as $r) $out[] = ['id' => (int) $r['id'], 'name' => $r['name'], 'body' => $r['body'], 'stars' => $r['stars'] === null ? null : (int) $r['stars'],
    'verified' => (bool) $r['verified'], 'av' => $r['av'], 'ts' => $r['ts'], 'mine' => $bid !== '' && hash_equals($r['bid'], $bid)];
  return $out;
}
function pe_rating(array $rv): ?array { $s = 0; $n = 0; foreach ($rv as $r) if ($r['verified'] && $r['stars']) { $s += $r['stars']; $n++; } return $n ? ['count' => $n, 'avg' => round($s / $n, 1)] : null; }
if (defined('PE_LIB_ONLY')) return;

$m = vs_method();
if ($m === 'GET') {
  $db = pe_db();
  if (!empty($_GET['all'])) { $c = []; foreach (array_keys(vs_products_cfg()['products']) as $s) $c[$s] = pe_counts($db, $s); vs_send_json(200, ['counts' => $c]); }
  $slug = strtolower((string) ($_GET['slug'] ?? '')); if (!pe_valid_slug($slug)) vs_send_json(404, ['error' => 'Unknown product.']);
  $bid = pe_bid(false); $c = pe_counts($db, $slug); $liked = false;
  if ($bid !== '') { $st = $db->prepare('SELECT 1 FROM plikes WHERE slug=? AND bid=?'); $st->execute([$slug, $bid]); $liked = (bool) $st->fetchColumn(); }
  $rv = pe_reviews($db, $slug, $bid);
  vs_send_json(200, ['slug' => $slug, 'views' => $c['views'], 'likes' => $c['likes'], 'liked' => $liked, 'count' => $c['comments'], 'comments' => $rv, 'rating' => pe_rating($rv)]);
}
if ($m !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
$b = vs_body(); $slug = strtolower((string) ($b['slug'] ?? '')); if (!pe_valid_slug($slug)) vs_send_json(400, ['error' => 'Unknown product.']);
$act = (string) ($b['action'] ?? ''); $db = pe_db(); $ip = pe_ip_hash();
if ($act === 'view') {
  if (vs_is_bot() || vs_rate_limited('pview', 120, 3600)) vs_send_json(200, ['ok' => true, 'counted' => false]);
  $st = $db->prepare('INSERT OR IGNORE INTO pviews(slug,day,ip_hash,bid,ts) VALUES(?,?,?,?,?)'); $st->execute([$slug, gmdate('Y-m-d'), $ip, pe_bid(true), time()]);
  vs_send_json(200, ['ok' => true, 'counted' => $st->rowCount() > 0, 'views' => pe_counts($db, $slug)['views']]);
}
if (vs_rate_limited('pengage', 60, 3600)) vs_send_json(429, ['error' => 'Too many actions. Try again later.']);
if ($act === 'like' || $act === 'unlike') {
  $bid = pe_bid(true);
  if ($act === 'like') $db->prepare('INSERT OR IGNORE INTO plikes(slug,bid,ip_hash,ts) VALUES(?,?,?,?)')->execute([$slug, $bid, $ip, time()]);
  else $db->prepare('DELETE FROM plikes WHERE slug=? AND bid=?')->execute([$slug, $bid]);
  vs_send_json(200, ['ok' => true, 'liked' => $act === 'like', 'likes' => pe_counts($db, $slug)['likes']]);
}
if ($act === 'delete_comment') {
  $bid = pe_bid(false); $id = (int) ($b['id'] ?? 0); if ($bid === '' || $id < 1) vs_send_json(403, ['error' => 'Not your comment.']);
  $st = $db->prepare('DELETE FROM pcomments WHERE id=? AND slug=? AND bid=?'); $st->execute([$id, $slug, $bid]);
  vs_send_json($st->rowCount() ? 200 : 403, $st->rowCount() ? ['ok' => true] : ['error' => 'Not your comment.']);
}
if ($act === 'forget') {
  $bid = pe_bid(false); if ($bid === '') vs_send_json(200, ['ok' => true, 'removed' => 0]); $n = 0;
  foreach (['pviews', 'plikes', 'pcomments'] as $t) { $st = $db->prepare("DELETE FROM $t WHERE slug=? AND bid=?"); $st->execute([$slug, $bid]); $n += $st->rowCount(); }
  vs_send_json(200, ['ok' => true, 'removed' => $n]);
}
if ($act === 'comment') {
  if (trim((string) ($b['website'] ?? '')) !== '') vs_send_json(200, ['ok' => true]); // honeypot: pretend success, store nothing
  if ((int) ($b['t'] ?? 0) < 3000) vs_send_json(400, ['error' => 'Please take a moment before posting.']);
  if (vs_rate_limited('pcomment', 6, 3600) || vs_rate_limited('pcomment_d', 20, 86400)) vs_send_json(429, ['error' => 'Comment limit reached. Please try again later.']);
  $name = pe_clean((string) ($b['name'] ?? ''), false); $body = pe_clean((string) ($b['body'] ?? ''), true);
  if (mb_strlen($name) < 2 || mb_strlen($name) > 40) vs_send_json(400, ['error' => 'Please enter your name (2 to 40 characters).']);
  if (mb_strlen($body) < 3 || mb_strlen($body) > 1000) vs_send_json(400, ['error' => 'Your comment should be 3 to 1000 characters.']);
  if (preg_match_all('#https?://|www\.#i', $body) > 1) vs_send_json(400, ['error' => 'Please keep links to a minimum.']);
  $stars = (int) ($b['stars'] ?? 0); $order = null; $verified = 0; $bid = pe_bid(true); $who = $bid;
  if ($stars !== 0) {
    if ($stars < 1 || $stars > 5) vs_send_json(400, ['error' => 'Choose a rating from 1 to 5.']);
    $oid = strtoupper(trim((string) ($b['order_id'] ?? ''))); $em = vs_norm_email($b['email'] ?? '');
    if (vs_rate_limited('pverify', 10, 3600)) vs_send_json(429, ['error' => 'Too many attempts. Please try again later.']);
    $o = vs_load_order($oid);
    if (!$o || ($o['status'] ?? '') !== 'paid' || ($o['product'] ?? '') !== $slug || !hash_equals(vs_norm_email($o['email'] ?? ''), $em))
      vs_send_json(400, ['error' => 'Star ratings are for verified buyers: enter the order ID and email of a paid order for this product, or post without a rating.']);
    $st = $db->prepare('SELECT 1 FROM pcomments WHERE order_id=?'); $st->execute([$oid]); if ($st->fetchColumn()) vs_send_json(409, ['error' => 'A review was already posted for this order.']);
    $order = $oid; $verified = 1; $who = 'buyer:' . $em;
  }
  $db->prepare('INSERT INTO pcomments(slug,name,body,stars,order_id,verified,av,bid,ip_hash,status,ts) VALUES(?,?,?,?,?,?,?,?,?,?,?)')
     ->execute([$slug, $name, $body, $stars ?: null, $order, $verified, pe_av($who, $name), $bid, $ip, 'visible', gmdate('Y-m-d\TH:i:s\Z')]);
  vs_send_json(200, ['ok' => true, 'id' => (int) $db->lastInsertId(), 'verified' => (bool) $verified]);
}
vs_send_json(400, ['error' => 'Invalid action.']);
