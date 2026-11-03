<?php
// Real dashboard numbers. Every figure carries its source; missing data returns null (UI shows "No data").
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
function a_read_json(string $f) { if (!is_file($f) || filesize($f) > 50_000_000) return null; return json_decode((string) file_get_contents($f), true); }
function a_snapshot_dir(): string { return a_data_dir() . '/snapshot'; }
function a_blog_files(): array { $r = glob(a_site_root() . '/blog/*.html') ?: []; return array_values(array_filter($r, fn($f) => basename($f) !== 'index.html')); }
function a_stats(): array {
  $site = a_site_root(); $out = [];
  $blogs = a_blog_files(); $latest = 0; foreach ($blogs as $f) $latest = max($latest, (int) filemtime($f));
  $week = count(array_filter($blogs, fn($f) => filemtime($f) > time() - 7 * 86400));
  $out['blogs'] = ['value' => count($blogs), 'sub' => "$week updated in the last 7 days", 'source' => 'Staging files: preview /blog/*.html (excluding index)', 'updated' => $latest ?: null];
  $dir = a_read_json($site . '/data/directory.json'); $tools = is_array($dir) ? (isset($dir['tools']) && is_array($dir['tools']) ? $dir['tools'] : $dir) : null;
  $out['tools'] = ['value' => is_array($tools) ? count($tools) : null, 'sub' => 'Listed in the tool directory', 'source' => 'Staging data/directory.json', 'updated' => is_file($site . '/data/directory.json') ? filemtime($site . '/data/directory.json') : null];
  $pc = a_read_json($site . '/data/products-config.json'); $prods = is_array($pc) ? ($pc['products'] ?? $pc) : null;
  $out['products'] = ['value' => is_array($prods) ? count($prods) : null, 'sub' => 'Digital products configured', 'source' => 'Staging data/products-config.json', 'updated' => is_file($site . '/data/products-config.json') ? filemtime($site . '/data/products-config.json') : null];
  // Orders: read-only snapshot of live order claims (manual UPI / PayPal). Nothing here is verified payment unless status says so.
  $snap = a_snapshot_dir(); $meta = a_read_json($snap . '/meta.json');
  $orders = []; foreach (glob($snap . '/orders/*.json') ?: [] as $f) { $o = a_read_json($f); if (is_array($o) && isset($o['id'])) $orders[] = $o; }
  $by = []; $status = []; $sum = [];
  foreach ($orders as $o) { $st = (string) ($o['status'] ?? 'unknown'); $status[$st] = ($status[$st] ?? 0) + 1; $m = strtolower((string) ($o['method'] ?? '?')); $by[$m] = ($by[$m] ?? 0) + 1;
    if (in_array($st, ['verified', 'paid', 'approved', 'fulfilled', 'delivered'], true)) { $cur = strtoupper((string) ($o['currency'] ?? '')); $sum[$cur] = ($sum[$cur] ?? 0) + (float) ($o['amount'] ?? 0); } }
  $claimed = []; foreach ($orders as $o) { $cur = strtoupper((string) ($o['currency'] ?? '')); $claimed[$cur] = ($claimed[$cur] ?? 0) + (float) ($o['amount'] ?? 0); }
  $out['orders'] = ['value' => $meta ? count($orders) : null, 'status' => $status, 'methods' => $by, 'verified_revenue' => $sum, 'claimed' => $claimed,
    'source' => 'Read-only snapshot of live order claims (manual UPI/PayPal, customer-submitted, not auto-verified)', 'updated' => $meta['ts'] ?? null,
    'recent' => array_map(fn($o) => ['id' => (string) $o['id'], 'product' => (string) ($o['product_name'] ?? $o['product'] ?? ''), 'method' => (string) ($o['method'] ?? ''), 'amount' => (float) ($o['amount'] ?? 0), 'currency' => (string) ($o['currency'] ?? ''), 'status' => (string) ($o['status'] ?? ''), 'created' => $o['created'] ?? null], array_slice(array_reverse($orders), 0, 5))];
  // Visitors: only first-party pageview data counts. The live store has none, so we say so and show event counts separately.
  $vis = ['value' => null, 'label' => 'First-party visits (7 days)', 'source' => 'No first-party pageview data recorded yet', 'events' => null, 'updated' => $meta['ts'] ?? null];
  $vf = $snap . '/vs.sqlite';
  if (is_file($vf)) { try { $v = new PDO('sqlite:' . $vf, null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]); $since = gmdate('Y-m-d', time() - 6 * 86400);
      $rows = $v->query("SELECT kind, type, COUNT(*) n FROM ev WHERE day >= " . $v->quote($since) . " GROUP BY kind, type")->fetchAll(PDO::FETCH_ASSOC); $ev = []; $pv = 0;
      foreach ($rows as $r) { $k = $r['kind'] . ' ' . $r['type']; $ev[$k] = (int) $r['n']; if (in_array($r['type'], ['pageview', 'view', 'visit'], true) && $r['kind'] !== 'promo') $pv += (int) $r['n']; }
      $vis['events'] = $ev; if ($pv > 0) { $vis['value'] = $pv; $vis['source'] = 'Live first-party event store (snapshot), pageview events since ' . $since; } else $vis['source'] = 'Live first-party event store has click/impression events but no pageview events'; }
    catch (Throwable $e) { $vis['source'] = 'Event snapshot unreadable'; } }
  $out['visitors'] = $vis;
  $h = a_q('SELECT ts, passed, total, ms FROM health_runs ORDER BY id DESC LIMIT 1')->fetch();
  $out['health'] = $h ? ['ts' => (int) $h['ts'], 'passed' => (int) $h['passed'], 'total' => (int) $h['total'], 'ms' => (int) $h['ms']] : null;
  $out['tasks'] = ['queued' => (int) a_q("SELECT COUNT(*) FROM tasks WHERE status='queued'")->fetchColumn(), 'total' => (int) a_q('SELECT COUNT(*) FROM tasks')->fetchColumn()];
  $out['snapshot'] = $meta ? ['ts' => $meta['ts'] ?? null] : null;
  return $out;
}
function a_search(string $q): array {
  $q = mb_strtolower(trim($q)); if (mb_strlen($q) < 2) return [];
  $res = []; $site = a_site_root();
  $idx = a_read_json($site . '/search-index.json');
  if (is_array($idx)) foreach ($idx as $e) { if (!is_array($e)) continue; $hay = mb_strtolower(($e['t'] ?? '') . ' ' . ($e['d'] ?? '') . ' ' . ($e['k'] ?? ''));
    if (str_contains($hay, $q)) { $res[] = ['type' => (string) ($e['y'] ?? 'page'), 'title' => (string) ($e['t'] ?? ''), 'url' => (string) ($e['u'] ?? ''), 'score' => str_contains(mb_strtolower((string) ($e['t'] ?? '')), $q) ? 2 : 1]; } }
  $dir = a_read_json($site . '/data/directory.json'); $tools = is_array($dir) ? ($dir['tools'] ?? $dir) : [];
  foreach ($tools as $t) { if (!is_array($t)) continue; $n = (string) ($t['name'] ?? ''); if ($n !== '' && str_contains(mb_strtolower($n), $q)) $res[] = ['type' => 'tool', 'title' => $n, 'url' => '/tools/' . rawurlencode((string) ($t['slug'] ?? '')) . '.html', 'score' => 3]; }
  foreach (a_blog_files() as $f) { $b = basename($f, '.html'); if (str_contains(str_replace('-', ' ', $b), $q)) $res[] = ['type' => 'blog', 'title' => ucfirst(str_replace('-', ' ', $b)), 'url' => '/blog/' . $b . '.html', 'score' => 2]; }
  usort($res, fn($a, $b) => $b['score'] <=> $a['score']); $seen = []; $out = [];
  foreach ($res as $r) { if (isset($seen[$r['url']])) continue; $seen[$r['url']] = 1; unset($r['score']); $out[] = $r; if (count($out) >= 20) break; }
  return $out;
}
