<?php
// Free visitor-country lookup for the EEA cookie banner (/consent.js). No paid geo API, no IP stored or logged.
// Order: server/CDN country headers (Hostinger GeoIP via "GeoIPEnable On" in .htaccess, Cloudflare CF-IPCountry, other CDNs).
// ?cc=XX override is honoured ONLY when the private config has STAGING=true (preview.aiuseflow.com / local php -S).
// Response: {"cc":"DE"|null,"eea":true|false|null,"src":"..."}; eea=null means unknown, the client then falls back to the browser timezone.
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: private, no-store, max-age=0');
header('X-Robots-Tag: noindex, nofollow');
header('X-Content-Type-Options: nosniff');
// EU-27 (+ EU outermost regions with their own ISO codes) + EEA (IS, LI, NO) + UK + Switzerland
const GEO_EEA = ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE',
  'GF','GP','MQ','RE','YT','MF','IS','LI','NO','GB','CH'];
function geo_staging(): bool {
  $pub = dirname(__DIR__);
  foreach ([getenv('VS_PRIVATE_DIR') ?: '', dirname($pub) . '/private', $pub . '/_data', $pub . '/_private'] as $d) {
    if ($d !== '' && is_file($d . '/config.php')) { $c = @include $d . '/config.php'; return is_array($c) && !empty($c['STAGING']); }
  }
  return false;
}
function geo_out(?string $cc, string $src): void {
  $eea = $cc === null ? null : ($cc === 'EU' ? true : in_array($cc, GEO_EEA, true));
  echo json_encode(['cc' => $cc, 'eea' => $eea, 'src' => $src], JSON_UNESCAPED_SLASHES); exit;
}
$norm = static function ($v): ?string {
  $v = strtoupper(trim((string) $v));
  return (preg_match('/^[A-Z]{2}$/', $v) && !in_array($v, ['XX', 'ZZ', 'T1', 'A1', 'A2', 'AP', 'O1'], true)) ? $v : null;
};
if (isset($_GET['cc']) && geo_staging()) { $o = $norm($_GET['cc']); if ($o !== null) geo_out($o, 'override'); }
foreach (['GEOIP_COUNTRY_CODE' => 'hostinger-geoip', 'REDIRECT_GEOIP_COUNTRY_CODE' => 'hostinger-geoip', 'HTTP_CF_IPCOUNTRY' => 'cf-ipcountry',
          'HTTP_X_COUNTRY_CODE' => 'x-country-code', 'HTTP_CLOUDFRONT_VIEWER_COUNTRY' => 'cloudfront', 'HTTP_X_GEO_COUNTRY' => 'x-geo-country'] as $k => $src) {
  $v = $_SERVER[$k] ?? getenv($k);
  if ($v !== false && $v !== null && ($cc = $norm($v)) !== null) geo_out($cc, $src);
}
geo_out(null, 'none');
