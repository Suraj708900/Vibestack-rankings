<?php
// Real one-page SEO & speed checker: safe fetcher (SSRF-guarded, pinned DNS, manual redirects, caps), HTML analysis,
// transparent scoring (_audit_scoring.json) and private result storage. No crawling: the submitted page + robots.txt,
// sitemap, favicon and one http:// probe only. Every number comes from a real response; nothing is estimated or invented.
if (!defined('VS_API')) { http_response_code(404); exit; }
require_once __DIR__ . '/_ssrf.php';

const AUD_SCHEMA = 1;
const AUD_VERSION = 'audit-1.0.0';
const AUD_UA = 'Mozilla/5.0 (compatible; AIUseFlowAuditBot/1.0; +https://aiuseflow.com/audit-tool)';
const AUD_DEFAULTS = [
  'enabled' => true,              // kill switch
  'per_ip_per_day' => 5, 'per_session_per_day' => 5, 'per_net_per_day' => 20, 'global_per_day' => 300,
  'cooldown_seconds' => 15, 'domain_per_10min' => 3, 'cache_minutes' => 60, 'retention_days' => 30,
  'max_concurrent' => 3, 'timeout_seconds' => 12, 'max_html_bytes' => 3145728, 'max_redirects' => 5,
];
function aud_cfg(): array {
  static $c = null; if ($c !== null) return $c;
  $f = getenv('AUDIT_TOOL_CONFIG') ?: vs_private_dir() . '/audit-tool.php';
  $u = is_file($f) ? (require $f) : [];
  return $c = array_merge(AUD_DEFAULTS, is_array($u) ? $u : []);
}
function aud_int(string $k, int $min, int $max): int { return max($min, min($max, (int) (aud_cfg()[$k] ?? AUD_DEFAULTS[$k]))); }
function aud_scoring(): array { static $s = null; return $s ??= json_decode((string) file_get_contents(__DIR__ . '/_audit_scoring.json'), true); }

// ---------- safe fetcher ----------
// One HTTP request to a validated URL. DNS is resolved once by the guard and the connection is pinned to that IP
// (CURLOPT_RESOLVE) so a second, different DNS answer (rebinding) can never be used. Returns array; 'error' set on failure.
function aud_request(array $v, string $method, int $cap, int $timeout): array {
  $ip = $v['ips'][0] ?? null; if (!$ip) return ['error' => 'dns'];
  $hostPort = $v['host'] . ':' . $v['port'];
  $ch = curl_init($v['url']);
  $hdr = []; $body = ''; $over = false;
  $opts = [CURLOPT_RETURNTRANSFER => false, CURLOPT_FOLLOWLOCATION => false, CURLOPT_PROTOCOLS => CURLPROTO_HTTP | CURLPROTO_HTTPS,
    CURLOPT_TIMEOUT => $timeout, CURLOPT_CONNECTTIMEOUT => 6, CURLOPT_USERAGENT => AUD_UA, CURLOPT_ENCODING => '',
    CURLOPT_HTTPHEADER => ['Accept: text/html,application/xhtml+xml;q=0.9,*/*;q=0.5', 'Accept-Language: en-IN,en;q=0.8'],
    CURLOPT_RESOLVE => [$hostPort . ':' . (str_contains($ip, ':') ? '[' . $ip . ']' : $ip)],
    CURLOPT_SSL_VERIFYPEER => true, CURLOPT_SSL_VERIFYHOST => 2, CURLOPT_NOSIGNAL => true,
    CURLOPT_HEADERFUNCTION => function ($c, $line) use (&$hdr) {
      $t = trim($line); if (preg_match('~^HTTP/\S+\s+\d+~', $t)) $hdr = [];
      elseif (($p = strpos($t, ':')) !== false && count($hdr) < 200) { $k = strtolower(trim(substr($t, 0, $p))); $hdr[$k][] = trim(substr($t, $p + 1)); }
      return strlen($line); },
    CURLOPT_WRITEFUNCTION => function ($c, $chunk) use (&$body, &$over, $cap) {
      if (strlen($body) + strlen($chunk) > $cap) { $over = true; return 0; } $body .= $chunk; return strlen($chunk); },
  ];
  if ($method === 'HEAD') $opts[CURLOPT_NOBODY] = true;
  // Test-only: connect a fixture "public" IP to a local fixture server. Honoured solely by PHP's built-in dev server.
  if (PHP_SAPI === 'cli-server' && ($m = json_decode((string) getenv('SCAN_TEST_CONNECT'), true)) && isset($m[$ip])) {
    $opts[CURLOPT_CONNECT_TO] = [$hostPort . ':' . $m[$ip]]; unset($opts[CURLOPT_RESOLVE]);
    if ($v['scheme'] === 'https') { $opts[CURLOPT_SSL_VERIFYPEER] = false; $opts[CURLOPT_SSL_VERIFYHOST] = 0; }
  }
  curl_setopt_array($ch, $opts);
  curl_exec($ch);
  $err = curl_errno($ch); $info = curl_getinfo($ch); curl_close($ch);
  $out = ['status' => (int) $info['http_code'], 'headers' => $hdr, 'body' => $body, 'ttfb_ms' => (int) round(($info['starttransfer_time'] ?? 0) * 1000),
    'total_ms' => (int) round(($info['total_time'] ?? 0) * 1000), 'wire_bytes' => (int) ($info['size_download'] ?? 0), 'ip_v6' => str_contains($ip, ':')];
  if ($over) return $out + ['error' => 'too_large'];
  if ($err === CURLE_OPERATION_TIMEDOUT) return $out + ['error' => 'timeout'];
  if (in_array($err, [35, 51, 53, 54, 58, 59, 60, 64, 66, 77, 80, 82, 83, 90, 91], true)) return $out + ['error' => 'tls'];
  if ($err) return $out + ['error' => 'connect'];
  return $out;
}
// GET/HEAD with manual redirects (max N); every hop re-validated (scheme, port, credentials, DNS -> public IPs only).
function aud_fetch(string $url, string $method = 'GET', ?int $cap = null, ?int $maxRedirects = null): array {
  $cap ??= aud_int('max_html_bytes', 65536, 10485760); $maxRedirects ??= aud_int('max_redirects', 0, 5);
  $timeout = aud_int('timeout_seconds', 3, 30); $hops = []; $cur = $url; $seen = [];
  for ($i = 0; $i <= $maxRedirects; $i++) {
    $v = scan_validate_url($cur, true);
    if (is_string($v)) return ['error' => $i === 0 ? 'bad_url' : 'blocked_redirect', 'message' => $v, 'hops' => $hops];
    if (isset($seen[$v['url']])) return ['error' => 'redirect_loop', 'hops' => $hops];
    $seen[$v['url']] = 1;
    $r = aud_request($v, $method, $cap, $timeout);
    $r['url'] = $v['url'];
    $loc = $r['headers']['location'][0] ?? null;
    if (empty($r['error']) && in_array($r['status'], [301, 302, 303, 307, 308], true) && $loc !== null) {
      $hops[] = ['url' => $v['url'], 'status' => $r['status']];
      $cur = aud_abs_url($loc, $v['url']); if ($cur === null) return ['error' => 'blocked_redirect', 'hops' => $hops];
      if ($r['status'] === 303) $method = $method === 'HEAD' ? 'HEAD' : 'GET';
      continue;
    }
    $r['hops'] = $hops; return $r;
  }
  return ['error' => 'too_many_redirects', 'hops' => $hops];
}
function aud_abs_url(string $ref, string $base): ?string {
  $ref = trim($ref); if ($ref === '' || strlen($ref) > 2048) return null;
  if (preg_match('~^[a-z][a-z0-9+.-]*:~i', $ref)) return $ref;
  $b = parse_url($base); if (!$b || empty($b['host'])) return null;
  $origin = $b['scheme'] . '://' . $b['host'] . (isset($b['port']) ? ':' . $b['port'] : '');
  if (str_starts_with($ref, '//')) return $b['scheme'] . ':' . $ref;
  if ($ref[0] === '/') return $origin . $ref;
  if ($ref[0] === '?') return $origin . ($b['path'] ?? '/') . $ref;
  if ($ref[0] === '#') return $base;
  $dir = preg_replace('~/[^/]*$~', '/', $b['path'] ?? '/'); return $origin . $dir . $ref;
}

// ---------- robots.txt (RFC 9309 longest-match, user-agent * and Googlebot groups) ----------
function aud_robots_groups(string $txt): array {
  $groups = []; $cur = null; $lastWasAgent = false;
  foreach (preg_split('/\r\n|\r|\n/', $txt) as $line) {
    $line = trim(preg_replace('/#.*/', '', $line)); if ($line === '' || !str_contains($line, ':')) continue;
    [$k, $val] = array_map('trim', explode(':', $line, 2)); $k = strtolower($k);
    if ($k === 'user-agent') { if (!$lastWasAgent) { $groups[] = ['agents' => [], 'rules' => []]; $cur = count($groups) - 1; } $groups[$cur]['agents'][] = strtolower($val); $lastWasAgent = true; continue; }
    $lastWasAgent = false;
    if ($cur !== null && ($k === 'allow' || $k === 'disallow')) $groups[$cur]['rules'][] = [$k, $val];
  }
  return $groups;
}
function aud_robots_allowed(string $txt, string $path, string $agent = 'googlebot'): array {
  $groups = aud_robots_groups($txt); $rules = null; $matched = '*';
  foreach ($groups as $g) if (in_array($agent, $g['agents'], true)) { $rules = array_merge($rules ?? [], $g['rules']); $matched = $agent; }
  if ($rules === null) foreach ($groups as $g) if (in_array('*', $g['agents'], true)) $rules = array_merge($rules ?? [], $g['rules']);
  if ($rules === null) return [true, null, 'none'];
  $best = null; $bestLen = -1;
  foreach ($rules as [$type, $pat]) {
    if ($pat === '') continue;
    $re = '~^' . str_replace(['\*', '\$'], ['.*', '$'], preg_quote($pat, '~')) . '~';
    if (preg_match($re, $path)) { $len = strlen($pat); if ($len > $bestLen || ($len === $bestLen && $type === 'allow')) { $best = [$type, $pat]; $bestLen = $len; } }
  }
  return [$best === null || $best[0] === 'allow', $best ? ucfirst($best[0]) . ': ' . $best[1] : null, $matched];
}

// ---------- analysis ----------
function aud_doc(string $html): DOMDocument {
  $d = new DOMDocument(); libxml_use_internal_errors(true);
  if (!mb_check_encoding($html, 'UTF-8')) $html = mb_convert_encoding($html, 'UTF-8', 'ISO-8859-1');
  $d->loadHTML('<?xml encoding="UTF-8">' . $html, LIBXML_NONET | LIBXML_NOERROR | LIBXML_NOWARNING | LIBXML_COMPACT | LIBXML_PARSEHUGE);
  libxml_clear_errors(); return $d;
}
function aud_t(?string $s, int $max = 300): string { $s = trim(preg_replace('/\s+/u', ' ', (string) $s)); return mb_strlen($s) > $max ? mb_substr($s, 0, $max) . '…' : $s; }
function aud_meta(DOMXPath $x, string $attr, string $name): array {
  $o = []; foreach ($x->query('//meta[@' . $attr . ']') as $m) if (strtolower(trim($m->getAttribute($attr))) === $name) $o[] = $m->getAttribute('content'); return $o;
}
function aud_hdr(array $h, string $k): ?string { return isset($h[$k]) ? implode(', ', $h[$k]) : null; }
const AUD_DOCS = [
  'title' => 'https://developers.google.com/search/docs/appearance/title-link',
  'snippet' => 'https://developers.google.com/search/docs/appearance/snippet',
  'canonical' => 'https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls',
  'robots_meta' => 'https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag',
  'robots_txt' => 'https://developers.google.com/search/docs/crawling-indexing/robots/intro',
  'sitemap' => 'https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview',
  'favicon' => 'https://developers.google.com/search/docs/appearance/favicon-in-search',
  'headings' => 'https://developers.google.com/search/docs/fundamentals/seo-starter-guide',
  'https' => 'https://developers.google.com/search/docs/crawling-indexing/http-network-errors',
  'page_experience' => 'https://developers.google.com/search/docs/appearance/page-experience',
  'mobile' => 'https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing',
  'images' => 'https://developers.google.com/search/docs/appearance/google-images',
  'structured' => 'https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data',
  'redirects' => 'https://developers.google.com/search/docs/crawling-indexing/301-redirects',
  'links' => 'https://developers.google.com/search/docs/crawling-indexing/links-crawlable',
  'lang' => 'https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/lang',
  'hsts' => 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Strict-Transport-Security',
  'csp' => 'https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP',
  'xfo' => 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options',
  'xcto' => 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Content-Type-Options',
  'referrer' => 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy',
  'permissions' => 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Permissions-Policy',
  'mixed' => 'https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content',
  'compression' => 'https://web.dev/articles/reduce-network-payloads-using-text-compression',
  'cache' => 'https://web.dev/articles/http-cache',
  'ttfb' => 'https://web.dev/articles/ttfb',
  'cls' => 'https://web.dev/articles/optimize-cls',
  'render' => 'https://web.dev/articles/render-blocking-resources',
  'og' => 'https://ogp.me/',
  'twitter' => 'https://developer.x.com/en/docs/x-for-websites/cards/overview/markup',
];
function aud_chk(array &$out, string $id, string $label, string $status, string $found, string $why, string $fix, string $doc): void {
  $sc = aud_scoring()['checks'][$id] ?? ['seo', 0];
  $out[] = ['id' => $id, 'category' => $sc[0], 'weight' => $sc[1], 'label' => $label, 'status' => $status, 'found' => $found, 'why' => $why, 'fix' => $fix, 'learn' => AUD_DOCS[$doc] ?? null];
}
// Pure analysis of already-fetched responses: deterministic (golden-fixture testable).
function aud_analyze(array $page, array $extra): array {
  $h = $page['headers']; $html = $page['body']; $final = $page['url']; $fp = parse_url($final); $host = $fp['host'];
  $isHttps = ($fp['scheme'] ?? '') === 'https';
  $d = aud_doc($html); $x = new DOMXPath($d); $C = [];
  $q = fn($e) => $x->query($e);
  // --- SEO ---
  $st = $page['status'];
  aud_chk($C, 'http_status', 'HTTP status', $st === 200 ? 'pass' : 'fail', "The page answered HTTP $st" . ($page['hops'] ? ' after ' . count($page['hops']) . ' redirect(s)' : '') . '.',
    'Search engines index pages that return 200. Errors (4xx/5xx) are usually dropped from results.', $st === 200 ? 'Nothing to do.' : 'Make the URL return 200, or redirect it (301) to the right page.', 'https');
  $rm = array_map('strtolower', array_merge(aud_meta($x, 'name', 'robots'), aud_meta($x, 'name', 'googlebot')));
  $xr = strtolower((string) aud_hdr($h, 'x-robots-tag'));
  $noindex = str_contains(implode(',', $rm), 'noindex') || str_contains(implode(',', $rm), 'none') || preg_match('/(^|[,\s:])(noindex|none)\b/', $xr);
  aud_chk($C, 'indexable', 'Indexing allowed (robots meta / X-Robots-Tag)', $noindex ? 'fail' : 'pass',
    'robots meta: ' . ($rm ? aud_t(implode(' | ', $rm), 120) : 'none') . '; X-Robots-Tag: ' . ($xr !== '' ? aud_t($xr, 120) : 'none') . '.',
    'A noindex rule tells Google not to show this page in search results.', $noindex ? 'If this page should appear in search, remove noindex from the robots meta tag and the X-Robots-Tag header. (Keep it if the page is meant to be private, e.g. a staging site.)' : 'Nothing to do.', 'robots_meta');
  $rb = $extra['robots'] ?? null; $path = ($fp['path'] ?? '/') . (isset($fp['query']) ? '?' . $fp['query'] : '');
  if ($rb && empty($rb['error']) && $rb['status'] === 200) {
    [$ok, $rule, $grp] = aud_robots_allowed($rb['body'], $path);
    aud_chk($C, 'robots_allowed', 'Page allowed by robots.txt', $ok ? 'pass' : 'fail', $ok ? 'robots.txt does not block this path for Googlebot' . ($rule ? " (matching rule: $rule)" : '') . '.' : "Blocked for Googlebot by \"$rule\" (group: $grp).",
      'Google does not crawl URLs disallowed in robots.txt, so it cannot read their content.', $ok ? 'Nothing to do.' : 'Remove or narrow the Disallow rule if this page should be crawled.', 'robots_txt');
    aud_chk($C, 'robots_txt', 'robots.txt', 'pass', 'Found /robots.txt (HTTP 200, ' . strlen($rb['body']) . ' bytes).', 'robots.txt controls crawling and can list your sitemap. It is optional.', 'Nothing to do.', 'robots_txt');
  } else {
    $s = $rb['status'] ?? 0;
    aud_chk($C, 'robots_allowed', 'Page allowed by robots.txt', $s >= 500 || !empty($rb['error']) ? 'warn' : 'pass', $s >= 500 || !empty($rb['error']) ? 'robots.txt could not be read (' . ($rb['error'] ?? "HTTP $s") . '). Google may pause crawling when robots.txt returns server errors.' : "No robots.txt (HTTP $s): everything may be crawled.", 'Google does not crawl URLs disallowed in robots.txt.', 'Make /robots.txt return 200 or 404, never 5xx.', 'robots_txt');
    aud_chk($C, 'robots_txt', 'robots.txt', 'warn', $s ? "No robots.txt (HTTP $s)." : 'robots.txt could not be fetched.', 'robots.txt is optional, but it is the standard place to point crawlers to your sitemap.', 'Add a /robots.txt (our free robots.txt generator can help) with a Sitemap: line.', 'robots_txt');
  }
  $sm = $extra['sitemap'] ?? null;
  aud_chk($C, 'sitemap', 'XML sitemap', $sm && $sm['found'] ? 'pass' : 'warn', $sm && $sm['found'] ? 'Found sitemap at ' . $sm['url'] . ($sm['from_robots'] ? ' (listed in robots.txt).' : '.') : 'No sitemap found in robots.txt or at /sitemap.xml.',
    'A sitemap helps search engines discover your pages. Small, well-linked sites may not need one.', $sm && $sm['found'] ? 'Nothing to do.' : 'Create a sitemap.xml and add "Sitemap: https://' . $host . '/sitemap.xml" to robots.txt.', 'sitemap');
  $titles = $q('//head/title'); if (!$titles->length) $titles = $q('//title');
  $title = $titles->length ? aud_t($titles->item(0)->textContent, 500) : '';
  $tl = mb_strlen($title);
  aud_chk($C, 'title', 'Title tag', $tl === 0 ? 'fail' : (($tl < 10 || $tl > 60 || $titles->length > 1) ? 'warn' : 'pass'),
    $tl ? "\"" . aud_t($title, 120) . "\" ($tl characters" . ($titles->length > 1 ? ', ' . $titles->length . ' title tags' : '') . ').' : 'No <title> found.',
    'Google often uses the title tag for the title link in results. Very long titles get truncated; Google has no fixed character limit, ~60 characters is a common display guide.',
    $tl === 0 ? 'Add a unique, descriptive <title> to every page.' : ($tl > 60 ? 'Shorten it and put the most important words first.' : ($tl < 10 ? 'Make it more descriptive.' : ($titles->length > 1 ? 'Keep only one <title> element.' : 'Nothing to do.'))), 'title');
  $md = aud_meta($x, 'name', 'description'); $mdt = aud_t($md[0] ?? '', 500); $ml = mb_strlen($mdt);
  aud_chk($C, 'meta_description', 'Meta description', $ml === 0 ? 'warn' : (($ml < 50 || $ml > 160 || count($md) > 1) ? 'warn' : 'pass'),
    $ml ? "\"" . aud_t($mdt, 160) . "\" ($ml characters" . (count($md) > 1 ? ', ' . count($md) . ' description tags' : '') . ').' : 'No meta description.',
    'Google may use it as the snippet under your title (it can also write its own). It is not a ranking factor, but a clear summary can earn clicks.',
    $ml === 0 ? 'Add a unique 1–2 sentence summary of the page.' : ($ml > 160 ? 'Shorten it; long descriptions get cut off.' : ($ml < 50 ? 'Add a bit more detail.' : (count($md) > 1 ? 'Keep one description tag.' : 'Nothing to do.'))), 'snippet');
  $can = []; foreach ($q('//link[@rel]') as $l) if (in_array('canonical', preg_split('/\s+/', strtolower($l->getAttribute('rel'))), true)) $can[] = trim($l->getAttribute('href'));
  $hc = aud_hdr($h, 'link'); $canHdr = $hc && preg_match('/<([^>]+)>\s*;\s*rel="?canonical"?/i', $hc, $mm) ? $mm[1] : null;
  if (count($can) > 1) aud_chk($C, 'canonical', 'Canonical URL', 'fail', count($can) . ' canonical tags found.', 'Conflicting canonicals make Google ignore them.', 'Keep exactly one rel="canonical".', 'canonical');
  elseif ($can) { $ca = aud_abs_url($can[0], $final); $same = $ca && rtrim($ca, '/') === rtrim($final, '/');
    aud_chk($C, 'canonical', 'Canonical URL', $ca && preg_match('~^https?://~', $ca) ? 'pass' : 'warn', 'rel="canonical" → ' . aud_t($can[0], 200) . ($same ? ' (this page).' : ' (points to a different URL — fine if intentional).'),
      'A canonical tells Google which URL you prefer when the same content is reachable at several URLs. It is a hint, not a directive.', $ca ? 'Nothing to do if this is the preferred URL.' : 'Use an absolute URL.', 'canonical'); }
  else aud_chk($C, 'canonical', 'Canonical URL', $canHdr ? 'pass' : 'warn', $canHdr ? 'Canonical sent in the Link header: ' . aud_t($canHdr, 200) : 'No rel="canonical" found.', 'Without a canonical Google picks one itself, which may not be the URL you prefer.', 'Add <link rel="canonical" href="https://' . $host . ($fp['path'] ?? '/') . '"> to the <head>.', 'canonical');
  $hs = []; foreach ($q('//h1|//h2|//h3|//h4|//h5|//h6') as $e) $hs[] = [(int) substr($e->nodeName, 1), aud_t($e->textContent, 120)];
  $h1 = array_values(array_filter($hs, fn($a) => $a[0] === 1));
  aud_chk($C, 'h1', 'Main heading (H1)', count($h1) ? 'pass' : 'warn', count($h1) ? count($h1) . ' H1: "' . $h1[0][1] . '"' . (count($h1) > 1 ? ' and more (several H1s are fine for Google if they make sense).' : '.') : 'No <h1> in the HTML.',
    'A clear main heading helps people and search engines understand the page topic.', count($h1) ? 'Nothing to do.' : 'Add one visible <h1> describing the page.', 'headings');
  $skips = []; $prev = 0; foreach ($hs as [$lv, $tx]) { if ($prev && $lv > $prev + 1) $skips[] = "H$prev→H$lv"; $prev = $lv; }
  aud_chk($C, 'heading_order', 'Heading hierarchy', !$hs ? 'warn' : ($skips ? 'warn' : 'pass'), !$hs ? 'No headings found.' : count($hs) . ' headings' . ($skips ? '; skipped levels: ' . implode(', ', array_slice(array_unique($skips), 0, 5)) . '.' : '; no skipped levels.'),
    'A logical outline helps screen-reader users navigate and makes the structure clear.', $skips ? 'Use headings in order (H2 under H1, H3 under H2) and style them with CSS instead.' : 'Nothing to do.', 'headings');
  $fav = $q('//link[contains(translate(@rel,"ICON","icon"),"icon")]')->length; $fh = $extra['favicon'] ?? null; $fok = $fav > 0 || ($fh && empty($fh['error']) && $fh['status'] === 200);
  aud_chk($C, 'favicon', 'Favicon', $fok ? 'pass' : 'warn', $fav ? "$fav icon link(s) in <head>." : ($fok ? '/favicon.ico answered 200.' : 'No icon link and /favicon.ico did not answer 200.'), 'Google can show your favicon next to your result.', $fok ? 'Nothing to do.' : 'Add <link rel="icon" href="/favicon.ico"> (at least 48×48).', 'favicon');
  // links
  $int = 0; $ext = 0; $nofollow = 0; $empty = 0;
  foreach ($q('//a[@href]') as $a) { $href = trim($a->getAttribute('href')); if ($href === '' || $href[0] === '#' || preg_match('~^(javascript|mailto|tel):~i', $href)) { if (stripos($href, 'javascript:') === 0) $empty++; continue; }
    $u = aud_abs_url($href, $final); $hh = $u ? strtolower((string) parse_url($u, PHP_URL_HOST)) : '';
    if ($hh === $host || $hh === 'www.' . $host || 'www.' . $hh === $host) $int++; else $ext++;
    if (str_contains(strtolower($a->getAttribute('rel')), 'nofollow')) $nofollow++; }
  aud_chk($C, 'links', 'Links on the page', 'info', "$int internal, $ext external link(s)" . ($nofollow ? ", $nofollow nofollow" : '') . ($empty ? ", $empty javascript: link(s) (not crawlable)" : '') . '.',
    'Google discovers pages through crawlable <a href> links.', $int === 0 ? 'Link to your important pages with normal <a href> links.' : 'Nothing to do.', 'links');
  // --- performance ---
  $ttfb = $page['ttfb_ms'];
  aud_chk($C, 'ttfb', 'Server response time (TTFB, measured from our server)', $ttfb <= 800 ? 'pass' : ($ttfb <= 1800 ? 'warn' : 'fail'), "{$ttfb} ms to first byte (includes DNS, connection and TLS; one measurement from our server, not from your visitors' devices).",
    'web.dev suggests a TTFB of 0.8 s or less for most sites. A slow server delays everything else.', $ttfb <= 800 ? 'Nothing to do.' : 'Enable page caching, use a CDN, or reduce server-side work.', 'ttfb');
  $enc = strtolower((string) aud_hdr($h, 'content-encoding'));
  $compressed = (bool) preg_match('/\b(gzip|br|zstd|deflate)\b/', $enc);
  aud_chk($C, 'compression', 'Text compression', $compressed ? 'pass' : (strlen($html) < 1400 ? 'pass' : 'fail'), $compressed ? "Content-Encoding: $enc (" . number_format($page['wire_bytes']) . ' bytes transferred for ' . number_format(strlen($html)) . ' bytes of HTML).' : 'No Content-Encoding (HTML sent uncompressed).',
    'gzip or Brotli usually shrinks HTML by 60–80%, so pages arrive faster.', $compressed ? 'Nothing to do.' : 'Turn on gzip/Brotli in your server or CDN settings.', 'compression');
  $kb = round(strlen($html) / 1024, 1);
  aud_chk($C, 'html_size', 'HTML size', $kb <= 150 ? 'pass' : ($kb <= 500 ? 'warn' : 'fail'), "$kb KB of HTML (uncompressed).", 'Large HTML takes longer to download and parse, especially on mobile.', $kb <= 150 ? 'Nothing to do.' : 'Move inline data/CSS/SVG to cached files, paginate long lists.', 'page_experience');
  $cc = aud_hdr($h, 'cache-control'); $et = aud_hdr($h, 'etag'); $lm = aud_hdr($h, 'last-modified');
  aud_chk($C, 'cache_headers', 'Cache headers on the page', ($cc || $et || $lm) ? 'pass' : 'warn', 'Cache-Control: ' . ($cc ? aud_t($cc, 100) : 'none') . '; ETag: ' . ($et ? 'yes' : 'no') . '; Last-Modified: ' . ($lm ? 'yes' : 'no') . '.',
    'Cache headers let browsers and CDNs reuse or revalidate the page instead of downloading it again.', ($cc || $et || $lm) ? 'Nothing to do.' : 'Send Cache-Control (e.g. "no-cache" with an ETag for HTML, long max-age for versioned assets).', 'cache');
  $scripts = $q('//script[@src]')->length; $inl = $q('//script[not(@src)]')->length; $css = 0; foreach ($q('//link[@rel]') as $l) if (in_array('stylesheet', preg_split('/\s+/', strtolower($l->getAttribute('rel'))), true)) $css++;
  $imgs = $q('//img'); $nImg = $imgs->length;
  aud_chk($C, 'resource_counts', 'Resources referenced in the HTML', 'info', "$scripts external scripts, $inl inline scripts, $css stylesheets, $nImg images (counted in the HTML only; files added later by JavaScript are not counted).", 'Every extra file costs a request; fewer, smaller files load faster.', 'Remove unused scripts and styles.', 'render');
  $block = 0; foreach ($q('//head/script[@src]') as $s) { $t = strtolower($s->getAttribute('type')); if (!$s->hasAttribute('async') && !$s->hasAttribute('defer') && $t !== 'module') $block++; }
  aud_chk($C, 'blocking_scripts', 'Render-blocking scripts in <head>', $block === 0 ? 'pass' : ($block <= 2 ? 'warn' : 'fail'), "$block external script(s) in <head> without async/defer.", 'Such scripts stop the browser from showing the page until they download and run.', $block ? 'Add defer (or async) to scripts that do not need to run before first paint.' : 'Nothing to do.', 'render');
  $noDim = 0; $noAlt = 0; $emptyAlt = 0; $lazy = 0;
  foreach ($imgs as $im) { if (!$im->hasAttribute('width') || !$im->hasAttribute('height')) $noDim++; if (!$im->hasAttribute('alt')) $noAlt++; elseif (trim($im->getAttribute('alt')) === '') $emptyAlt++; if (strtolower($im->getAttribute('loading')) === 'lazy') $lazy++; }
  aud_chk($C, 'img_dimensions', 'Image width/height set', $nImg === 0 ? 'info' : ($noDim === 0 ? 'pass' : ($noDim / $nImg <= 0.25 ? 'warn' : 'fail')), $nImg ? "$noDim of $nImg <img> without both width and height attributes; $lazy use loading=\"lazy\"." : 'No <img> elements in the HTML.',
    'Without dimensions the layout jumps when images load (Cumulative Layout Shift).', $noDim ? 'Add width and height attributes (or CSS aspect-ratio) to every image.' : 'Nothing to do.', 'cls');
  $nh = count($page['hops']);
  aud_chk($C, 'redirects', 'Redirect chain', $nh <= 1 ? 'pass' : 'warn', $nh ? "$nh redirect(s): " . implode(' → ', array_map(fn($p) => $p['status'] . ' ' . aud_t($p['url'], 80), $page['hops'])) . ' → ' . aud_t($final, 80) : 'No redirects.',
    'Each redirect adds a round trip before the page can load.', $nh > 1 ? 'Link and redirect straight to the final URL.' : 'Nothing to do.', 'redirects');
  // --- security ---
  aud_chk($C, 'https', 'HTTPS', $isHttps ? 'pass' : 'fail', $isHttps ? 'The final page is served over HTTPS with a valid certificate.' : 'The final page is served over plain HTTP.', 'HTTPS protects visitors and is a lightweight page-experience signal; browsers mark HTTP pages "Not secure".', $isHttps ? 'Nothing to do.' : 'Install a free TLS certificate (e.g. Let’s Encrypt) and redirect HTTP to HTTPS.', 'page_experience');
  $hp = $extra['http_probe'] ?? null;
  if ($hp === null) aud_chk($C, 'http_to_https', 'HTTP → HTTPS redirect', 'info', 'Not tested.', '', '', 'https');
  else { $toHttps = !empty($hp['final_https']);
    aud_chk($C, 'http_to_https', 'HTTP → HTTPS redirect', $toHttps ? 'pass' : ($isHttps ? 'fail' : 'fail'), 'http://' . $host . '/ → ' . ($hp['summary'] ?? 'no answer') . '.', 'Visitors and links that use http:// should land on the secure version.', $toHttps ? 'Nothing to do.' : 'Add a 301 redirect from http:// to https://.', 'redirects'); }
  $mixed = [];
  if ($isHttps) foreach ($q('//script[@src]|//img[@src]|//iframe[@src]|//audio[@src]|//video[@src]|//source[@src]|//link[@href][contains(@rel,"stylesheet")]|//img[@srcset]') as $e) {
    foreach (['src', 'href', 'srcset'] as $at) if ($e->hasAttribute($at) && preg_match('~(^|,\s*)http://~i', trim($e->getAttribute($at)))) $mixed[] = $e->nodeName . ' ' . aud_t($e->getAttribute($at), 80); }
  aud_chk($C, 'mixed_content', 'Mixed content', !$isHttps ? 'info' : ($mixed ? 'fail' : 'pass'), !$isHttps ? 'Page is not HTTPS.' : ($mixed ? count($mixed) . ' http:// resource(s), e.g. ' . implode('; ', array_slice($mixed, 0, 3)) : 'No http:// scripts, styles, images or frames in the HTML.'),
    'Browsers block or warn about insecure resources on secure pages.', $mixed ? 'Change these URLs to https:// (or relative URLs).' : 'Nothing to do.', 'mixed');
  $hsts = aud_hdr($h, 'strict-transport-security'); $age = $hsts && preg_match('/max-age=(\d+)/i', $hsts, $m2) ? (int) $m2[1] : 0;
  aud_chk($C, 'hsts', 'Strict-Transport-Security (HSTS)', !$isHttps ? 'fail' : ($age >= 15552000 ? 'pass' : ($hsts ? 'warn' : 'fail')), $hsts ? 'Strict-Transport-Security: ' . aud_t($hsts, 120) : 'Header not sent.', 'HSTS makes browsers always use HTTPS for your domain, blocking downgrade attacks.', $age >= 15552000 ? 'Nothing to do.' : 'Send "Strict-Transport-Security: max-age=31536000" (add includeSubDomains only if every subdomain supports HTTPS).', 'hsts');
  $csp = aud_hdr($h, 'content-security-policy'); $cspRo = aud_hdr($h, 'content-security-policy-report-only');
  $cspScripts = $csp && preg_match('~(^|;)\s*(script-src|default-src)\s~i', $csp);
  aud_chk($C, 'csp', 'Content-Security-Policy', $cspScripts ? 'pass' : 'warn', $csp ? 'Content-Security-Policy: ' . aud_t($csp, 160) . ($cspScripts ? '' : ' (no script-src or default-src, so scripts are not restricted).') : ($cspRo ? 'Only a report-only policy is sent.' : 'Header not sent.'), 'A CSP limits where scripts can load from and reduces the damage of XSS bugs.', $cspScripts ? 'Nothing to do.' : ($csp ? 'Add a script-src (or default-src) directive; test it first as Content-Security-Policy-Report-Only.' : 'Start with a report-only policy, then enforce it once nothing legitimate breaks.'), 'csp');
  $xfo = aud_hdr($h, 'x-frame-options'); $fa = $csp && stripos($csp, 'frame-ancestors') !== false;
  aud_chk($C, 'frame_protection', 'Clickjacking protection', ($xfo || $fa) ? 'pass' : 'warn', $xfo ? "X-Frame-Options: $xfo" . ($fa ? ' and CSP frame-ancestors.' : '.') : ($fa ? 'CSP frame-ancestors is set.' : 'Neither X-Frame-Options nor CSP frame-ancestors is sent.'), 'Stops other sites from loading your page in a hidden frame to trick clicks.', ($xfo || $fa) ? 'Nothing to do.' : 'Send "X-Frame-Options: SAMEORIGIN" or CSP "frame-ancestors \'self\'".', 'xfo');
  $xc = strtolower((string) aud_hdr($h, 'x-content-type-options'));
  aud_chk($C, 'nosniff', 'X-Content-Type-Options', str_contains($xc, 'nosniff') ? 'pass' : 'warn', $xc ? "X-Content-Type-Options: $xc" : 'Header not sent.', 'Stops browsers from guessing file types, which blocks some attacks.', str_contains($xc, 'nosniff') ? 'Nothing to do.' : 'Send "X-Content-Type-Options: nosniff".', 'xcto');
  $rp = aud_hdr($h, 'referrer-policy'); $rpm = $rp ?: implode(',', aud_meta($x, 'name', 'referrer'));
  aud_chk($C, 'referrer_policy', 'Referrer-Policy', $rpm ? (preg_match('/unsafe-url/i', $rpm) ? 'warn' : 'pass') : 'warn', $rpm ? 'Referrer-Policy: ' . aud_t($rpm, 100) : 'Not set (browsers default to strict-origin-when-cross-origin).', 'Controls how much of your URLs is shared with other sites.', $rpm ? 'Nothing to do.' : 'Send "Referrer-Policy: strict-origin-when-cross-origin".', 'referrer');
  $pp = aud_hdr($h, 'permissions-policy');
  aud_chk($C, 'permissions_policy', 'Permissions-Policy', $pp ? 'pass' : 'warn', $pp ? 'Permissions-Policy: ' . aud_t($pp, 120) : 'Header not sent.', 'Lets you switch off browser features (camera, geolocation…) you do not use.', $pp ? 'Nothing to do.' : 'Send e.g. "Permissions-Policy: camera=(), microphone=(), geolocation=()".', 'permissions');
  // --- mobile & accessibility ---
  $vp = aud_meta($x, 'name', 'viewport'); $vpv = strtolower($vp[0] ?? '');
  aud_chk($C, 'viewport', 'Mobile viewport', str_contains($vpv, 'width=device-width') ? (preg_match('/user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b/', $vpv) ? 'warn' : 'pass') : 'fail', $vp ? 'viewport: ' . aud_t($vp[0], 120) : 'No viewport meta tag.',
    'Google indexes the mobile version of pages. Without a viewport tag, phones show a zoomed-out desktop layout.', !$vp ? 'Add <meta name="viewport" content="width=device-width, initial-scale=1">.' : (preg_match('/user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1/', $vpv) ? 'Allow zooming: remove user-scalable=no / maximum-scale=1.' : 'Nothing to do.'), 'mobile');
  $lang = trim((string) ($q('//html')->item(0)?->getAttribute('lang') ?? ''));
  aud_chk($C, 'lang', 'Page language (lang attribute)', $lang !== '' ? 'pass' : 'warn', $lang !== '' ? "<html lang=\"" . aud_t($lang, 20) . '">' : 'No lang attribute on <html>.', 'Screen readers use it to pronounce text correctly; browsers use it for translation.', $lang !== '' ? 'Nothing to do.' : 'Add lang, e.g. <html lang="en"> or <html lang="hi">.', 'lang');
  $cov = $nImg ? round(100 * ($nImg - $noAlt) / $nImg) : 100;
  aud_chk($C, 'img_alt', 'Image alt text', $nImg === 0 ? 'info' : ($cov >= 90 ? 'pass' : ($cov >= 50 ? 'warn' : 'fail')), $nImg ? "$cov% of $nImg images have an alt attribute ($noAlt missing" . ($emptyAlt ? ", $emptyAlt empty alt = decorative" : '') . ').' : 'No <img> elements in the HTML.',
    'Alt text describes images to screen-reader users and helps Google understand images.', $noAlt ? 'Add a short alt description to meaningful images, and alt="" to purely decorative ones.' : 'Nothing to do.', 'images');
  // --- social & structured data ---
  $og = []; foreach (['og:title', 'og:description', 'og:image', 'og:url', 'og:type'] as $p) { $v = aud_meta($x, 'property', $p); if ($v && trim($v[0]) !== '') $og[$p] = aud_t($v[0], 150); }
  $miss = array_diff(['og:title', 'og:description', 'og:image', 'og:url'], array_keys($og));
  aud_chk($C, 'open_graph', 'Open Graph tags (link previews)', !$miss ? 'pass' : (count($miss) < 4 ? 'warn' : 'fail'), $og ? 'Found ' . implode(', ', array_keys($og)) . ($miss ? '; missing ' . implode(', ', $miss) . '.' : '.') : 'No Open Graph tags.',
    'WhatsApp, Facebook, LinkedIn and others use these tags to build the preview card when your link is shared. They do not affect Google rankings.', $miss ? 'Add the missing tags (our free meta tag generator can write them).' : 'Nothing to do.', 'og');
  $tc = aud_meta($x, 'name', 'twitter:card'); if (!$tc) $tc = aud_meta($x, 'property', 'twitter:card');
  aud_chk($C, 'twitter_card', 'X / Twitter card', $tc ? 'pass' : 'warn', $tc ? 'twitter:card = ' . aud_t($tc[0], 40) : 'No twitter:card tag (X falls back to Open Graph where possible).', 'Controls how links look on X.', $tc ? 'Nothing to do.' : 'Add <meta name="twitter:card" content="summary_large_image">.', 'twitter');
  $types = []; $bad = 0; $blocks = 0;
  foreach ($q('//script[@type]') as $s) { if (strtolower(trim($s->getAttribute('type'))) !== 'application/ld+json') continue; $blocks++;
    $j = json_decode(trim($s->textContent), true); if (!is_array($j)) { $bad++; continue; }
    $walk = function ($n) use (&$walk, &$types) { if (!is_array($n)) return; if (isset($n['@type'])) foreach ((array) $n['@type'] as $t) if (is_string($t) && count($types) < 30) $types[] = aud_t($t, 40); foreach ($n as $k => $v) if (is_array($v)) $walk($v); };
    $walk($j); }
  $types = array_values(array_unique($types));
  $micro = $q('//*[@itemtype]')->length;
  aud_chk($C, 'structured_data', 'Structured data (JSON-LD)', $bad ? 'fail' : ($blocks ? 'pass' : 'warn'), $blocks ? "$blocks JSON-LD block(s)" . ($bad ? ", $bad with invalid JSON" : ', all valid JSON') . ($types ? '; types: ' . implode(', ', array_slice($types, 0, 12)) : '') . '.' . ($micro ? " Also $micro microdata item(s)." : '') : ($micro ? "No JSON-LD; $micro microdata item(s)." : 'No JSON-LD structured data.'),
    'Structured data can make pages eligible for rich results. It does not guarantee them. We check JSON syntax and types only; use Google’s Rich Results Test for full validation.', $bad ? 'Fix the JSON syntax errors (a single trailing comma breaks the whole block).' : ($blocks ? 'Nothing to do; confirm eligibility in the Rich Results Test.' : 'Add JSON-LD that matches the visible content (our free schema generators can help).'), 'structured');
  $stats = ['title' => $title, 'description' => $mdt, 'h1' => $h1 ? $h1[0][1] : '', 'lang' => $lang, 'html_bytes' => strlen($html), 'wire_bytes' => $page['wire_bytes'], 'scripts' => $scripts, 'inline_scripts' => $inl,
    'stylesheets' => $css, 'images' => $nImg, 'internal_links' => $int, 'external_links' => $ext, 'headings' => count($hs), 'jsonld_types' => $types, 'ttfb_ms' => $ttfb, 'total_ms' => $page['total_ms'],
    'content_encoding' => $enc, 'word_count' => str_word_count(strip_tags(preg_replace('~<(script|style|noscript)[^>]*>.*?</\1>~is', ' ', $html)))];
  return ['checks' => $C, 'stats' => $stats] + aud_score($C);
}
function aud_score(array $checks): array {
  $S = aud_scoring(); $pts = $S['points']; $cats = [];
  foreach ($S['categories'] as $k => $c) $cats[$k] = ['label' => $c['label'], 'weight' => $c['weight'], 'score' => null, 'pass' => 0, 'warn' => 0, 'fail' => 0];
  $num = []; $den = [];
  foreach ($checks as $c) { $k = $c['category']; if (!isset($cats[$k]) || $c['status'] === 'info' || $c['weight'] <= 0) continue;
    $cats[$k][$c['status']]++; $num[$k] = ($num[$k] ?? 0) + $c['weight'] * $pts[$c['status']]; $den[$k] = ($den[$k] ?? 0) + $c['weight']; }
  $on = 0; $ow = 0;
  foreach ($cats as $k => &$c) if (!empty($den[$k])) { $c['score'] = (int) round(100 * $num[$k] / $den[$k]); $on += $c['score'] * $c['weight']; $ow += $c['weight']; }
  unset($c);
  return ['categories' => $cats, 'score' => $ow ? (int) round($on / $ow) : null, 'scoring_version' => $S['version']];
}

// ---------- orchestration ----------
function aud_error_message(string $e): string {
  return ['bad_url' => 'Enter a valid public website address.', 'blocked_redirect' => 'The site redirected to an address we do not fetch (private, non-standard port or invalid).',
    'redirect_loop' => 'The site redirects in a loop.', 'too_many_redirects' => 'The site redirected too many times.', 'timeout' => 'The site took too long to respond.',
    'too_large' => 'The page is larger than our size limit.', 'tls' => 'The site’s HTTPS certificate could not be verified.', 'connect' => 'We could not connect to that site.',
    'dns' => 'That domain could not be found.', 'not_html' => 'That address did not return an HTML page.', 'http_error' => 'The site returned an error page.'][$e] ?? 'The site could not be checked.';
}
function aud_run(string $url): array {
  $page = aud_fetch($url);
  if (!empty($page['error'])) return ['error' => $page['error'], 'message' => $page['message'] ?? aud_error_message($page['error'])];
  $ct = strtolower((string) aud_hdr($page['headers'], 'content-type'));
  if ($ct !== '' && !preg_match('~text/html|application/xhtml\+xml~', $ct)) return ['error' => 'not_html', 'message' => 'That address returned ' . aud_t(explode(';', $ct)[0], 60) . ', not an HTML page.'];
  if ($page['status'] >= 400 && trim($page['body']) === '') return ['error' => 'http_error', 'message' => 'The site answered HTTP ' . $page['status'] . ' with an empty page.'];
  $fp = parse_url($page['url']); $origin = $fp['scheme'] . '://' . $fp['host'] . (isset($fp['port']) ? ':' . $fp['port'] : '');
  $extra = [];
  $rb = aud_fetch($origin . '/robots.txt', 'GET', 524288, 3);
  $extra['robots'] = $rb;
  $smUrl = null; $fromRobots = false;
  if (empty($rb['error']) && $rb['status'] === 200 && preg_match('/^\s*sitemap:\s*(\S+)/im', $rb['body'], $m)) { $smUrl = $m[1]; $fromRobots = true; }
  $smUrl ??= $origin . '/sitemap.xml';
  $sm = aud_fetch($smUrl, 'GET', 65536, 3);
  $found = (empty($sm['error']) || $sm['error'] === 'too_large') && ($sm['status'] ?? 0) === 200 && preg_match('/<(urlset|sitemapindex)\b/i', $sm['body'] ?? '');
  $extra['sitemap'] = ['found' => (bool) $found || ($fromRobots && ($sm['status'] ?? 0) === 200), 'url' => aud_t($sm['url'] ?? $smUrl, 200), 'from_robots' => $fromRobots];
  $fv = aud_fetch($origin . '/favicon.ico', 'HEAD', 1, 2); $extra['favicon'] = $fv;
  $hp = aud_fetch('http://' . $fp['host'] . '/', 'HEAD', 1, 3);
  $last = $hp['url'] ?? (end($hp['hops'])['url'] ?? null);
  $extra['http_probe'] = ['final_https' => empty($hp['error']) && $last && str_starts_with($last, 'https://'),
    'summary' => !empty($hp['error']) ? ($hp['error'] === 'blocked_redirect' ? 'redirect to a blocked address' : 'no answer (' . $hp['error'] . ')') : (count($hp['hops']) ? $hp['hops'][0]['status'] . ' → ' . aud_t($last, 80) : 'HTTP ' . $hp['status'] . ' with no redirect')];
  $a = aud_analyze($page, $extra);
  return $a + ['final_url' => $page['url'], 'fetch' => ['status' => $page['status'], 'hops' => $page['hops'], 'ttfb_ms' => $page['ttfb_ms'], 'total_ms' => $page['total_ms'],
    'content_type' => aud_t($ct, 80), 'requests' => 5 + count($page['hops'])]];
}

// ---------- storage (private _data/storage/audit-tool, 403 publicly) ----------
function aud_dir(string $sub = ''): string { return vs_storage('audit-tool' . ($sub ? '/' . $sub : '')); }
function aud_new_id(): string { return rtrim(strtr(base64_encode(random_bytes(16)), '+/', '-_'), '='); } // 128-bit, 22 chars
function aud_id_ok($id): bool { return is_string($id) && preg_match('/^[A-Za-z0-9_-]{22}$/', $id) === 1; }
function aud_path(string $id): string { return aud_dir('reports') . '/' . $id . '.json'; }
function aud_load(string $id): ?array {
  if (!aud_id_ok($id)) return null; $r = vs_read_json_file(aud_path($id));
  if (!$r || strtotime($r['expires_at'] ?? '0') < time()) return null; return $r;
}
function aud_save(array $r): bool { return vs_write_json_file(aud_path($r['id']), $r); }
// Retention: delete only our own expired report JSON files (pattern-matched ids) and stale counters.
function aud_cleanup(int $days): int {
  $n = 0; $lim = time() - $days * 86400;
  foreach (glob(aud_dir('reports') . '/*.json') ?: [] as $f) if (preg_match('~/[A-Za-z0-9_-]{22}\.json$~', $f) && filemtime($f) < $lim) { @unlink($f) && $n++; }
  foreach (glob(aud_dir() . '/{q,d,c}-*.json', GLOB_BRACE) ?: [] as $f) if (filemtime($f) < time() - 3 * 86400) @unlink($f);
  return $n;
}
function aud_public(array $r): array { // fields safe to show on the share page / API (no IPs, no internals)
  return array_intersect_key($r, array_flip(['schema', 'id', 'url', 'final_url', 'domain', 'created_at', 'expires_at', 'score', 'categories', 'checks', 'stats', 'fetch', 'psi', 'limitations', 'tool_version', 'scoring_version']));
}
const AUD_LIMITS = ['One page only: we fetch the address you entered (plus robots.txt, the sitemap, the favicon and an http:// probe). We do not crawl your site.',
  'Server-side view: we read the HTML your server sends. JavaScript is not executed, so content added by scripts is not seen.',
  'Response time is one measurement from our server (Hostinger, India), not your visitors’ real-world experience.',
  'Scores come from the transparent formula on the audit page. They are not a Google score and do not predict rankings or traffic.'];
