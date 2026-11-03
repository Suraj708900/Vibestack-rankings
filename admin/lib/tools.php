<?php
// Phase 4 AI Tools CMS: edits the staging copy of data/directory.json and regenerates staging /t/<slug>.html from an existing tool-page shell.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
const A_TOOL_TEMPLATE = 't/10web.html';

function a_dir_load(): array { $f = a_site_file('data/directory.json'); $d = json_decode((string) @file_get_contents($f), true); if (!is_array($d) || !isset($d['tools'])) throw new RuntimeException('directory.json unreadable'); return $d; }
function a_dir_save(array $d): void { $d['updated'] = date('Y-m-d'); a_publish_file('data/directory.json', json_encode($d, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT)); }
function a_dir_find(array $d, string $slug): ?int { foreach ($d['tools'] as $i => $t) if (($t['slug'] ?? '') === $slug) return $i; return null; }
function a_dept_name(array $d, string $k): string { $v = $d['departments'][$k] ?? null; return is_string($v) ? $v : (is_array($v) ? (string) ($v['name'] ?? $k) : ucwords(str_replace('-', ' ', $k))); }
function a_tool_validate(array $in, array $base, array $depts): array {
  $s = fn($k, $n = 300) => mb_substr(trim((string) ($in[$k] ?? '')), 0, $n);
  $t = $base;   // keep every unknown generator field untouched
  $t['name'] = $s('name', 120); if ($t['name'] === '') throw new InvalidArgumentException('Name is required.');
  $t['url'] = $s('url', 400); if (!preg_match('#^https://[^\s"<>]+$#', $t['url'])) throw new InvalidArgumentException('Official URL must start with https://');
  $t['description'] = $s('description', 600);
  $dep = $s('department', 60); if (!in_array($dep, $depts, true)) throw new InvalidArgumentException('Pick a valid category.'); $t['department'] = $dep;
  $t['categories'] = array_values(array_intersect(array_map('strval', (array) ($in['categories'] ?? [])), $depts));
  $t['tags'] = array_values(array_unique(array_filter(array_map(fn($x) => mb_substr(strtolower(trim((string) $x)), 0, 40), (array) ($in['tags'] ?? [])))));
  $t['key_features'] = array_values(array_filter(array_map(fn($x) => mb_substr(trim((string) $x), 0, 200), (array) ($in['key_features'] ?? []))));
  $p = (array) ($t['pricing'] ?? []); $p['free_plan'] = in_array($in['free_plan'] ?? '', ['yes', 'no', 'unknown'], true) ? $in['free_plan'] : 'unknown';
  $p['starting_price'] = $s('starting_price', 60); $pu = $s('pricing_url', 400); if ($pu !== '' && !preg_match('#^https://[^\s"<>]+$#', $pu)) throw new InvalidArgumentException('Pricing URL must start with https://'); $p['url'] = $pu; $t['pricing'] = $p;
  $aff = $s('affiliate_url', 600); if ($aff !== '' && !preg_match('#^https://[^\s"<>]+$#', $aff)) throw new InvalidArgumentException('Affiliate link must start with https://');
  $t['affiliate_url'] = $aff; $t['affiliate_disclosure'] = !empty($in['affiliate_disclosure']);
  if ($aff !== '' && !$t['affiliate_disclosure']) throw new InvalidArgumentException('Affiliate links need the disclosure turned on.');
  $t['featured'] = !empty($in['featured']); $r = $in['rank'] ?? ''; $t['rank'] = ($r === '' || $r === null) ? null : max(1, min(9999, (int) $r));
  $t['promo_code'] = $s('promo_code', 60); $logo = $s('logo', 300); if ($logo !== '' && !preg_match('#^/[A-Za-z0-9_./-]+$#', $logo)) throw new InvalidArgumentException('Logo must be a site path.'); $t['logo'] = $logo;
  return $t;
}
function a_tool_sections(array $t): array {
  $n = a_h($t['name']); $slug = $t['slug']; $aff = (string) ($t['affiliate_url'] ?? '');
  $href = $aff !== '' ? $aff : '/go/' . $slug;
  $logo = $t['logo'] ? '<img class="ph-logo" src="' . a_h($t['logo']) . '" width="56" height="56" alt="' . $n . ' logo" loading="eager" decoding="async">' : '';
  $disc = !empty($t['affiliate_disclosure']) ? '<p class="sub aff-disclosure">Disclosure: this is an affiliate link. If you buy through it, AIUseFlow may earn a commission at no extra cost to you.</p>' : '';
  $hero = '<section class="tool-hero card"><div class="ph ph-brand"><span class="ph-ov"></span>' . $logo . '</div><div class="tool-hero-body"><h1>' . $n . (!empty($t['featured']) ? ' <span class="bdg">Featured</span>' : '') . '</h1><p>' . a_h((string) $t['description']) . '</p>' .
    '<a class="cta-aff" href="' . a_h($href) . '" data-tool="' . a_h($slug) . '" target="_blank" rel="sponsored nofollow noopener" aria-label="Visit Official Site for ' . $n . '">Visit Official Site →</a>' . $disc . '</div></section>';
  $p = (array) ($t['pricing'] ?? []);
  $pr = '<section class="card dsec"><h2>Pricing</h2><ul class="kv"><li><b>Free plan:</b> ' . a_h((string) ($p['free_plan'] ?? 'unknown')) . '</li>' . (($p['starting_price'] ?? '') !== '' ? '<li><b>Lowest listed paid price:</b> ' . a_h($p['starting_price']) . '</li>' : '') .
    (($p['url'] ?? '') !== '' ? '<li><b>Pricing page:</b> <a href="' . a_h($p['url']) . '" target="_blank" rel="nofollow noopener">' . a_h($p['url']) . '</a></li>' : '') . '<li class="sub">Prices change, confirm on the official site.</li></ul></section>';
  $kf = $t['key_features'] ? '<section class="card dsec"><h2>Key features</h2><ul>' . implode('', array_map(fn($x) => '<li>' . a_h($x) . '</li>', $t['key_features'])) . '</ul></section>' : '';
  $tags = !empty($t['tags']) ? '<section class="card dsec"><h2>Tags</h2><p>' . implode('', array_map(fn($x) => '<span class="bdg">' . a_h($x) . '</span>', $t['tags'])) . '</p></section>' : '';
  return [$hero, $pr, $kf . $tags];
}
function a_tool_render(array $t, array $dir): string {
  $slug = $t['slug']; $rel = 't/' . $slug . '.html'; [$own, $page] = a_shell($rel, A_TOOL_TEMPLATE);
  $dn = a_dept_name($dir, $t['department']); $title = $t['name'] . ': Pricing, Features & Alternatives · AIUseFlow';
  $desc = mb_substr($t['name'] . ': ' . $t['description'] . ' Pricing, free plan, key features and ' . strtolower($dn) . ' alternatives.', 0, 300);
  $page = a_set_head_common($page, ['title' => $title, 'description' => $desc, 'canonical' => A_SITE . '/' . $rel, 'og_title' => $title, 'og_description' => $desc, 'og_image' => A_SITE . '/img/og-default.png']);
  [$hero, $pr, $kf] = a_tool_sections($t);
  $m0 = strpos($page, '<main>'); $m1 = strpos($page, '</main>'); if ($m0 === false || $m1 === false) throw new RuntimeException('tool template main not found');
  $main = substr($page, $m0, $m1 - $m0);
  $crumb = '<p class="sub"><a href="/directory/">Directory</a> › <a href="/directory/' . a_h($t['department']) . '.html">' . a_h($dn) . '</a></p>';
  $style = preg_match('#^<main><style>.*?</style>#s', $main, $sm) ? substr($sm[0], 6) : '';
  if ($own && preg_match('#<section class="tool-hero card">(<div class="ph ph-brand">.*?)<div class="tool-hero-body">#s', $main, $hm)) $hero = (string) preg_replace('#<div class="ph ph-brand">.*?<div class="tool-hero-body">#s', str_replace('$', '\\$', $hm[1]) . '<div class="tool-hero-body">', $hero, 1);
  if ($own) {   // keep the generator's other sections (stats, deals, reviews, alternatives); swap hero, pricing and features
    $main = (string) preg_replace('#<p class="sub"><a href="/directory/">.*?</p>#s', str_replace('$', '\\$', $crumb), $main, 1);
    $main = (string) preg_replace('#<section class="tool-hero card">.*?</section>#s', str_replace('$', '\\$', $hero), $main, 1);
    $main = (string) preg_replace('#<section class="card dsec"><h2>Pricing</h2>.*?</section>#s', str_replace('$', '\\$', $pr), $main, 1);
    if (preg_match('#<section class="card dsec"><h2>Key features</h2>.*?</section>(<section class="card dsec"><h2>Tags</h2>.*?</section>)?#s', $main)) $main = (string) preg_replace('#<section class="card dsec"><h2>Key features</h2>.*?</section>(<section class="card dsec"><h2>Tags</h2>.*?</section>)?#s', str_replace('$', '\\$', $kf), $main, 1);
    else $main = str_replace($pr, $pr . $kf, $main);
    $main = (string) preg_replace('#<section class="card dsec"><h2>Tags</h2>.*?</section>#s', '', $main, substr_count($main, '<h2>Tags</h2>') > 1 ? 1 : 0);
  } else $main = '<main>' . $style . $crumb . $hero . $pr . $kf;
  $main = (string) preg_replace('#<script type="application/ld\+json">.*?</script>#s', '', $main);
  $main .= a_ld(['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => [['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => A_SITE . '/'], ['@type' => 'ListItem', 'position' => 2, 'name' => 'Directory', 'item' => A_SITE . '/directory/'], ['@type' => 'ListItem', 'position' => 3, 'name' => $dn, 'item' => A_SITE . '/directory/' . $t['department'] . '.html'], ['@type' => 'ListItem', 'position' => 4, 'name' => $t['name']]]]);
  return substr($page, 0, $m0) . $main . substr($page, $m1);
}
