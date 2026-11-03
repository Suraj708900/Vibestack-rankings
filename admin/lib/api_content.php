<?php
// Phase 4 content endpoints (blogs, tools, media, builder pages). Called from api.php after a full (2FA) session is established.
// Every action checks a server-side permission, every write is audited; POSTs already passed Origin + CSRF checks in api.php.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
const A_CONTENT_GET = ['blog-list', 'blog-get', 'tool-list', 'tool-get', 'media-list', 'page-list', 'page-get', 'versions', 'version-get', 'draft-view'];
const A_TYPES = ['blog', 'tool', 'page'];

function a_draft_headers(): void {   // draft preview is rendered inside an admin iframe; no scripts at all
  header('Content-Type: text/html; charset=utf-8'); header('X-Frame-Options: SAMEORIGIN');
  header("Content-Security-Policy: default-src 'self'; script-src 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:; media-src 'self' https:; frame-src https://www.youtube-nocookie.com https://www.youtube.com https://player.vimeo.com; frame-ancestors 'self'; base-uri 'none'; form-action 'none'");
}
function a_row_out(?array $r): ?array { if (!$r) return null; return ['id' => (int) $r['id'], 'type' => $r['type'], 'slug' => $r['slug'], 'status' => $r['status'], 'title' => $r['title'], 'origin' => $r['origin'], 'changed' => (bool) $r['changed'],
  'updated' => (int) $r['updated'], 'updated_by' => $r['updated_by'], 'published' => $r['published'] ? (int) $r['published'] : null, 'scheduled_at' => $r['scheduled_at'] ? (int) $r['scheduled_at'] : null, 'data' => $r['data']]; }
function a_slug_req(array $in): string { $s = (string) ($in['slug'] ?? ''); if (!a_slug_ok($s)) throw new InvalidArgumentException('Slug must be 3-100 characters: lowercase letters, numbers and dashes.'); return $s; }
function a_save_status(?array $cur): string { if (!$cur) return 'draft'; return in_array($cur['status'], ['published', 'scheduled'], true) ? $cur['status'] : 'draft'; }

function a_content_api(string $act, string $m, array $in, array $u, callable $need): void {
  $q = $_GET;
  switch ($act) {
  // ---------------- versions + draft preview (shared) ----------------
  case 'versions': $need('content.view'); $r = a_c_by_id((int) ($q['id'] ?? 0)); if (!$r) a_json(404, ['error' => 'Not found.']); a_json(200, ['items' => a_c_versions((int) $r['id'])]);
  case 'version-get': $need('content.view'); $v = a_c_version((int) ($q['id'] ?? 0), (int) ($q['vid'] ?? 0)); if (!$v) a_json(404, ['error' => 'Version not found.']); a_json(200, ['version' => $v]);
  case 'version-restore': $need('content.edit'); $r = a_c_by_id((int) ($in['id'] ?? 0)); $v = $r ? a_c_version((int) $r['id'], (int) ($in['vid'] ?? 0)) : null; if (!$v) a_json(404, ['error' => 'Version not found.']);
    $d = $v['data']; $st = a_save_status($r); $n = a_c_put($r['type'], $r['slug'], $d, $st, $u, 'Restored version #' . $v['id'], $r['origin'], 1);
    if ($r['type'] === 'blog') a_draft_write('blog', $r['slug'], a_blog_render($r['slug'], $d));
    if ($r['type'] === 'tool') a_draft_write('tool', $r['slug'], a_tool_render($d, a_dir_load()));
    if ($r['type'] === 'page') a_draft_write('page', $r['slug'], a_page_render($r['slug'], $d));
    a_audit($u, 'content.' . $r['type'] . '.version_restored', $r['slug'] . ' #' . $v['id']); a_json(200, ['item' => a_row_out($n), 'note' => 'Restored into the draft. Publish to make it live on staging.']);
  case 'draft-view': $need('content.view'); $t = (string) ($q['type'] ?? ''); $s = (string) ($q['slug'] ?? '');
    if (!in_array($t, A_TYPES, true) || !a_slug_ok($s)) a_json(400, ['error' => 'Bad request.']);
    $h = a_draft_read($t, $s); if ($h === null) a_json(404, ['error' => 'No draft saved yet.']);
    $h = (string) preg_replace('#<script\b(?![^>]*application/ld\+json)[^>]*>.*?</script>#is', '', $h);   // inert preview
    a_draft_headers(); echo a_preview_banner($h); exit;

  // ---------------- blogs ----------------
  case 'blog-list': $need('content.view'); $due = a_blog_run_due(); foreach ($due as $s) a_audit($u, 'content.blog.scheduled_published', $s);
    $rows = []; foreach (a_q("SELECT id,slug,status,title,changed,updated,updated_by,published,scheduled_at,origin FROM content WHERE type='blog'")->fetchAll() as $r) $rows[$r['slug']] = $r;
    $out = [];
    foreach (a_blog_posts() as $slug => $info) { $r = $rows[$slug] ?? null; unset($rows[$slug]);
      if ($r) { $out[] = ['slug' => $slug, 'title' => $r['title'], 'status' => $r['status'], 'changed' => (bool) $r['changed'], 'updated' => (int) $r['updated'], 'updated_by' => $r['updated_by'], 'scheduled_at' => $r['scheduled_at'] ? (int) $r['scheduled_at'] : null, 'id' => (int) $r['id']]; continue; }
      $out[] = ['slug' => $slug, 'title' => preg_replace('/\s*[|\x{2014}-]\s*AIUseFlow\s*$/u', '', $info['title']), 'status' => 'published', 'changed' => false, 'updated' => (int) $info['mtime'], 'updated_by' => 'site generator', 'scheduled_at' => null, 'id' => null]; }
    foreach ($rows as $slug => $r) $out[] = ['slug' => $slug, 'title' => $r['title'], 'status' => $r['status'], 'changed' => (bool) $r['changed'], 'updated' => (int) $r['updated'], 'updated_by' => $r['updated_by'], 'scheduled_at' => $r['scheduled_at'] ? (int) $r['scheduled_at'] : null, 'id' => (int) $r['id']];
    usort($out, fn($a, $b) => $b['updated'] <=> $a['updated']);
    a_json(200, ['items' => $out, 'can_publish' => a_can($u, 'content.publish'), 'scheduled_published' => $due]);
  case 'blog-get': $need('content.view'); $slug = a_slug_req($q); $r = a_c_get('blog', $slug);
    if (!$r) { $f = a_site_file(a_blog_rel($slug)); if (!is_file($f)) a_json(404, ['error' => 'Post not found.']);
      $d = a_blog_parse((string) file_get_contents($f)); a_json(200, ['item' => ['id' => null, 'slug' => $slug, 'status' => 'published', 'origin' => 'import', 'changed' => false, 'data' => $d + ['slug_locked' => true]], 'url' => '/' . a_blog_rel($slug)]); }
    a_json(200, ['item' => a_row_out($r), 'url' => '/' . a_blog_rel($slug)]);
  case 'blog-save': $need('content.edit'); $slug = a_slug_req($in); $cur = a_c_get('blog', $slug); $isNew = !empty($in['is_new']);
    $exists = is_file(a_site_file(a_blog_rel($slug)));
    if ($isNew && ($cur || $exists)) a_json(409, ['error' => 'A post with this slug already exists.']);
    if (!$isNew && !$cur && !$exists) a_json(404, ['error' => 'Post not found.']);
    if (!$cur && $exists) $cur = a_blog_import($slug, $u);   // first edit of a generator post: keep the original as version 1
    $d = array_merge($cur['data'] ?? [], a_blog_validate($in, (bool) ($cur['data']['slug_locked'] ?? false)));
    if ($d['format'] === 'html') $d['body'] = a_html_clean($d['body']);
    $d['modified_time'] = date('c');
    $html = a_blog_render($slug, $d); $st = a_save_status($cur);
    $n = a_c_put('blog', $slug, $d, $st, $u, mb_substr((string) ($in['note'] ?? '') ?: 'Saved draft', 0, 200), $cur ? $cur['origin'] : 'new', 1, ['scheduled_at' => $st === 'scheduled' ? $cur['scheduled_at'] : null]);
    a_draft_write('blog', $slug, $html); a_audit($u, $cur ? 'content.blog.saved' : 'content.blog.created', $slug);
    a_json(200, ['item' => a_row_out($n)]);
  case 'blog-publish': case 'blog-schedule': case 'blog-archive':
    $need('content.publish'); $slug = a_slug_req($in); $cur = a_c_get('blog', $slug);
    if (!$cur && is_file(a_site_file(a_blog_rel($slug)))) $cur = a_blog_import($slug, $u);
    if (!$cur) a_json(404, ['error' => 'Post not found.']); $d = $cur['data'];
    if ($act === 'blog-publish') { if (empty($d['published_time'])) $d['published_time'] = date('c'); $b = a_publish_file(a_blog_rel($slug), a_blog_render($slug, $d));
      $n = a_c_put('blog', $slug, $d, 'published', $u, 'Published to staging', $cur['origin'], 0, ['published' => a_now()]); a_audit($u, 'content.blog.published', $slug . ($b ? ' (backup kept)' : ''));
      a_json(200, ['item' => a_row_out($n), 'url' => '/' . a_blog_rel($slug)]); }
    if ($act === 'blog-schedule') { $at = (int) ($in['at'] ?? 0); if ($at < a_now() + 60 || $at > a_now() + 366 * 86400) a_json(422, ['error' => 'Pick a time at least 1 minute ahead and within a year.']);
      $n = a_c_put('blog', $slug, $d, 'scheduled', $u, 'Scheduled for ' . date('Y-m-d H:i', $at), $cur['origin'], null, ['scheduled_at' => $at]); a_draft_write('blog', $slug, a_blog_render($slug, $d));
      a_audit($u, 'content.blog.scheduled', $slug . ' at ' . date('c', $at)); a_json(200, ['item' => a_row_out($n), 'note' => 'Publishes the first time the Blogs list is opened after this time (no background cron on this host).']); }
    a_shell_get(a_blog_rel($slug)); $b = a_unpublish_file(a_blog_rel($slug)); $n = a_c_put('blog', $slug, $d, 'archived', $u, 'Archived (staging page removed)', $cur['origin'], null);
    a_audit($u, 'content.blog.archived', $slug . ($b ? ' (backup kept)' : '')); a_json(200, ['item' => a_row_out($n)]);
  case 'blog-unschedule': $need('content.publish'); $cur = a_c_get('blog', a_slug_req($in)); if (!$cur || $cur['status'] !== 'scheduled') a_json(409, ['error' => 'Post is not scheduled.']);
    $was = is_file(a_site_file(a_blog_rel($cur['slug']))) ? 'published' : 'draft';
    $n = a_c_put('blog', $cur['slug'], $cur['data'], $was, $u, 'Schedule cancelled', $cur['origin'], null); a_audit($u, 'content.blog.unscheduled', $cur['slug']); a_json(200, ['item' => a_row_out($n)]);

  // ---------------- AI tools ----------------
  case 'tool-list': $need('content.view'); $dir = a_dir_load(); $rows = [];
    foreach (a_q("SELECT id,slug,status,changed,updated,updated_by FROM content WHERE type='tool'")->fetchAll() as $r) $rows[$r['slug']] = $r;
    $out = []; foreach ($dir['tools'] as $t) { $s = (string) ($t['slug'] ?? ''); $r = $rows[$s] ?? null; unset($rows[$s]);
      $out[] = ['slug' => $s, 'name' => $t['name'] ?? $s, 'department' => $t['department'] ?? '', 'featured' => !empty($t['featured']), 'rank' => $t['rank'] ?? null, 'affiliate' => !empty($t['affiliate_url']), 'status' => $r ? $r['status'] : 'published', 'changed' => $r ? (bool) $r['changed'] : false, 'id' => $r ? (int) $r['id'] : null]; }
    foreach ($rows as $s => $r) { $c = a_c_get('tool', $s); $out[] = ['slug' => $s, 'name' => $c['data']['name'] ?? $s, 'department' => $c['data']['department'] ?? '', 'featured' => !empty($c['data']['featured']), 'rank' => $c['data']['rank'] ?? null, 'affiliate' => !empty($c['data']['affiliate_url']), 'status' => $r['status'], 'changed' => (bool) $r['changed'], 'id' => (int) $r['id']]; }
    a_json(200, ['items' => $out, 'departments' => $dir['departments'], 'can_publish' => a_can($u, 'content.publish')]);
  case 'tool-get': $need('content.view'); $slug = a_slug_req($q); $dir = a_dir_load(); $r = a_c_get('tool', $slug); $i = a_dir_find($dir, $slug);
    if (!$r && $i === null) a_json(404, ['error' => 'Tool not found.']);
    a_json(200, ['item' => $r ? a_row_out($r) : ['id' => null, 'slug' => $slug, 'status' => 'published', 'changed' => false, 'data' => $dir['tools'][$i]], 'departments' => $dir['departments'], 'url' => '/t/' . $slug . '.html']);
  case 'tool-save': $need('content.edit'); $slug = a_slug_req($in); $dir = a_dir_load(); $cur = a_c_get('tool', $slug); $i = a_dir_find($dir, $slug); $isNew = !empty($in['is_new']);
    if ($isNew && ($cur || $i !== null || is_file(a_site_file('t/' . $slug . '.html')))) a_json(409, ['error' => 'A tool with this slug already exists.']);
    if (!$isNew && !$cur && $i === null) a_json(404, ['error' => 'Tool not found.']);
    if (!$cur && $i !== null) $cur = a_c_put('tool', $slug, $dir['tools'][$i], 'published', $u, 'Imported from directory.json', 'import', 0);
    $base = $cur['data'] ?? ['slug' => $slug, 'popularity' => 0]; $base['slug'] = $slug;
    $t = a_tool_validate($in, $base, array_keys($dir['departments'])); $st = a_save_status($cur);
    $n = a_c_put('tool', $slug, $t, $st, $u, mb_substr((string) ($in['note'] ?? '') ?: 'Saved draft', 0, 200), $cur ? $cur['origin'] : 'new', 1);
    a_draft_write('tool', $slug, a_tool_render($t, $dir)); a_audit($u, $cur ? 'content.tool.saved' : 'content.tool.created', $slug); a_json(200, ['item' => a_row_out($n)]);
  case 'tool-publish': case 'tool-restore': $need('content.publish'); $slug = a_slug_req($in); $cur = a_c_get('tool', $slug); if (!$cur) a_json(404, ['error' => 'Save the tool first.']);
    if ($act === 'tool-restore' && $cur['status'] !== 'archived') a_json(409, ['error' => 'Tool is not archived.']);
    $dir = a_dir_load(); $t = $cur['data']; $i = a_dir_find($dir, $slug); if ($i === null) $dir['tools'][] = $t; else $dir['tools'][$i] = $t;
    $html = a_tool_render($t, $dir); a_dir_save($dir); a_publish_file('t/' . $slug . '.html', $html);
    $n = a_c_put('tool', $slug, $t, 'published', $u, $act === 'tool-restore' ? 'Restored from archive' : 'Published to staging', $cur['origin'], 0, ['published' => a_now()]);
    a_audit($u, 'content.tool.' . ($act === 'tool-restore' ? 'restored' : 'published'), $slug); a_json(200, ['item' => a_row_out($n), 'url' => '/t/' . $slug . '.html']);
  case 'tool-archive': $need('content.publish'); $slug = a_slug_req($in); $dir = a_dir_load(); $cur = a_c_get('tool', $slug); $i = a_dir_find($dir, $slug);
    if (!$cur && $i === null) a_json(404, ['error' => 'Tool not found.']); if ($cur && $cur['status'] === 'archived') a_json(409, ['error' => 'Already archived.']);
    if (!$cur) $cur = a_c_put('tool', $slug, $dir['tools'][$i], 'published', $u, 'Imported from directory.json', 'import', 0);
    if ($i !== null) { array_splice($dir['tools'], $i, 1); a_dir_save($dir); } a_shell_get('t/' . $slug . '.html'); a_shell_get(A_TOOL_TEMPLATE); a_unpublish_file('t/' . $slug . '.html');
    $n = a_c_put('tool', $slug, $cur['data'], 'archived', $u, 'Archived (removed from directory.json, page moved to backup)', $cur['origin'], null);
    a_audit($u, 'content.tool.archived', $slug); a_json(200, ['item' => a_row_out($n)]);

  // ---------------- media ----------------
  case 'media-list': $need('content.view'); $tr = ($q['trash'] ?? '') === '1'; if ($tr) $need('media.delete');
    a_json(200, ['items' => a_media_list($tr), 'can_delete' => a_can($u, 'media.delete'), 'webp_available' => function_exists('imagewebp')]);
  case 'media-upload': $need('media.upload'); if (a_rate_limited('upl:' . $u['id'], 60, 3600)) a_json(429, ['error' => 'Upload limit reached (60 per hour).']);
    if (empty($_FILES['file'])) a_json((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 1024 ? 413 : 422, ['error' => (int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 1024 ? 'File is larger than the server upload limit.' : 'Choose an image to upload.']);
    $r = a_media_upload($_FILES['file'], ($_POST['webp'] ?? '') === '1', $u); $alt = mb_substr(trim((string) ($_POST['alt'] ?? '')), 0, 300);
    if ($alt !== '') a_q('UPDATE media SET alt=? WHERE id=?', [$alt, $r['id']]); a_audit($u, 'content.media.uploaded', $r['path']); a_json(200, $r);
  case 'media-alt': $need('content.edit'); $id = (int) ($in['id'] ?? 0); $alt = mb_substr(trim((string) ($in['alt'] ?? '')), 0, 300); a_cdb();
    if (!a_q('SELECT 1 FROM media WHERE id=?', [$id])->fetchColumn()) a_json(404, ['error' => 'Media not found.']);
    a_q('UPDATE media SET alt=? WHERE id=?', [$alt, $id]); a_audit($u, 'content.media.alt_changed', '#' . $id); a_json(200, ['ok' => true]);
  case 'media-delete': $need('media.delete'); $mm = a_media_delete((int) ($in['id'] ?? 0)); a_audit($u, 'content.media.deleted', $mm['path']); a_json(200, ['ok' => true]);
  case 'media-restore': $need('media.delete'); $mm = a_media_restore((int) ($in['id'] ?? 0)); a_audit($u, 'content.media.restored', $mm['path']); a_json(200, ['ok' => true]);

  // ---------------- website builder pages ----------------
  case 'page-list': $need('content.view'); a_json(200, ['items' => array_map(fn($r) => ['id' => (int) $r['id'], 'slug' => $r['slug'], 'title' => $r['title'], 'status' => $r['status'], 'changed' => (bool) $r['changed'], 'updated' => (int) $r['updated'], 'updated_by' => $r['updated_by'], 'url' => '/' . a_page_rel($r['slug'])],
      a_q("SELECT id,slug,title,status,changed,updated,updated_by FROM content WHERE type='page' ORDER BY updated DESC")->fetchAll()), 'can_publish' => a_can($u, 'content.publish')]);
  case 'page-get': $need('content.view'); $r = a_c_get('page', a_slug_req($q)); if (!$r) a_json(404, ['error' => 'Page not found.']); a_json(200, ['item' => a_row_out($r), 'url' => '/' . a_page_rel($r['slug'])]);
  case 'page-new': $need('content.edit'); $slug = a_slug_req($in); if (a_c_get('page', $slug) || is_file(a_site_file(a_page_rel($slug)))) a_json(409, ['error' => 'A page with this slug already exists.']);
    $home = ($in['kind'] ?? '') === 'home'; $title = mb_substr(trim((string) ($in['title'] ?? '')), 0, 200) ?: ($home ? 'AIUseFlow homepage (draft copy)' : 'New landing page');
    $html = $home ? a_home_copy() : '<section style="padding:48px 20px;text-align:center"><h1>' . a_h($title) . '</h1><p>Start editing: drag blocks from the panel on the right.</p></section>';
    $d = ['title' => $title, 'description' => '', 'html' => $html, 'css' => '', 'project' => null, 'kind' => $home ? 'home-copy' : 'landing'];
    $n = a_c_put('page', $slug, $d, 'draft', $u, $home ? 'Created from staging homepage' : 'Created', 'new', 1); a_draft_write('page', $slug, a_page_render($slug, $d));
    a_audit($u, 'content.page.created', $slug . ($home ? ' (homepage copy)' : '')); a_json(200, ['item' => a_row_out($n)]);
  case 'page-save': $need('content.edit'); $slug = a_slug_req($in); $cur = a_c_get('page', $slug); if (!$cur) a_json(404, ['error' => 'Page not found.']);
    $pj = $in['project'] ?? null; $pjs = $pj === null ? '' : json_encode($pj); if (strlen($pjs) > 3000000) a_json(413, ['error' => 'Page is too large to save.']);
    $d = $cur['data']; $d['title'] = mb_substr(trim((string) ($in['title'] ?? $d['title'])), 0, 200); $d['description'] = mb_substr(trim((string) ($in['description'] ?? $d['description'])), 0, 400);
    $d['html'] = a_html_clean((string) ($in['html'] ?? ''), true); $d['css'] = a_css_clean((string) ($in['css'] ?? '')); $d['project'] = null;   // never store raw editor JSON: the builder reloads from the sanitized HTML/CSS only
    $n = a_c_put('page', $slug, $d, a_save_status($cur), $u, mb_substr((string) ($in['note'] ?? '') ?: 'Saved draft', 0, 200), $cur['origin'], 1);
    a_draft_write('page', $slug, a_page_render($slug, $d)); a_audit($u, 'content.page.saved', $slug); a_json(200, ['item' => ['id' => (int) $n['id'], 'status' => $n['status'], 'changed' => true, 'updated' => (int) $n['updated']]]);
  case 'page-publish': case 'page-unpublish': $need('content.publish'); $cur = a_c_get('page', a_slug_req($in)); if (!$cur) a_json(404, ['error' => 'Page not found.']);
    if ($act === 'page-unpublish') { a_unpublish_file(a_page_rel($cur['slug'])); $n = a_c_put('page', $cur['slug'], $cur['data'], 'archived', $u, 'Unpublished from staging', $cur['origin'], null); a_audit($u, 'content.page.unpublished', $cur['slug']); a_json(200, ['item' => a_row_out($n)]); }
    a_publish_file(a_page_rel($cur['slug']), a_page_render($cur['slug'], $cur['data']));
    $n = a_c_put('page', $cur['slug'], $cur['data'], 'published', $u, 'Published to staging', $cur['origin'], 0, ['published' => a_now()]); a_audit($u, 'content.page.published', $cur['slug']);
    a_json(200, ['item' => a_row_out($n), 'url' => '/' . a_page_rel($cur['slug'])]);
  }
}
