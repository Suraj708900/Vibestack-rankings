<?php
// Phase 4 Website Builder v1: GrapesJS drafts stored in SQLite, published to staging /lp/<slug>.html inside the site shell (header/footer from staging index.html).
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
const A_LP_DIR = 'lp';
function a_page_rel(string $slug): string { return A_LP_DIR . '/' . $slug . '.html'; }
// Starting content for "copy of the staging homepage": the <main> of preview/index.html, sanitized (scripts removed; dynamic widgets become static).
function a_home_copy(): string {
  $p = (string) file_get_contents(a_site_file('index.html')); $a = strpos($p, '<main'); $b = strpos($p, '</main>');
  if ($a === false || $b === false) throw new RuntimeException('homepage main not found');
  $inner = substr($p, (int) strpos($p, '>', $a) + 1, $b - strpos($p, '>', $a) - 1);
  return a_html_clean($inner, true);
}
function a_page_render(string $slug, array $d): string {
  $tpl = (string) file_get_contents(a_site_file('about.html'));   // plain content page shell (nav, footer, consent, pinned assets)
  $canon = A_SITE . '/' . a_page_rel($slug); $title = $d['title'] ?: 'AIUseFlow';
  $page = a_set_head_common($tpl, ['title' => $title, 'description' => $d['description'], 'canonical' => $canon, 'og_title' => $title, 'og_description' => $d['description'], 'og_image' => A_SITE . '/img/og-default.png']);
  $p = strpos($page, '</head>'); $h = substr($page, 0, $p);
  $h = (string) preg_replace('#<script type="application/ld\+json">.*?</script>#s', '', $h);
  $h = (string) preg_replace('#<meta name="robots"[^>]*>#', '', $h) . '<meta name="robots" content="noindex, nofollow">';   // builder pages stay noindex until Suraj decides
  $h .= '<style id="lp-css">' . a_css_clean((string) $d['css']) . '</style>';
  $page = $h . substr($page, $p);
  $a = strpos($page, '<main'); $b = strpos($page, '</main>'); if ($a === false || $b === false) throw new RuntimeException('shell main not found');
  return substr($page, 0, $a) . '<main class="lp">' . a_html_clean((string) $d['html'], true) . substr($page, $b);
}
