<?php
// DEV ONLY: emulates the .htaccess rewrites for `php -S 127.0.0.1:8080 -t public_html router.php`. Not deployed.
$root = $_SERVER['DOCUMENT_ROOT']; $uri = rawurldecode(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH));
if (preg_match('#(^|/)\.|^/(_data|_private|private|storage|products)(/|$)|^/api/_|\.(py|md|sqlite)$#', $uri)) { http_response_code(403); readfile("$root/404.html"); return true; }
if ($uri === '/category.html' && preg_match('/^[a-z0-9-]+$/', $_GET['c'] ?? '')) { header('Location: /category/' . $_GET['c'] . '.html', true, 301); return true; }
$run = function ($f, $q = []) use ($root) { $_GET = $q + $_GET; chdir("$root/api"); require "$root/api/$f.php"; return true; };
if (preg_match('#^/report/([A-Za-z0-9_-]{22})/card\.(png|svg)$#', $uri, $m)) return $run('card', ['id' => $m[1], 'fmt' => $m[2]]);
if (preg_match('#^/report/([^/]*)/?$#', $uri, $m)) return $run('report', ['id' => $m[1]]);
if (preg_match('#^/go/([^/]+)/?$#', $uri, $m)) return $run('go', ['slug' => $m[1]]);
if (preg_match('#^/api/auth/([a-z]+)/?$#', $uri, $m)) return $run('auth', ['action' => $m[1]]);
if (preg_match('#^/product/([a-z0-9-]+)\.html$#', $uri, $m)) return $run('product_page', ['slug' => $m[1]]);
if (preg_match('#^/api/(subscribe|track|stats|auth|account|interest|order|admin|download|chat|community|submit|moderate|contact|product|ai)/?$#', $uri, $m)) return $run($m[1]);
if ($uri === '/deals') { readfile("$root/deals/index.html"); return true; }
if (is_file($root . $uri)) return false;
if (is_dir($root . $uri) && is_file($root . rtrim($uri, '/') . '/index.html')) return false;
$h = $root . rtrim($uri, '/') . '.html'; if ($uri !== '/' && is_file($h)) { header('Content-Type: text/html; charset=utf-8'); readfile($h); return true; }
http_response_code(404); header('Content-Type: text/html; charset=utf-8'); readfile("$root/404.html"); return true;
