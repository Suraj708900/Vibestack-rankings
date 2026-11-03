<?php
// RFC 6238 TOTP (SHA-1, 6 digits, 30 s) and RFC 4648 base32. No external service.
declare(strict_types=1);
if (!defined('AIUF_ADMIN')) { http_response_code(404); exit; }
function a_b32_enc(string $bin): string {
  $al = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'; $bits = ''; foreach (str_split($bin) as $c) $bits .= str_pad(decbin(ord($c)), 8, '0', STR_PAD_LEFT);
  $out = ''; foreach (str_split($bits, 5) as $ch) $out .= $al[bindec(str_pad($ch, 5, '0'))]; return $out;
}
function a_b32_dec(string $s): string {
  $al = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'; $s = strtoupper(preg_replace('/[\s=-]/', '', $s)); $bits = '';
  foreach (str_split($s) as $c) { $i = strpos($al, $c); if ($i === false) return ''; $bits .= str_pad(decbin($i), 5, '0', STR_PAD_LEFT); }
  $out = ''; foreach (str_split($bits, 8) as $b) if (strlen($b) === 8) $out .= chr(bindec($b)); return $out;
}
function a_hotp(string $key, int $counter, int $digits = 6): string {
  $h = hash_hmac('sha1', pack('J', $counter), $key, true); $o = ord($h[19]) & 0x0f;
  $v = (unpack('N', substr($h, $o, 4))[1] & 0x7fffffff) % (10 ** $digits); return str_pad((string) $v, $digits, '0', STR_PAD_LEFT);
}
// Returns the matched time-step (for replay protection) or null. Window: +-1 step.
function a_totp_check(string $secretB32, string $code, int $lastUsed, ?int $now = null): ?int {
  $code = preg_replace('/\D/', '', $code); if (strlen($code) !== 6) return null;
  $key = a_b32_dec($secretB32); if ($key === '') return null;
  $t = intdiv($now ?? time(), 30);
  foreach ([0, -1, 1] as $d) { $c = $t + $d; if ($c > $lastUsed && hash_equals(a_hotp($key, $c), $code)) return $c; }
  return null;
}
function a_totp_uri(string $secretB32, string $email): string {
  return 'otpauth://totp/' . rawurlencode('AIUseFlow Admin:' . $email) . '?secret=' . $secretB32 . '&issuer=' . rawurlencode('AIUseFlow Admin') . '&algorithm=SHA1&digits=6&period=30';
}
