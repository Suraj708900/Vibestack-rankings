<?php
// Phase 4 Media library: validated image uploads into staging /img/uploads/, re-encoded with GD (strips metadata and polyglot payloads).
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
const A_MEDIA_MAX = 8 * 1024 * 1024;
const A_MEDIA_TYPES = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp', 'image/gif' => 'gif'];

function a_media_dir(): string { $d = a_site_root() . '/img/uploads'; if (!is_dir($d)) mkdir($d, 0755, true);
  $h = $d . '/.htaccess'; if (!is_file($h)) file_put_contents($h, "# uploads: never execute anything here\nOptions -Indexes -ExecCGI\n<FilesMatch \"(?i)\\.(php\\d?|phtml|phar|pl|py|cgi|sh|html?|svg|js)$\">\n  Require all denied\n</FilesMatch>\n<IfModule mod_php.c>\n  php_flag engine off\n</IfModule>\nRemoveHandler .php .phtml .php5 .php7 .php8\nRemoveType .php .phtml\n");
  return $d; }
function a_media_upload(array $f, bool $webp, array $u): array {
  if (($f['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_OK) throw new InvalidArgumentException('Upload failed (error ' . (int) ($f['error'] ?? -1) . ').');
  $tmp = (string) $f['tmp_name']; if (!is_uploaded_file($tmp) && getenv('AIUF_TEST') !== '1') throw new InvalidArgumentException('Not an uploaded file.');
  $size = filesize($tmp); if ($size === false || $size < 1) throw new InvalidArgumentException('Empty file.'); if ($size > A_MEDIA_MAX) throw new InvalidArgumentException('File is larger than 8 MB.');
  $mime = (string) (new finfo(FILEINFO_MIME_TYPE))->file($tmp); if (!isset(A_MEDIA_TYPES[$mime])) throw new InvalidArgumentException('Only JPEG, PNG, WebP and GIF images are allowed (got ' . $mime . ').');
  $info = @getimagesize($tmp); if (!$info || $info[0] < 1 || $info[1] < 1) throw new InvalidArgumentException('Not a valid image.');
  if ($info[0] > 8000 || $info[1] > 8000 || $info[0] * $info[1] > 40000000) throw new InvalidArgumentException('Image dimensions are too large (max 8000 px, 40 MP).');
  if (($info['mime'] ?? '') !== $mime) throw new InvalidArgumentException('File type does not match its content.');
  $img = match ($mime) { 'image/jpeg' => @imagecreatefromjpeg($tmp), 'image/png' => @imagecreatefrompng($tmp), 'image/webp' => @imagecreatefromwebp($tmp), 'image/gif' => @imagecreatefromgif($tmp) };
  if (!$img) throw new InvalidArgumentException('Image could not be decoded.');
  $base = a_slugify(pathinfo((string) ($f['name'] ?? 'image'), PATHINFO_FILENAME)) ?: 'image'; $base = substr($base, 0, 60);
  $canWebp = function_exists('imagewebp'); $toWebp = $webp && $canWebp; $ext = $toWebp ? 'webp' : A_MEDIA_TYPES[$mime];
  $sub = date('Y/m'); $dir = a_media_dir() . '/' . $sub; if (!is_dir($dir)) mkdir($dir, 0755, true);
  $name = $base . '-' . bin2hex(random_bytes(4)) . '.' . $ext; $out = $dir . '/' . $name;
  if (in_array($ext, ['png', 'webp'], true)) { imagealphablending($img, false); imagesavealpha($img, true); }
  $ok = match ($ext) { 'webp' => imagewebp($img, $out, 82), 'jpg' => imagejpeg($img, $out, 85), 'png' => imagepng($img, $out, 8), 'gif' => imagegif($img, $out) };
  imagedestroy($img); if (!$ok) throw new RuntimeException('encode failed'); @chmod($out, 0644);
  $rel = '/img/uploads/' . $sub . '/' . $name; a_cdb();
  a_q('INSERT INTO media (path,orig,mime,w,h,bytes,alt,created,created_by) VALUES (?,?,?,?,?,?,?,?,?)', [$rel, mb_substr((string) ($f['name'] ?? ''), 0, 200), $toWebp ? 'image/webp' : $mime, $info[0], $info[1], filesize($out), '', a_now(), $u['email']]);
  return ['id' => (int) a_db()->lastInsertId(), 'path' => $rel, 'webp' => $toWebp, 'webp_available' => $canWebp];
}
function a_media_list(bool $trash = false): array { a_cdb(); return a_q('SELECT id,path,orig,mime,w,h,bytes,alt,created,created_by,deleted FROM media WHERE deleted=? ORDER BY id DESC LIMIT 500', [$trash ? 1 : 0])->fetchAll(); }
function a_media_delete(int $id): array {   // soft delete: move the file to the data dir trash so pages stop serving it; restorable
  a_cdb(); $m = a_q('SELECT * FROM media WHERE id=? AND deleted=0', [$id])->fetch(); if (!$m) throw new InvalidArgumentException('Media not found.');
  $src = a_site_file($m['path']); $td = a_data_dir() . '/media-trash'; if (!is_dir($td)) mkdir($td, 0700, true); $to = $td . '/' . $m['id'] . '-' . basename($m['path']);
  if (is_file($src) && !rename($src, $to)) throw new RuntimeException('move failed');
  a_q('UPDATE media SET deleted=1, trash=? WHERE id=?', [$to, $id]); return $m;
}
function a_media_restore(int $id): array {
  a_cdb(); $m = a_q('SELECT * FROM media WHERE id=? AND deleted=1', [$id])->fetch(); if (!$m) throw new InvalidArgumentException('Media not found in trash.');
  $dst = a_site_file($m['path']); if (!is_dir(dirname($dst))) mkdir(dirname($dst), 0755, true); if ($m['trash'] && is_file($m['trash']) && !rename($m['trash'], $dst)) throw new RuntimeException('restore failed');
  a_q('UPDATE media SET deleted=0, trash=NULL WHERE id=?', [$id]); return $m;
}
