<?php
// Google Identity Services ID-token verification (RS256 against Google's JWKS). Disabled until GOOGLE_CLIENT_ID is set in the admin config.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
function a_der_len(int $l): string { if ($l < 128) return chr($l); $s = ltrim(pack('N', $l), "\0"); return chr(0x80 | strlen($s)) . $s; }
function a_der_int(string $b): string { $b = ltrim($b, "\0"); if ($b === '' || ord($b[0]) > 127) $b = "\0" . $b; return "\x02" . a_der_len(strlen($b)) . $b; }
function a_jwk_pem(string $n, string $e): ?string {
  $n = a_b64u_dec($n); $e = a_b64u_dec($e); if (!$n || !$e) return null;
  $ints = a_der_int($n) . a_der_int($e); $seq = "\x30" . a_der_len(strlen($ints)) . $ints;
  $bit = "\x03" . a_der_len(strlen($seq) + 1) . "\0" . $seq; $alg = "\x30\x0d\x06\x09\x2a\x86\x48\x86\xf7\x0d\x01\x01\x01\x05\x00";
  $spki = "\x30" . a_der_len(strlen($alg . $bit)) . $alg . $bit;
  return "-----BEGIN PUBLIC KEY-----\n" . chunk_split(base64_encode($spki), 64, "\n") . "-----END PUBLIC KEY-----\n";
}
function a_google_jwks(): array {
  $test = getenv('AIUF_TEST_JWKS'); if ($test && getenv('AIUF_TEST') === '1') return json_decode((string) file_get_contents($test), true)['keys'] ?? [];
  $f = a_data_dir() . '/google-jwks.json';
  if (is_file($f) && filemtime($f) > time() - 21600) { $j = json_decode((string) file_get_contents($f), true); if (!empty($j['keys'])) return $j['keys']; }
  $ch = curl_init('https://www.googleapis.com/oauth2/v3/certs'); curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10]);
  $s = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
  $j = ($code === 200 && is_string($s)) ? json_decode($s, true) : null;
  if (!empty($j['keys'])) { @file_put_contents($f, $s, LOCK_EX); @chmod($f, 0600); return $j['keys']; }
  return [];
}
// Returns verified claims or null.
function a_google_verify(string $jwt, string $clientId, array $keys, int $now): ?array {
  $p = explode('.', $jwt); if (count($p) !== 3) return null;
  $h = json_decode((string) a_b64u_dec($p[0]), true); $c = json_decode((string) a_b64u_dec($p[1]), true); $sig = a_b64u_dec($p[2]);
  if (!is_array($h) || !is_array($c) || !$sig || ($h['alg'] ?? '') !== 'RS256') return null;
  $pem = null; foreach ($keys as $k) if (($k['kid'] ?? '') === ($h['kid'] ?? null) && ($k['kty'] ?? '') === 'RSA') $pem = a_jwk_pem((string) $k['n'], (string) $k['e']);
  if (!$pem || openssl_verify($p[0] . '.' . $p[1], $sig, $pem, OPENSSL_ALGO_SHA256) !== 1) return null;
  if (!in_array($c['iss'] ?? '', ['accounts.google.com', 'https://accounts.google.com'], true)) return null;
  if (($c['aud'] ?? '') !== $clientId) return null;
  if ((int) ($c['exp'] ?? 0) < $now - 60 || (int) ($c['iat'] ?? 0) > $now + 300) return null;
  if (($c['email_verified'] ?? false) !== true && ($c['email_verified'] ?? '') !== 'true') return null;
  if (empty($c['sub']) || empty($c['email'])) return null;
  return $c;
}
