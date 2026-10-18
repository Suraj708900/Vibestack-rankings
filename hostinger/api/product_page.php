<?php
// Serves /product/<slug>.html (rewrite in the preview .htaccess): the static page from the build, with aggregateRating + review added to its
// Product JSON-LD ONLY when real verified-buyer star ratings exist (api/product.php). With no ratings the page is served unchanged.
define('PE_LIB_ONLY', 1);
require __DIR__ . '/product.php';
$slug = strtolower((string) ($_GET['slug'] ?? ''));
$f = vs_public_dir() . '/product/' . $slug . '.html';
if (!preg_match('/^[a-z0-9-]{1,80}$/', $slug) || !is_file($f)) { http_response_code(404); header('Content-Type: text/html; charset=utf-8'); readfile(vs_public_dir() . '/404.html'); exit; }
$html = (string) file_get_contents($f);
header('Content-Type: text/html; charset=utf-8'); header('Cache-Control: no-cache, must-revalidate');
try {
  $rv = array_values(array_filter(pe_reviews(pe_db(), $slug), fn($r) => $r['verified'] && $r['stars']));
  if ($rv && preg_match('#<script type="application/ld\+json" id="p-ld">(.*?)</script>#s', $html, $mm)) {
    $ld = json_decode($mm[1], true);
    if (is_array($ld) && ($ld['@type'] ?? '') === 'Product') {
      $rt = pe_rating($rv);
      $ld['aggregateRating'] = ['@type' => 'AggregateRating', 'ratingValue' => $rt['avg'], 'reviewCount' => $rt['count'], 'bestRating' => 5, 'worstRating' => 1];
      $ld['review'] = array_map(fn($r) => ['@type' => 'Review', 'author' => ['@type' => 'Person', 'name' => $r['name']], 'datePublished' => substr($r['ts'], 0, 10),
        'reviewBody' => mb_substr($r['body'], 0, 500), 'reviewRating' => ['@type' => 'Rating', 'ratingValue' => $r['stars'], 'bestRating' => 5, 'worstRating' => 1]], array_slice($rv, 0, 10));
      $js = json_encode($ld, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_HEX_TAG | JSON_HEX_AMP);
      $html = str_replace($mm[0], '<script type="application/ld+json" id="p-ld">' . $js . '</script>', $html);
    }
  }
} catch (Throwable $e) { error_log('product_page: ' . $e->getMessage()); }
echo $html;
