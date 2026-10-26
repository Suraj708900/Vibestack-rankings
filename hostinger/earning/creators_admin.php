<?php
// Creators MVP admin (CLI only, never uploaded to the web root). Nothing is published until Suraj runs "approve".
// Usage: php creators_admin.php --dir=/path/to/_data [--sponsored]  list|show <id>|approve <id> [--sponsored]|reject <id>|unpublish <id>
// Workflow without SSH: download preview _data/storage/creators/ via FTP to a local folder laid out as <dir>/storage/creators/,
// run this script with --dir=<dir>, then upload the changed listings.json (and moved files) back. No emails are sent.
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
$opt = getopt('', ['dir:', 'sponsored'], $rest); $args = array_slice($argv, $rest);
$base = rtrim($opt['dir'] ?? (getenv('VS_PRIVATE_DIR') ?: ''), '/');
if ($base === '' || !is_dir($base)) { fwrite(STDERR, "Need --dir=<private _data dir>\n"); exit(2); }
$cr = "$base/storage/creators"; foreach (['', '/pending', '/rejected', '/approved'] as $s) @mkdir($cr . $s, 0700, true);
$lf = "$cr/listings.json";
$load = fn() => (json_decode((string) @file_get_contents($lf), true)['items'] ?? []);
$save = function (array $items) use ($lf) { $t = "$lf.tmp"; file_put_contents($t, json_encode(['updated' => gmdate('c'), 'items' => array_values($items)], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)); chmod($t, 0600); rename($t, $lf); };
$id = $args[1] ?? ''; if ($id !== '' && !preg_match('/^L[0-9]{12}[0-9A-F]{6}$/', $id)) { fwrite(STDERR, "bad id\n"); exit(2); }
$pf = "$cr/pending/$id.json";
switch ($args[0] ?? '') {
  case 'list':
    foreach (glob("$cr/pending/*.json") as $p) { $r = json_decode(file_get_contents($p), true); printf("PENDING  %s  %-12s %-40s %s\n", $r['id'], $r['type'], mb_substr($r['title'], 0, 40), $r['link']); }
    foreach ($load() as $r) printf("%-8s %s  %-12s %-40s %s\n", strtoupper($r['status']), $r['id'], $r['type'], mb_substr($r['title'], 0, 40), $r['link']);
    break;
  case 'show': $p = is_file($pf) ? $pf : null; echo $p ? file_get_contents($p) . "\n" : "not pending\n"; break;
  case 'approve':
    if (!is_file($pf)) { fwrite(STDERR, "not pending: $id\n"); exit(1); }
    $r = json_decode(file_get_contents($pf), true);
    $pub = array_intersect_key($r, array_flip(['id', 'name', 'type', 'title', 'description', 'price', 'link', 'category']));
    $pub += ['sponsored' => isset($opt['sponsored']), 'status' => 'approved', 'approved_at' => gmdate('c')]; // no email / IP in public file
    $items = array_filter($load(), fn($x) => $x['id'] !== $id); $items[] = $pub; $save($items);
    rename($pf, "$cr/approved/$id.json"); echo "approved $id\n"; break;
  case 'reject': if (!is_file($pf)) { fwrite(STDERR, "not pending\n"); exit(1); } rename($pf, "$cr/rejected/$id.json"); echo "rejected $id\n"; break;
  case 'unpublish': $items = $load(); foreach ($items as &$x) if ($x['id'] === $id) $x['status'] = 'archived'; unset($x); $save($items); echo "archived $id\n"; break;
  default: fwrite(STDERR, "usage: list | show <id> | approve <id> [--sponsored] | reject <id> | unpublish <id>\n"); exit(2);
}
