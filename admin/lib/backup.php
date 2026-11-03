<?php
// Backup & Restore: read-only list of existing server backups + staging-only snapshot creation. No restore action in this phase.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
function a_domain_dir(): string { return (string) a_cfg('DOMAIN_DIR', dirname(a_site_root(), 2)); } // ~/domains/aiuseflow.com
function a_dir_size(string $d, int &$files, int $limit = 200000): int { $b = 0; $files = 0; try { $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($d, FilesystemIterator::SKIP_DOTS));
  foreach ($it as $f) { if ($f->isFile()) { $b += $f->getSize(); if (++$files > $limit) break; } } } catch (Throwable $e) {} return $b; }
function a_backup_list(): array {
  $dd = a_domain_dir(); $out = [];
  foreach (array_merge(glob($dd . '/*.zip') ?: [], glob($dd . '/*.tar.gz') ?: []) as $f) $out[] = ['name' => basename($f), 'kind' => 'archive', 'bytes' => filesize($f), 'mtime' => filemtime($f), 'location' => 'server: domain folder'];
  foreach (['v4-backups-*', 'v4-release-backups', 'backups'] as $pat) foreach (glob($dd . '/' . $pat, GLOB_ONLYDIR) ?: [] as $d) {
    $n = 0; $b = a_dir_size($d, $n); $out[] = ['name' => basename($d) . '/', 'kind' => 'folder', 'bytes' => $b, 'files' => $n, 'mtime' => filemtime($d), 'location' => 'server: domain folder'];
    foreach (glob($d . '/*.{zip,tar.gz,tgz,sql}', GLOB_BRACE) ?: [] as $f) $out[] = ['name' => basename($d) . '/' . basename($f), 'kind' => 'archive', 'bytes' => filesize($f), 'mtime' => filemtime($f), 'location' => 'server: domain folder'];
  }
  foreach (a_q('SELECT * FROM snapshots ORDER BY id DESC')->fetchAll() as $s) if (is_file($s['path'])) $out[] = ['name' => basename($s['path']), 'kind' => 'staging snapshot', 'bytes' => (int) $s['bytes'], 'files' => (int) $s['files'], 'mtime' => (int) $s['ts'], 'sha256' => $s['sha256'], 'verified' => (bool) $s['verified'], 'location' => 'server: admin data folder (outside web root)'];
  usort($out, fn($a, $b) => $b['mtime'] <=> $a['mtime']); return $out;
}
// Zips the staging docroot (preview/) only. Live is never touched. Keeps the newest 3 snapshots.
function a_snapshot_create(?array $u): array {
  @set_time_limit(600); @ignore_user_abort(true);
  $src = realpath(a_site_root()); if (!$src || !str_ends_with($src, '/preview')) throw new RuntimeException('Snapshot source is not the staging docroot.');
  $dir = a_data_dir() . '/snapshots'; if (!is_dir($dir)) mkdir($dir, 0700, true);
  if (glob($dir . '/*.lock')) { foreach (glob($dir . '/*.lock') as $l) if (filemtime($l) < time() - 900) @unlink($l); if (glob($dir . '/*.lock')) throw new RuntimeException('Another snapshot is running.'); }
  $name = 'preview-' . gmdate('Ymd-His') . '.zip'; $path = "$dir/$name"; $lock = "$path.lock"; touch($lock);
  try { $z = new ZipArchive(); if ($z->open($path, ZipArchive::CREATE | ZipArchive::EXCL) !== true) throw new RuntimeException('Cannot create archive.');
    $n = 0; $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($src, FilesystemIterator::SKIP_DOTS));
    foreach ($it as $f) { if (!$f->isFile()) continue; $rel = substr($f->getPathname(), strlen($src) + 1); $z->addFile($f->getPathname(), $rel); $z->setCompressionName($rel, ZipArchive::CM_STORE); $n++; }
    if (!$z->close()) throw new RuntimeException('Archive write failed.');
    $chk = new ZipArchive(); $verified = $chk->open($path, ZipArchive::CHECKCONS) === true && $chk->numFiles === $n; if ($verified) $chk->close();
    @chmod($path, 0600); $bytes = filesize($path); $sha = hash_file('sha256', $path);
    a_q('INSERT INTO snapshots(ts,user_id,path,bytes,sha256,files,verified) VALUES(?,?,?,?,?,?,?)', [a_now(), $u['id'] ?? null, $path, $bytes, $sha, $n, $verified ? 1 : 0]);
    $old = a_q('SELECT id, path FROM snapshots ORDER BY id DESC LIMIT -1 OFFSET 3')->fetchAll();
    foreach ($old as $o) { if (str_starts_with($o['path'], $dir . '/')) @unlink($o['path']); a_q('DELETE FROM snapshots WHERE id=?', [$o['id']]); }
    return ['name' => $name, 'bytes' => $bytes, 'files' => $n, 'sha256' => $sha, 'verified' => $verified];
  } catch (Throwable $e) { @unlink($path); throw $e; } finally { @unlink($lock); }
}
