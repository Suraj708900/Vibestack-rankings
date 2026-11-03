<?php
// Phase 4 content layer: storage, versions, HTML allow-list sanitizer, staging file writes. STAGING ONLY: writes go under a_site_root().
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
require_once __DIR__ . '/vendor/Parsedown.php';
const A_PIN_CSS = 'e877414890';
const A_PIN_JS = '5ad6315f63';
const A_SITE = 'https://aiuseflow.com';

function a_cdb(): PDO {
  static $ok = false; $db = a_db(); if ($ok) return $db;
  $db->exec(<<<SQL
CREATE TABLE IF NOT EXISTS content (id INTEGER PRIMARY KEY, type TEXT NOT NULL, slug TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'draft', title TEXT NOT NULL DEFAULT '', data TEXT NOT NULL,
  origin TEXT NOT NULL DEFAULT 'new', changed INTEGER NOT NULL DEFAULT 1, created INTEGER NOT NULL, updated INTEGER NOT NULL, updated_by TEXT NOT NULL DEFAULT '', published INTEGER, scheduled_at INTEGER, UNIQUE(type, slug));
CREATE TABLE IF NOT EXISTS versions (id INTEGER PRIMARY KEY, content_id INTEGER NOT NULL, ts INTEGER NOT NULL, email TEXT NOT NULL DEFAULT '', note TEXT NOT NULL DEFAULT '', status TEXT NOT NULL, data TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS versions_c ON versions(content_id, id);
CREATE TABLE IF NOT EXISTS media (id INTEGER PRIMARY KEY, path TEXT NOT NULL UNIQUE, orig TEXT NOT NULL, mime TEXT NOT NULL, w INTEGER, h INTEGER, bytes INTEGER, alt TEXT NOT NULL DEFAULT '',
  created INTEGER NOT NULL, created_by TEXT NOT NULL DEFAULT '', deleted INTEGER NOT NULL DEFAULT 0, trash TEXT);
SQL);
  $ok = true; return $db;
}
function a_slug_ok(string $s): bool { return (bool) preg_match('/^[a-z0-9](?:[a-z0-9-]{1,98}[a-z0-9])$/', $s); }
function a_c_get(string $type, string $slug): ?array { a_cdb(); $r = a_q('SELECT * FROM content WHERE type=? AND slug=?', [$type, $slug])->fetch(); if (!$r) return null; $r['data'] = json_decode($r['data'], true) ?: []; return $r; }
function a_c_by_id(int $id): ?array { a_cdb(); $r = a_q('SELECT * FROM content WHERE id=?', [$id])->fetch(); if (!$r) return null; $r['data'] = json_decode($r['data'], true) ?: []; return $r; }
// Insert or update a record and append a version row. Returns the fresh record.
function a_c_put(string $type, string $slug, array $data, string $status, array $u, string $note, string $origin = 'new', ?int $changed = 1, array $extra = []): array {
  a_cdb(); $now = a_now(); $j = json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE); $title = mb_substr((string) ($data['title'] ?? $data['name'] ?? $slug), 0, 300);
  $cur = a_c_get($type, $slug);
  if ($cur) a_q('UPDATE content SET status=?, title=?, data=?, changed=COALESCE(?, changed), updated=?, updated_by=?, published=COALESCE(?, published), scheduled_at=? WHERE id=?',
    [$status, $title, $j, $changed, $now, $u['email'], $extra['published'] ?? null, $extra['scheduled_at'] ?? null, $cur['id']]);
  else a_q('INSERT INTO content (type,slug,status,title,data,origin,changed,created,updated,updated_by,published,scheduled_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
    [$type, $slug, $status, $title, $j, $origin, $changed ?? 1, $now, $now, $u['email'], $extra['published'] ?? null, $extra['scheduled_at'] ?? null]);
  $r = a_c_get($type, $slug);
  a_q('INSERT INTO versions (content_id,ts,email,note,status,data) VALUES (?,?,?,?,?,?)', [$r['id'], $now, $u['email'], mb_substr($note, 0, 200), $status, $j]);
  return $r;
}
function a_c_versions(int $cid): array { a_cdb(); return a_q('SELECT id,ts,email,note,status,length(data) AS bytes FROM versions WHERE content_id=? ORDER BY id DESC LIMIT 100', [$cid])->fetchAll(); }
function a_c_version(int $cid, int $vid): ?array { a_cdb(); $r = a_q('SELECT * FROM versions WHERE id=? AND content_id=?', [$vid, $cid])->fetch(); if (!$r) return null; $r['data'] = json_decode($r['data'], true) ?: []; return $r; }

// ---------- files (staging only) ----------
function a_site_file(string $rel): string {
  $rel = ltrim($rel, '/'); if ($rel === '' || str_contains($rel, '..') || !preg_match('#^[A-Za-z0-9_./-]+$#', $rel)) throw new RuntimeException('bad path');
  return a_site_root() . '/' . $rel;
}
function a_backup_file(string $rel): ?string {   // copy current staging file to the data dir before overwrite/remove
  $f = a_site_file($rel); if (!is_file($f)) return null;
  $d = a_data_dir() . '/fsbackup/' . date('Ymd'); if (!is_dir($d)) mkdir($d, 0700, true);
  $to = $d . '/' . str_replace('/', '__', ltrim($rel, '/')) . '.' . date('His') . '-' . bin2hex(random_bytes(3));
  if (!copy($f, $to)) throw new RuntimeException('backup failed'); return $to;
}
function a_write_atomic(string $f, string $body): void {
  $d = dirname($f); if (!is_dir($d) && !mkdir($d, 0755, true)) throw new RuntimeException('mkdir failed');
  $tmp = $d . '/.tmp-' . bin2hex(random_bytes(6)); if (file_put_contents($tmp, $body) === false) throw new RuntimeException('write failed');
  @chmod($tmp, 0644); if (!rename($tmp, $f)) { @unlink($tmp); throw new RuntimeException('rename failed'); }
}
function a_publish_file(string $rel, string $html): ?string { $b = a_backup_file($rel); a_write_atomic(a_site_file($rel), $html); return $b; }
function a_unpublish_file(string $rel): ?string { $b = a_backup_file($rel); $f = a_site_file($rel); if (is_file($f)) unlink($f); return $b; }
function a_draft_write(string $type, string $slug, string $html): void { $d = a_data_dir() . '/drafts/' . $type; if (!is_dir($d)) mkdir($d, 0700, true); a_write_atomic($d . '/' . $slug . '.html', $html); }
function a_draft_read(string $type, string $slug): ?string { $f = a_data_dir() . '/drafts/' . $type . '/' . $slug . '.html'; return (a_slug_ok($slug) && is_file($f)) ? (string) file_get_contents($f) : null; }

// ---------- sanitizer: DOM allow-list ----------
const A_DROP = ['script', 'style', 'object', 'embed', 'applet', 'form', 'input', 'textarea', 'select', 'option', 'link', 'meta', 'base', 'svg', 'math', 'template', 'noscript', 'frame', 'frameset', 'title', 'head', 'canvas', 'audio', 'portal'];
const A_TAGS = ['p', 'br', 'hr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'strong', 'b', 'em', 'i', 'u', 's', 'del', 'ins', 'mark', 'small', 'sub', 'sup', 'blockquote', 'q', 'cite', 'pre', 'code', 'kbd',
  'ul', 'ol', 'li', 'dl', 'dt', 'dd', 'a', 'img', 'figure', 'figcaption', 'picture', 'source', 'table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td', 'caption', 'colgroup', 'col',
  'div', 'span', 'details', 'summary', 'nav', 'aside', 'section', 'article', 'header', 'footer', 'time', 'abbr', 'iframe'];
const A_TAGS_PAGE = ['main', 'video', 'button'];
const A_ATTR = ['*' => ['class', 'id', 'title', 'lang', 'dir', 'role', 'aria-label', 'aria-hidden', 'aria-labelledby', 'aria-describedby'],
  'a' => ['href', 'target', 'rel', 'name'], 'img' => ['src', 'srcset', 'sizes', 'alt', 'width', 'height', 'loading', 'decoding'], 'source' => ['srcset', 'type', 'sizes', 'media', 'src'],
  'td' => ['colspan', 'rowspan'], 'th' => ['colspan', 'rowspan', 'scope'], 'ol' => ['start', 'reversed'], 'time' => ['datetime'], 'col' => ['span'], 'details' => ['open'],
  'video' => ['src', 'controls', 'poster', 'width', 'height', 'muted', 'loop', 'playsinline', 'preload'], 'iframe' => ['src', 'width', 'height', 'allow', 'allowfullscreen', 'loading', 'frameborder', 'title', 'referrerpolicy'],
  'button' => ['type']];
function a_url_ok(string $u, bool $img = false): bool {
  $u = trim(preg_replace('/[\x00-\x20]+/', '', $u) ?? '');
  if ($u === '' ) return false;
  if (preg_match('#^(https?:)?//#i', $u)) return (bool) preg_match('#^https?://[^\s"\'<>]+$#i', $u);
  if (preg_match('#^mailto:#i', $u)) return !$img;
  if (preg_match('#^[a-z][a-z0-9+.-]*:#i', $u)) return false;   // javascript:, data:, vbscript:, ...
  return true;   // relative or #anchor
}
function a_style_ok(string $css): string {
  if (preg_match('/expression\s*\(|javascript:|vbscript:|behavior\s*:|-moz-binding|@import|<\/?|\\\\/i', $css)) return '';
  return (string) preg_replace_callback('/url\(\s*([\'"]?)([^\'")]*)\1\s*\)/i', fn($m) => a_url_ok($m[2], true) || preg_match('#^data:image/(png|jpe?g|gif|webp);base64,[A-Za-z0-9+/=]+$#', $m[2]) ? $m[0] : 'none', $css);
}
function a_css_clean(string $css): string {
  $css = str_ireplace(['</style', '<style', '<!--', '-->'], '', $css);
  if (preg_match('/expression\s*\(|javascript:|vbscript:|behavior\s*:|-moz-binding|@import|@charset|@namespace/i', $css)) $css = (string) preg_replace('/expression\s*\(|javascript:|vbscript:|behavior\s*:|-moz-binding|@import[^;]*;?|@charset[^;]*;?|@namespace[^;]*;?/i', '/*x*/', $css);
  return a_style_ok($css) === '' ? (string) preg_replace('/url\([^)]*\)/i', 'none', $css) : a_style_ok($css);
}
function a_html_clean(string $html, bool $page = false): string {
  if (trim($html) === '') return '';
  $d = new DOMDocument('1.0', 'UTF-8'); $prev = libxml_use_internal_errors(true);
  $d->loadHTML('<?xml encoding="utf-8"?><!DOCTYPE html><html><body><div id="__aiuf_root">' . $html . '</div></body></html>', LIBXML_NONET | LIBXML_COMPACT);
  libxml_clear_errors(); libxml_use_internal_errors($prev);
  $root = $d->getElementById('__aiuf_root'); if (!$root) return '';
  $tags = $page ? array_merge(A_TAGS, A_TAGS_PAGE) : A_TAGS;
  $walk = function (DOMNode $n) use (&$walk, $tags, $page, $d) {
    for ($c = $n->firstChild; $c; $c = $next) {
      $next = $c->nextSibling;
      if ($c instanceof DOMComment || $c instanceof DOMProcessingInstruction || $c instanceof DOMCdataSection) { $n->removeChild($c); continue; }
      if (!($c instanceof DOMElement)) continue;
      $t = strtolower($c->nodeName);
      if (in_array($t, A_DROP, true)) { $n->removeChild($c); continue; }
      if (!in_array($t, $tags, true)) { $walk($c); while ($c->firstChild) $n->insertBefore($c->firstChild, $c); $n->removeChild($c); continue; }
      $ok = array_merge(A_ATTR['*'], A_ATTR[$t] ?? [], ['style']);
      foreach (iterator_to_array($c->attributes) as $a) {
        $an = strtolower($a->name); $v = $a->value;
        if (!in_array($an, $ok, true) && !(preg_match('/^data-[a-z0-9-]{1,30}$/', $an) && !str_starts_with($an, 'data-gjs'))) { $c->removeAttribute($a->name); continue; }
        if (in_array($an, ['href', 'src', 'poster'], true) && !a_url_ok($v, $an !== 'href')) { $c->removeAttribute($a->name); continue; }
        if (in_array($an, ['srcset'], true)) { foreach (preg_split('/\s*,\s*/', $v) as $part) if (!a_url_ok(preg_split('/\s+/', trim($part))[0] ?? '', true)) { $c->removeAttribute($a->name); continue 2; } }
        if ($an === 'style') { $s = a_style_ok($v); if ($s === '') $c->removeAttribute($a->name); else $c->setAttribute('style', $s); }
        if ($an === 'id' && !preg_match('/^[A-Za-z0-9][\w:.-]{0,150}$/', $v)) $c->removeAttribute('id');
      }
      if ($t === 'iframe' && !preg_match('#^https://(www\.)?(youtube(-nocookie)?\.com/embed/|player\.vimeo\.com/video/)[\w?=&%./-]*$#', $c->getAttribute('src'))) { $n->removeChild($c); continue; }
      if ($t === 'a' && $c->getAttribute('target') !== '') {
        if ($c->getAttribute('target') !== '_blank') $c->removeAttribute('target');
        else { $rel = array_filter(preg_split('/\s+/', strtolower($c->getAttribute('rel')))); $rel = array_values(array_intersect($rel, ['sponsored', 'nofollow', 'noopener', 'noreferrer', 'ugc'])); if (!in_array('noopener', $rel, true)) $rel[] = 'noopener'; $c->setAttribute('rel', implode(' ', $rel)); }
      } elseif ($t === 'a' && $c->hasAttribute('rel')) { $rel = array_values(array_intersect(array_filter(preg_split('/\s+/', strtolower($c->getAttribute('rel')))), ['sponsored', 'nofollow', 'noopener', 'noreferrer', 'ugc'])); if ($rel) $c->setAttribute('rel', implode(' ', $rel)); else $c->removeAttribute('rel'); }
      if ($t === 'button') $c->setAttribute('type', 'button');
      $walk($c);
    }
  };
  $walk($root);
  $out = ''; foreach ($root->childNodes as $c) $out .= $d->saveHTML($c);
  return $out;
}
function a_md(string $md): string { $p = new Parsedown(); $p->setSafeMode(true); $p->setBreaksEnabled(false); return $p->text($md); }
function a_h(string $s): string { return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE | ENT_HTML5, 'UTF-8'); }
function a_slugify(string $s): string { $s = strtolower(trim((string) preg_replace('/[^A-Za-z0-9]+/', '-', $s), '-')); return substr($s, 0, 90); }
function a_heading_ids(string $html): string {   // add ids to h2/h3 without one (matches site TOC style)
  $seen = [];
  return (string) preg_replace_callback('#<(h[23])>(.*?)</\1>#s', function ($m) use (&$seen) { $id = a_slugify(html_entity_decode(strip_tags($m[2]))) ?: 'section'; $b = $id; $i = 2; while (isset($seen[$id])) $id = $b . '-' . $i++; $seen[$id] = 1; return '<' . $m[1] . ' id="' . $id . '">' . $m[2] . '</' . $m[1] . '>'; }, $html);
}

// ---------- head/meta helpers for template-cloned pages ----------
function a_meta_set(string $h, string $attr, string $key, string $val): string {
  $re = '#<meta\s+' . $attr . '="' . preg_quote($key, '#') . '"\s+content="[^"]*"\s*/?>#';
  $tag = '<meta ' . $attr . '="' . $key . '" content="' . a_h($val) . '">';
  if (preg_match($re, $h)) return (string) preg_replace($re, str_replace(['\\', '$'], ['\\\\', '\\$'], $tag), $h, 1);
  return str_replace('</head>', $tag . '</head>', $h);
}
function a_pin_assets(string $h): string {
  $h = (string) preg_replace('#/style\.min\.css\?v=[A-Za-z0-9]+#', '/style.min.css?v=' . A_PIN_CSS, $h);
  return (string) preg_replace('#/site\.min\.js\?v=[A-Za-z0-9]+#', '/site.min.js?v=' . A_PIN_JS, $h);
}
function a_set_head_common(string $page, array $m): string {   // $m: title, description, canonical, og_title, og_description, og_image, og_image_alt
  $p = strpos($page, '</head>'); if ($p === false) throw new RuntimeException('template has no head');
  $h = substr($page, 0, $p + 7); $rest = substr($page, $p + 7);
  $h = (string) preg_replace('#<title>.*?</title>#s', '<title>' . str_replace('$', '\\$', a_h($m['title'])) . '</title>', $h, 1);
  $h = a_meta_set($h, 'name', 'description', $m['description']);
  $h = (string) preg_replace('#<link rel="canonical" href="[^"]*">#', '<link rel="canonical" href="' . a_h($m['canonical']) . '">', $h, 1);
  foreach (['og:title' => $m['og_title'], 'og:description' => $m['og_description'], 'og:url' => $m['canonical'], 'og:image' => $m['og_image'], 'og:image:alt' => $m['og_image_alt'] ?? $m['og_title']] as $k => $v) $h = a_meta_set($h, 'property', $k, (string) $v);
  foreach (['twitter:title' => $m['og_title'], 'twitter:description' => $m['og_description'], 'twitter:image' => $m['og_image']] as $k => $v) $h = a_meta_set($h, 'name', $k, (string) $v);
  return a_pin_assets($h . $rest);
}
function a_abs(string $u): string { return $u === '' ? '' : (preg_match('#^https?://#', $u) ? $u : A_SITE . '/' . ltrim($u, '/')); }
function a_ld(array $x): string { return '<script type="application/ld+json">' . str_replace('</', '<\/', json_encode($x, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)) . '</script>'; }
function a_preview_banner(string $page): string {   // drafts viewed inside the admin get a visible banner
  return (string) preg_replace('#<body([^>]*)>#', '<body$1><div style="position:sticky;top:0;z-index:99999;padding:6px 10px;background:#7c3aed;color:#fff;font:600 13px/1.4 system-ui;text-align:center">DRAFT PREVIEW (admin only, not published)</div>', $page, 1);
}
// Page shells: the original generated page is cached in the data dir the first time we touch it, so archive -> re-publish keeps the generator layout.
function a_shell_get(string $rel): ?string {
  $c = a_data_dir() . '/shells/' . str_replace('/', '__', $rel); $f = a_site_file($rel);
  if (is_file($f)) { $h = (string) file_get_contents($f); if (!is_file($c)) { if (!is_dir(dirname($c))) mkdir(dirname($c), 0700, true); file_put_contents($c, $h); } return $h; }
  return is_file($c) ? (string) file_get_contents($c) : null;
}
function a_shell(string $rel, string $fallback): array { $h = a_shell_get($rel); if ($h !== null) return [true, $h]; $t = a_shell_get($fallback); if ($t === null) throw new RuntimeException('template missing'); return [false, $t]; }
