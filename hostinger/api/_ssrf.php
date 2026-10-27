<?php
// Shared SSRF guard: URL validation + public-IP checks. Used by scan.php (PSI) and audit.php (own safe fetcher).
if (!defined('VS_API')) { http_response_code(404); exit; }
// ---- SSRF validation ----
function scan_ip_public(string $ip): bool {
  $bin = @inet_pton($ip); if ($bin === false) return false;
  if (strlen($bin) === 16) {
    if (substr($bin, 0, 12) === str_repeat("\0", 10) . "\xff\xff") return scan_ip_public(inet_ntop(substr($bin, 12)));   // ::ffff:a.b.c.d
    if (substr($bin, 0, 12) === "\x00\x64\xff\x9b" . str_repeat("\0", 8)) return scan_ip_public(inet_ntop(substr($bin, 12))); // 64:ff9b::/96 NAT64
    if (substr($bin, 0, 2) === "\x20\x02") return scan_ip_public(inet_ntop(substr($bin, 2, 4)));                            // 6to4 2002::/16
    $blocked6 = ['::/128', '::1/128', 'fc00::/7', 'fe80::/10', 'fec0::/10', 'ff00::/8', '2001:db8::/32', '2001::/32', '100::/64', '64:ff9b:1::/48', '::/96'];
    foreach ($blocked6 as $n) if (scan_in_cidr($bin, $n)) return false;
    return (bool) filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV6 | FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE);
  }
  $blocked4 = ['0.0.0.0/8', '10.0.0.0/8', '100.64.0.0/10', '127.0.0.0/8', '169.254.0.0/16', '172.16.0.0/12', '192.0.0.0/24', '192.0.2.0/24', '192.88.99.0/24',
    '192.168.0.0/16', '198.18.0.0/15', '198.51.100.0/24', '203.0.113.0/24', '224.0.0.0/4', '240.0.0.0/4', '255.255.255.255/32'];
  foreach ($blocked4 as $n) if (scan_in_cidr($bin, $n)) return false;
  return (bool) filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV4 | FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE);
}
function scan_in_cidr(string $bin, string $cidr): bool {
  [$net, $len] = explode('/', $cidr); $nb = inet_pton($net); if ($nb === false || strlen($nb) !== strlen($bin)) return false;
  $len = (int) $len; $bytes = intdiv($len, 8); $bits = $len % 8;
  if (substr($bin, 0, $bytes) !== substr($nb, 0, $bytes)) return false;
  if ($bits === 0) return true;
  $m = (0xff << (8 - $bits)) & 0xff; return (ord($bin[$bytes]) & $m) === (ord($nb[$bytes]) & $m);
}
// Returns ['url'=>normalized] or an error string. $dns=true resolves A/AAAA and requires every answer to be public.
function scan_validate_url($u, bool $dns) {
  if (!is_string($u) || ($u = trim($u)) === '' || strlen($u) > 2048 || preg_match('/[\s\x00-\x1f\\\\]/', $u)) return 'Enter a valid website address.';
  if (!preg_match('~^https?://~i', $u)) $u = 'https://' . $u;
  $p = parse_url($u);
  if (!$p || empty($p['host'])) return 'Enter a valid website address.';
  $scheme = strtolower($p['scheme'] ?? ''); if (!in_array($scheme, ['http', 'https'], true)) return 'Only http and https addresses are allowed.';
  if (isset($p['user']) || isset($p['pass'])) return 'Addresses with a username or password are not allowed.';
  if (isset($p['port']) && !in_array((int) $p['port'], [80, 443], true)) return 'Only standard web ports (80, 443) are allowed.';
  $host = strtolower(rtrim($p['host'], '.'));
  if (str_starts_with($host, '[')) $host = trim($host, '[]');
  if (preg_match('/[^\x20-\x7e]/', $host)) { if (!function_exists('idn_to_ascii') || !($host = idn_to_ascii($host, IDNA_DEFAULT, INTL_IDNA_VARIANT_UTS46))) return 'Enter a valid website address.'; }
  if (filter_var($host, FILTER_VALIDATE_IP)) return 'Please enter a domain name, not an IP address.';
  if (preg_match('/^[0-9.]+$|^0x|^[0-9]+$/i', $host)) return 'Please enter a domain name, not an IP address.';
  if (!preg_match('/^(?=.{1,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,62}$/', $host)) return 'Enter a valid website address.';
  if (preg_match('/(^|\.)(localhost|local|localdomain|internal|intranet|lan|home|corp|home\.arpa|test|invalid|example|onion)$/', $host)) return 'That address is not a public website.';
  if ($dns) {
    $ips = [];
    // Test-only resolver stub: honoured solely by PHP's built-in dev server (never on LiteSpeed/production).
    $stub = PHP_SAPI === 'cli-server' ? json_decode((string) getenv('SCAN_TEST_DNS'), true) : null;
    if (is_array($stub) && isset($stub[$host])) $ips = (array) $stub[$host];
    else foreach ((@dns_get_record($host, DNS_A) ?: []) as $r) if (isset($r['ip'])) $ips[] = $r['ip'];
    if (!is_array($stub) || !isset($stub[$host])) foreach ((@dns_get_record($host, DNS_AAAA) ?: []) as $r) if (isset($r['ipv6'])) $ips[] = $r['ipv6'];
    if (!$ips) { $g = @gethostbynamel($host); if ($g) $ips = $g; }
    if (!$ips) return 'That domain could not be found.';
    foreach ($ips as $ip) if (!scan_ip_public($ip)) return 'That address is not a public website.';
  }
  $path = $p['path'] ?? '/'; if ($path === '') $path = '/'; $qs = isset($p['query']) ? '?' . $p['query'] : '';
  $port = isset($p['port']) ? (int) $p['port'] : ($scheme === 'https' ? 443 : 80);
  $def = ($scheme === 'https' && $port === 443) || ($scheme === 'http' && $port === 80);
  return ['url' => $scheme . '://' . $host . ($def ? '' : ':' . $port) . $path . $qs, 'scheme' => $scheme, 'host' => $host, 'port' => $port, 'ips' => $ips ?? []];
}
