<?php
// On-demand website health checks. Results are stored with a timestamp.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
function a_http_check(string $url): array {
  $t = microtime(true); $ch = curl_init($url);
  curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 12, CURLOPT_CONNECTTIMEOUT => 6, CURLOPT_FOLLOWLOCATION => false, CURLOPT_USERAGENT => 'AIUseFlow-Admin-Health/1.0', CURLOPT_HTTPHEADER => ['Accept: text/html,application/xml,*/*']]);
  $body = curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE); $err = curl_error($ch); curl_close($ch);
  return ['code' => $code, 'ms' => (int) round((microtime(true) - $t) * 1000), 'body' => is_string($body) ? $body : '', 'error' => $err];
}
function a_ssl_expiry(string $host): ?int {
  // Only the certificate's expiry date is read here; chain validity is covered by the HTTPS checks above (curl verifies the chain).
  $ctx = stream_context_create(['ssl' => ['capture_peer_cert' => true, 'SNI_enabled' => true, 'peer_name' => $host, 'verify_peer' => false, 'verify_peer_name' => false]]);
  $s = @stream_socket_client("ssl://$host:443", $en, $es, 8, STREAM_CLIENT_CONNECT, $ctx); if (!$s) return null;
  $p = stream_context_get_params($s); fclose($s); $c = $p['options']['ssl']['peer_certificate'] ?? null; if (!$c) return null;
  $i = openssl_x509_parse($c); return isset($i['validTo_time_t']) ? (int) $i['validTo_time_t'] : null;
}
function a_health_targets(): array {
  $cfg = (array) a_cfg('HEALTH_URLS', []); if ($cfg) return $cfg;
  return [['Live home', 'https://aiuseflow.com/'], ['Live blog', 'https://aiuseflow.com/blog/'], ['Live tools directory', 'https://aiuseflow.com/directory/'], ['Live robots.txt', 'https://aiuseflow.com/robots.txt'],
    ['Live sitemap.xml', 'https://aiuseflow.com/sitemap.xml'], ['Staging home', 'https://preview.aiuseflow.com/'], ['Staging blog', 'https://preview.aiuseflow.com/blog/']];
}
function a_health_run(?array $u): array {
  $t0 = microtime(true); $res = []; $passed = 0;
  foreach (a_health_targets() as [$name, $url]) {
    $r = a_http_check($url); $ok = $r['code'] >= 200 && $r['code'] < 400; $note = $r['error'] !== '' ? $r['error'] : '';
    if ($ok && str_ends_with($url, '.xml')) { $n = substr_count($r['body'], '<loc>'); $isIdx = str_contains($r['body'], '<sitemapindex'); $note = $isIdx ? "sitemap index with $n child sitemaps" : "$n URLs"; if ($n === 0) $ok = false; }
    if ($r['code'] === 403) $note = 'HTTP 403 (may be the host bot check blocking server-side requests)';
    $res[] = ['name' => $name, 'url' => $url, 'ok' => $ok, 'code' => $r['code'], 'ms' => $r['ms'], 'note' => $note]; if ($ok) $passed++;
  }
  foreach (['aiuseflow.com', 'preview.aiuseflow.com'] as $h) { $e = a_ssl_expiry($h); $days = $e ? (int) floor(($e - time()) / 86400) : null; $ok = $days !== null && $days > 14;
    $res[] = ['name' => "SSL certificate ($h)", 'url' => "https://$h/", 'ok' => $ok, 'code' => null, 'ms' => null, 'note' => $e ? ('expires ' . gmdate('Y-m-d', $e) . " UTC ($days days)") : 'could not read certificate']; if ($ok) $passed++; }
  $ms = (int) round((microtime(true) - $t0) * 1000); $total = count($res);
  a_q('INSERT INTO health_runs(ts,user_id,passed,total,ms,results) VALUES(?,?,?,?,?,?)', [a_now(), $u['id'] ?? null, $passed, $total, $ms, json_encode($res, JSON_UNESCAPED_SLASHES)]);
  a_q('DELETE FROM health_runs WHERE id NOT IN (SELECT id FROM health_runs ORDER BY id DESC LIMIT 50)');
  return ['ts' => a_now(), 'passed' => $passed, 'total' => $total, 'ms' => $ms, 'results' => $res];
}
function a_health_last(): ?array { $h = a_q('SELECT * FROM health_runs ORDER BY id DESC LIMIT 1')->fetch(); if (!$h) return null; return ['ts' => (int) $h['ts'], 'passed' => (int) $h['passed'], 'total' => (int) $h['total'], 'ms' => (int) $h['ms'], 'results' => json_decode($h['results'], true)]; }
