<?php
// Phase 4 Blogs CMS: import existing staging posts, render with a template clone of a generated post page, publish to staging /blog/.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
const A_BLOG_TEMPLATE = 'blog/mcp-explained.html';   // shell (head/nav/footer) for brand-new posts

function a_blog_rel(string $slug): string { return 'blog/' . $slug . '.html'; }
function a_rx(string $re, string $s, int $g = 1): string { return preg_match($re, $s, $m) ? html_entity_decode($m[$g], ENT_QUOTES | ENT_HTML5, 'UTF-8') : ''; }
function a_blog_posts(): array {
  $out = []; foreach (glob(a_site_root() . '/blog/*.html') ?: [] as $f) { $slug = basename($f, '.html'); if ($slug === 'index' || !a_slug_ok($slug)) continue;
    $h = (string) file_get_contents($f, false, null, 0, 12000); if (!str_contains($h, 'BlogPosting') && !str_contains($h, 'og:type" content="article"')) continue;
    $out[$slug] = ['slug' => $slug, 'title' => a_rx('#<title>(.*?)</title>#s', $h), 'mtime' => filemtime($f), 'published_time' => a_rx('#"datePublished": "([^"]+)"#', $h)]; }
  return $out;
}
// Parse a generated post page into editable fields. Body = article content between the top share bar and the author box.
function a_blog_parse(string $page): array {
  $head = substr($page, 0, (int) strpos($page, '</head>'));
  $art0 = strpos($page, '<article class="post">'); $art1 = strpos($page, '</article>');
  if ($art0 === false || $art1 === false) throw new RuntimeException('not a post page');
  $art = substr($page, $art0, $art1 - $art0);
  $sh = strpos($art, '<div class="share"'); $sh_end = $sh === false ? false : strpos($art, '</div>', $sh);
  $ab = strpos($art, '<section class="card author-box">');
  $body = ($sh_end !== false) ? substr($art, $sh_end + 6, ($ab !== false ? $ab : strlen($art)) - $sh_end - 6) : '';
  $ld = []; if (preg_match_all('#<script type="application/ld\+json">(.*?)</script>#s', $head, $mm)) foreach ($mm[1] as $j) { $x = json_decode($j, true); if ($x) $ld[] = $x; }
  $bp = []; $crumb = [];
  foreach ($ld as $x) foreach ($x['@graph'] ?? [$x] as $g) { if (($g['@type'] ?? '') === 'BlogPosting') $bp = $g; if (($g['@type'] ?? '') === 'BreadcrumbList') $crumb = $g; }
  $crumbs = a_rx('#<nav class="crumbs[^"]*"[^>]*>(.*?)</nav>#s', $page) ? substr($page, strpos($page, '<nav class="crumbs'), 0) : '';
  preg_match_all('#<nav class="crumbs[^"]*"[^>]*>(.*?)</nav>#s', $page, $cm); $cat = ''; $catUrl = '';
  if (!empty($cm[1][0]) && preg_match_all('#<a href="([^"]+)">(.*?)</a>#', $cm[1][0], $ca, PREG_SET_ORDER) && count($ca) >= 3) { $catUrl = $ca[2][1]; $cat = html_entity_decode($ca[2][2], ENT_QUOTES | ENT_HTML5); }
  $fig = preg_match('#<figure class="post-hero">.*?</figure>#s', $art, $fm) ? $fm[0] : '';
  return [
    'title' => a_rx('#<h1>(.*?)</h1>#s', $art), 'seo_title' => a_rx('#<title>(.*?)</title>#s', $head),
    'description' => a_rx('#<meta name="description" content="([^"]*)"#', $head), 'canonical' => a_rx('#<link rel="canonical" href="([^"]*)"#', $head),
    'og_title' => a_rx('#<meta property="og:title" content="([^"]*)"#', $head), 'og_description' => a_rx('#<meta property="og:description" content="([^"]*)"#', $head),
    'og_image' => a_rx('#<meta property="og:image" content="([^"]*)"#', $head),
    'cover' => a_rx('#<img class="ph-img" src="([^"]+)"#', $fig), 'cover_alt' => a_rx('#<img class="ph-img"[^>]*alt="([^"]*)"#', $fig), 'cover_html' => $fig,
    'category' => $cat, 'category_url' => $catUrl, 'keyword' => (string) ($bp['keywords'] ?? ''),
    'published_time' => (string) ($bp['datePublished'] ?? a_rx('#article:published_time" content="([^"]*)"#', $head)), 'modified_time' => (string) ($bp['dateModified'] ?? ''),
    'format' => 'html', 'body' => trim($body), 'extra_ld' => array_values(array_filter($ld, fn($x) => !isset($x['@graph']) && ($x['@type'] ?? '') === 'FAQPage')),
  ];
}
function a_blog_import(string $slug, array $u): array {
  $f = a_site_file(a_blog_rel($slug)); if (!a_slug_ok($slug) || !is_file($f)) throw new InvalidArgumentException('Post file not found.');
  $d = a_blog_parse((string) file_get_contents($f)); $d['slug_locked'] = true;
  return a_c_put('blog', $slug, $d, 'published', $u, 'Imported from staging page', 'import', 0, ['published' => filemtime($f)]);
}
function a_blog_validate(array $in, bool $locked): array {
  $s = fn($k, $n = 300) => mb_substr(trim((string) ($in[$k] ?? '')), 0, $n);
  $d = ['title' => $s('title'), 'seo_title' => $s('seo_title'), 'description' => $s('description', 400), 'canonical' => $s('canonical', 300), 'og_title' => $s('og_title'), 'og_description' => $s('og_description', 400),
    'og_image' => $s('og_image', 400), 'cover' => $s('cover', 400), 'cover_alt' => $s('cover_alt'), 'category' => $s('category', 80), 'category_url' => $s('category_url', 200), 'keyword' => $s('keyword', 120),
    'format' => ($in['format'] ?? 'markdown') === 'html' ? 'html' : 'markdown', 'body' => (string) ($in['body'] ?? '')];
  if ($d['title'] === '') throw new InvalidArgumentException('Title is required.');
  if (strlen($d['body']) > 1500000) throw new InvalidArgumentException('Body is too large.');
  foreach (['canonical', 'og_image'] as $k) if ($d[$k] !== '' && !preg_match('#^https://aiuseflow\.com/[^\s"<>]*$#', $d[$k])) throw new InvalidArgumentException(ucfirst(str_replace('_', ' ', $k)) . ' must start with https://aiuseflow.com/');
  foreach (['cover', 'category_url'] as $k) if ($d[$k] !== '' && !preg_match('#^/[A-Za-z0-9_./-]+$#', $d[$k])) throw new InvalidArgumentException(ucfirst(str_replace('_', ' ', $k)) . ' must be a site path like /img/uploads/x.webp');
  return $d;
}
function a_blog_body_html(array $d): string { $b = $d['format'] === 'html' ? $d['body'] : a_heading_ids(a_md($d['body'])); return a_html_clean($b); }
function a_blog_render(string $slug, array $d): string {
  $d += ['seo_title' => '', 'description' => '', 'canonical' => '', 'og_title' => '', 'og_description' => '', 'og_image' => '', 'cover' => '', 'cover_alt' => '', 'category' => '', 'category_url' => '', 'keyword' => '', 'published_time' => '', 'extra_ld' => null, 'cover_html' => '', 'format' => 'markdown', 'body' => ''];
  $rel = a_blog_rel($slug); [$own, $tpl] = a_shell($rel, A_BLOG_TEMPLATE);
  $canon = $d['canonical'] ?: A_SITE . '/blog/' . $slug . '.html'; $title = $d['title']; $seo = $d['seo_title'] ?: $title; $desc = $d['description'];
  $img = $d['og_image'] ?: ($d['cover'] ? a_abs($d['cover']) : A_SITE . '/img/og-default.png');
  $now = date('c'); $pub = $d['published_time'] ?: $now; $mod = $now;
  $page = a_set_head_common($tpl, ['title' => $seo, 'description' => $desc, 'canonical' => $canon, 'og_title' => $d['og_title'] ?: $seo, 'og_description' => $d['og_description'] ?: $desc, 'og_image' => $img, 'og_image_alt' => $d['cover_alt'] ?: $title]);
  $body = a_blog_body_html($d); $words = str_word_count(strip_tags($body)); $mins = max(1, (int) round($words / 230));
  $cat = $d['category'] ?: 'Blog'; $catUrl = $d['category_url'] ?: '/blog/';
  // head: replace LD-JSON (keep FAQ blocks whose questions still appear in the body), article times, hero preload
  $p = strpos($page, '</head>'); $h = substr($page, 0, $p); $rest = substr($page, $p);
  $h = (string) preg_replace('#<script type="application/ld\+json">.*?</script>#s', '', $h);
  $h = (string) preg_replace('#<link rel="preload"[^>]*as="image"[^>]*>#', '', $h);
  $h = (string) preg_replace('#<meta property="article:(published|modified)_time" content="[^"]*">#', '', $h);
  $graph = ['@context' => 'https://schema.org', '@graph' => [
    ['@type' => 'BlogPosting', '@id' => $canon . '#article', 'headline' => $title, 'description' => $desc, 'image' => [$img], 'datePublished' => $pub, 'dateModified' => $mod,
      'author' => ['@type' => 'Person', 'name' => 'Suraj Kumar', 'url' => A_SITE . '/about.html'], 'publisher' => ['@type' => 'Organization', '@id' => A_SITE . '/#org', 'name' => 'AIUseFlow', 'url' => A_SITE . '/', 'logo' => ['@type' => 'ImageObject', 'url' => A_SITE . '/img/logo.png', 'width' => 512, 'height' => 512]],
      'mainEntityOfPage' => ['@type' => 'WebPage', '@id' => $canon], 'keywords' => $d['keyword'], 'wordCount' => $words, 'inLanguage' => 'en', 'articleSection' => $cat],
    ['@type' => 'BreadcrumbList', 'itemListElement' => [['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => A_SITE . '/'], ['@type' => 'ListItem', 'position' => 2, 'name' => 'Blog', 'item' => A_SITE . '/blog/'], ['@type' => 'ListItem', 'position' => 3, 'name' => $cat, 'item' => a_abs($catUrl)], ['@type' => 'ListItem', 'position' => 4, 'name' => $title]]]]];
  $ld = a_ld($graph); $plain = html_entity_decode(strip_tags($body), ENT_QUOTES | ENT_HTML5);
  foreach ($d['extra_ld'] ?? [] as $x) { $q = array_values(array_filter($x['mainEntity'] ?? [], fn($e) => str_contains($plain, (string) ($e['name'] ?? '\0')))); if ($q) { $x['mainEntity'] = $q; $ld .= a_ld($x); } }
  $h .= $ld . '<meta property="article:published_time" content="' . a_h($pub) . '"><meta property="article:modified_time" content="' . a_h($mod) . '">';
  if ($d['cover']) $h .= '<link rel="preload" as="image" href="' . a_h($d['cover']) . '" fetchpriority="high">';
  $page = $h . $rest;
  // main: crumbs + article
  $fig = '';
  if (($d['cover_html'] ?? '') !== '' && a_rx('#<img class="ph-img" src="([^"]+)"#', $d['cover_html']) === $d['cover']) $fig = (string) preg_replace('#(<img class="ph-img"[^>]*alt=")[^"]*(")#', '${1}' . str_replace('$', '\\$', a_h($d['cover_alt'])) . '$2', $d['cover_html'], 1);
  elseif ($d['cover']) { $wh = ''; $mf = a_site_file($d['cover']); if (is_file($mf) && ($sz = @getimagesize($mf))) $wh = ' width="' . $sz[0] . '" height="' . $sz[1] . '"';
    $fig = '<figure class="post-hero"><img class="ph-img" src="' . a_h($d['cover']) . '"' . $wh . ' alt="' . a_h($d['cover_alt']) . '" fetchpriority=high decoding="async"></figure>'; }
  $u = rawurlencode($canon); $t = rawurlencode($title);
  $share = '<div class="share" aria-label="Share"><span class="sub">Share:</span> <a href="https://twitter.com/intent/tweet?url=' . $u . '&text=' . $t . '" target="_blank" rel="noopener">X</a> <a href="https://www.linkedin.com/sharing/share-offsite/?url=' . $u . '" target="_blank" rel="noopener">LinkedIn</a> <a href="https://wa.me/?text=' . $t . '%20' . $u . '" target="_blank" rel="noopener">WhatsApp</a> <button class="s" data-copy>Copy link</button></div>';
  $fmt = fn($iso) => ($ts = strtotime($iso)) ? date('j M Y', $ts) : '';
  $byline = '<p class="sub byline">By <a href="/about.html">Suraj Kumar</a> · Published <time datetime="' . a_h($pub) . '">' . $fmt($pub) . '</time>' . ($own ? ' · Updated <time datetime="' . a_h($mod) . '">' . $fmt($mod) . '</time>' : '') . ' · ' . $mins . ' min read</p>';
  $main = '<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/blog/">Blog</a> › <a href="' . a_h($catUrl) . '">' . a_h($cat) . '</a></nav><article class="post">' . $fig . '<h1>' . a_h($title) . '</h1>' . $byline . $share . $body .
    '<section class="card author-box"><h2>About the author</h2><p><b>Suraj Kumar</b> builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. <a href="/about.html">How we rank tools</a>.</p></section>' . $share;
  $m0 = strpos($page, '<nav class="crumbs'); $m1 = strpos($page, '</article>'); if ($m0 === false || $m1 === false) throw new RuntimeException('template main not found');
  $after = substr($page, $m1);
  if (!$own) { $after = (string) preg_replace('#<aside class="card prod-box".*?</aside>#s', '', $after, 1); $after = (string) preg_replace('#<section class="related">.*?</section>#s', '', $after, 1); }
  return substr($page, 0, $m0) . $main . $after;
}
// Publish posts whose scheduled time has passed (no cron on staging: runs when the Blogs list is opened).
function a_blog_run_due(): array {
  a_cdb(); $done = [];
  foreach (a_q("SELECT * FROM content WHERE type='blog' AND status='scheduled' AND scheduled_at<=?", [a_now()])->fetchAll() as $r) {
    $d = json_decode($r['data'], true) ?: []; $u = ['id' => null, 'email' => 'scheduler (' . $r['updated_by'] . ')'];
    if (!isset($d['published_time']) || $d['published_time'] === '') $d['published_time'] = date('c', (int) $r['scheduled_at']);
    a_publish_file(a_blog_rel($r['slug']), a_blog_render($r['slug'], $d));
    a_c_put('blog', $r['slug'], $d, 'published', $u, 'Scheduled publish', 'new', 0, ['published' => a_now()]); a_audit(null, 'content.blog.scheduled_published', $r['slug']); $done[] = $r['slug'];
  }
  return $done;
}
