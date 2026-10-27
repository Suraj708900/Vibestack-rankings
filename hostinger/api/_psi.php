<?php
// Shared Google PageSpeed Insights call (scan.php and audit.php). Key only from private config; never echoed.
if (!defined('VS_API')) { http_response_code(404); exit; }
function psi_enabled(): bool { $c = ac_cfg(); return (bool) $c['scan_enabled'] && ac_key_ok((string) $c['psi_key']) && ac_base_ok((string) $c['psi_base_url']); }
// Returns ['out'=>normalized result,'http'=>int,'ms'=>int] or ['error'=>code,'http'=>int,'ms'=>int]. Values are exactly what the API returned.
function psi_call(string $url, string $strategy): array {
  $cfg = ac_cfg();
  $q = http_build_query(['url' => $url, 'strategy' => $strategy, 'key' => $cfg['psi_key']]);
  foreach (['performance', 'accessibility', 'best-practices', 'seo'] as $cat) $q .= '&category=' . rawurlencode(strtoupper(str_replace('-', '_', $cat)));
  $psi = (string) $cfg['psi_base_url'];
  $t0 = microtime(true);
  $ch = curl_init($psi . '?' . $q);
  curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => false, CURLOPT_PROTOCOLS => str_starts_with($psi, 'https://') ? CURLPROTO_HTTPS : CURLPROTO_HTTP,
    CURLOPT_TIMEOUT => ac_int('scan_timeout_seconds', 10, 120), CURLOPT_CONNECTTIMEOUT => 8, CURLOPT_MAXFILESIZE => 20971520, CURLOPT_HTTPHEADER => ['Accept: application/json']]);
  $raw = curl_exec($ch); $http = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE); $cerr = curl_errno($ch); curl_close($ch);
  $ms = (int) ((microtime(true) - $t0) * 1000);
  $j = is_string($raw) ? json_decode($raw, true) : null;
  if ($cerr || $http !== 200 || !is_array($j) || !isset($j['lighthouseResult'])) return ['error' => $cerr === CURLE_OPERATION_TIMEDOUT ? 'timeout' : 'psi_' . $http, 'http' => $http, 'ms' => $ms];
  $lr = $j['lighthouseResult'];
  $final = (string) ($lr['finalDisplayedUrl'] ?? $lr['finalUrl'] ?? $url);
  $score = function ($k) use ($lr) { $s = $lr['categories'][$k]['score'] ?? null; return is_numeric($s) ? (int) round($s * 100) : null; };
  $metric = function ($k) use ($lr) { $a = $lr['audits'][$k] ?? null; return is_array($a) && isset($a['displayValue']) ? (string) $a['displayValue'] : null; };
  $out = ['ok' => true, 'source' => 'Google PageSpeed Insights API', 'url' => $url, 'final_url' => $final, 'strategy' => $strategy,
    'fetch_time' => (string) ($lr['fetchTime'] ?? ''), 'lighthouse_version' => (string) ($lr['lighthouseVersion'] ?? ''),
    'scores' => ['performance' => $score('performance'), 'accessibility' => $score('accessibility'), 'best_practices' => $score('best-practices'), 'seo' => $score('seo')],
    'lab' => ['lcp' => $metric('largest-contentful-paint'), 'cls' => $metric('cumulative-layout-shift'), 'tbt' => $metric('total-blocking-time'), 'fcp' => $metric('first-contentful-paint'), 'si' => $metric('speed-index')],
    'field_category' => isset($j['loadingExperience']['overall_category']) ? (string) $j['loadingExperience']['overall_category'] : null,
    'report_url' => 'https://pagespeed.web.dev/analysis?url=' . rawurlencode($url)];
  return ['out' => $out, 'http' => $http, 'ms' => $ms];
}
