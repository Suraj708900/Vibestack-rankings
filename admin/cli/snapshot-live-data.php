<?php
// CLI only. Read-only copy of live order claims + first-party event DB into the private admin data dir. Never writes to the live docroot.
declare(strict_types=1);
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require __DIR__ . '/../lib/bootstrap.php';
$src = $argv[1] ?? ''; $src = realpath($src); if (!$src || !is_dir("$src/orders")) { fwrite(STDERR, "usage: snapshot-live-data.php /path/to/live/_data/storage\n"); exit(2); }
$dst = a_snapshot_dir(); $tmp = "$dst.tmp"; if (is_dir($tmp)) array_map('unlink', glob("$tmp/*/*") ?: []) && null; @mkdir("$tmp/orders", 0700, true);
$n = 0; foreach (glob("$src/orders/*.json") ?: [] as $f) { $j = json_decode((string) file_get_contents($f), true); if (!is_array($j)) continue; copy($f, "$tmp/orders/" . basename($f)); chmod("$tmp/orders/" . basename($f), 0600); $n++; }
$ev = 0; if (is_file("$src/vs.sqlite")) { @unlink("$tmp/vs.sqlite"); $db = new PDO('sqlite:file:' . "$src/vs.sqlite" . '?mode=ro', null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
  $db->exec('VACUUM INTO ' . $db->quote("$tmp/vs.sqlite")); chmod("$tmp/vs.sqlite", 0600); $ev = (int) (new PDO('sqlite:' . "$tmp/vs.sqlite"))->query('SELECT COUNT(*) FROM ev')->fetchColumn(); }
file_put_contents("$tmp/meta.json", json_encode(['ts' => time(), 'orders' => $n, 'events' => $ev, 'source' => 'live _data/storage (read-only copy)'])); chmod("$tmp/meta.json", 0600);
if (is_dir($dst)) { foreach (glob("$dst/orders/*") ?: [] as $f) unlink($f); @rmdir("$dst/orders"); foreach (glob("$dst/*") ?: [] as $f) unlink($f); rmdir($dst); }
rename($tmp, $dst); echo "snapshot ok: $n orders, $ev events\n";
