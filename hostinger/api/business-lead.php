<?php
// POST /api/business-lead.php
// Homepage "AI Solutions for Business" lead form.
// 1) spam checks (honeypot, optional timing, per-IP rate limits)
// 2) append to ~/aiuseflow-leads/business-leads.csv (outside public_html) FIRST
// 3) notify the site owner only — never auto-reply to the lead.
// A lead is never lost if mail fails: the CSV row is already saved.
require __DIR__ . '/_boot.php';
require __DIR__ . '/_mail.php';

const BIZ_LEAD_TO = 'kamdevsuraj03@gmail.com';
const BIZ_LEAD_SOURCE = 'homepage-ai-solutions';

function biz_leads_dir(): string {
  $home = getenv('HOME') ?: '/home/u788467405';
  $d = rtrim($home, '/') . '/aiuseflow-leads';
  if (!is_dir($d)) @mkdir($d, 0700, true);
  if (is_dir($d) && is_writable($d)) return $d;
  $fallback = vs_storage() . '/aiuseflow-leads';
  if (!is_dir($fallback)) @mkdir($fallback, 0700, true);
  return $fallback;
}

function biz_leads_file(): string {
  return biz_leads_dir() . '/business-leads.csv';
}

function biz_one(array $b, string $k, int $n): string {
  return mb_substr(trim(str_replace(["\r", "\n", "\0"], ' ', (string) ($b[$k] ?? ''))), 0, $n);
}

function biz_wants_json(): bool {
  $x = (string) ($_SERVER['HTTP_X_REQUESTED_WITH'] ?? '');
  $a = (string) ($_SERVER['HTTP_ACCEPT'] ?? '');
  $ct = (string) ($_SERVER['CONTENT_TYPE'] ?? $_SERVER['HTTP_CONTENT_TYPE'] ?? '');
  if (stripos($x, 'xmlhttprequest') !== false) return true;
  if (stripos($ct, 'application/json') !== false) return true;
  if (stripos($a, 'application/json') !== false && stripos($a, 'text/html') === false) return true;
  return false;
}

function biz_fake_ok(): void {
  if (biz_wants_json()) vs_send_json(200, ['ok' => true]);
  header('Cache-Control: no-store');
  header('Location: /?lead=sent#ai-solutions-business');
  exit;
}

function biz_done(int $code, array $obj): void {
  if (biz_wants_json()) vs_send_json($code, $obj);
  if ($code >= 200 && $code < 300 && !empty($obj['ok'])) {
    header('Cache-Control: no-store');
    header('Location: /?lead=sent#ai-solutions-business');
    exit;
  }
  $err = htmlspecialchars((string) ($obj['error'] ?? 'Something went wrong. Please try again.'), ENT_QUOTES, 'UTF-8');
  header('Cache-Control: no-store');
  header('Content-Type: text/html; charset=utf-8');
  http_response_code($code);
  echo '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AIUseFlow</title></head><body>';
  echo '<p>' . $err . '</p><p><a href="/#ai-solutions-business">Back to AIUseFlow</a></p></body></html>';
  exit;
}

function biz_set_mailed(string $file, string $id, int $mailed): void {
  if (!is_file($file) || !is_readable($file) || !is_writable($file)) return;
  $raw = file_get_contents($file);
  if ($raw === false || $raw === '') return;
  $lines = preg_split("/\r\n|\n|\r/", $raw);
  if (!$lines) return;
  $out = [];
  $changed = false;
  foreach ($lines as $i => $line) {
    if ($line === '' && $i === count($lines) - 1) continue;
    if ($i === 0 || $changed) { $out[] = $line; continue; }
    $cols = str_getcsv($line);
    if (($cols[0] ?? '') === $id) {
      // id,ts_utc,ts_ist,name,email,phone,message,source,mailed,ip_hash,ua
      while (count($cols) < 11) $cols[] = '';
      $cols[8] = (string) $mailed;
      $fp = fopen('php://temp', 'r+');
      fputcsv($fp, $cols);
      rewind($fp);
      $out[] = rtrim((string) stream_get_contents($fp), "\r\n");
      fclose($fp);
      $changed = true;
    } else {
      $out[] = $line;
    }
  }
  if (!$changed) return;
  $tmp = $file . '.tmp.' . bin2hex(random_bytes(4));
  $data = implode("\n", $out);
  if ($data !== '' && substr($data, -1) !== "\n") $data .= "\n";
  if (@file_put_contents($tmp, $data, LOCK_EX) === false) { @unlink($tmp); return; }
  @chmod($tmp, 0600);
  if (!@rename($tmp, $file)) @unlink($tmp);
}

if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);

$b = vs_body();
if (trim((string) ($b['website'] ?? '')) !== '') biz_fake_ok();

$elapsed = array_key_exists('elapsed', $b) && $b['elapsed'] !== '' && $b['elapsed'] !== null ? (int) $b['elapsed'] : -1;
if ($elapsed >= 0 && ($elapsed < 800 || $elapsed > 6 * 3600 * 1000)) biz_fake_ok();
if (vs_is_bot()) biz_fake_ok();
if (vs_rate_limited('bizlead', 5, 3600) || vs_rate_limited('bizlead-day', 12, 86400)) {
  biz_done(429, ['error' => 'Too many messages. Please try again later.']);
}

$name = biz_one($b, 'name', 80);
$email_raw = biz_one($b, 'email', 254);
$email = $email_raw !== '' ? vs_norm_email($email_raw) : '';
$phone = biz_one($b, 'phone', 30);
$phone = trim(preg_replace('/[^0-9+()\-\s]/', '', $phone) ?? '');
$phone = trim(preg_replace('/\s+/', ' ', $phone) ?? '');
$msg = trim(str_replace("\0", '', (string) ($b['message'] ?? '')));
$msg = mb_substr(preg_replace("/\r\n?/", "\n", $msg), 0, 2000);
$source = biz_one($b, 'source', 80);
if ($source === '') $source = BIZ_LEAD_SOURCE;

$digits = preg_replace('/\D/', '', $phone) ?? '';
$phone_ok = $phone !== '' && strlen($digits) >= 7 && strlen($digits) <= 15 && mb_strlen($phone) <= 30;
$email_ok = $email !== '' && vs_valid_email($email);

if ($name === '' || (!$email_ok && !$phone_ok)) {
  biz_done(400, ['error' => 'Please add your name and a valid email or phone number.']);
}
if ($email !== '' && !$email_ok) {
  biz_done(400, ['error' => 'Please add a valid email, or leave it blank and use a phone number.']);
}
if (preg_match_all('#https?://#i', $msg) > 3) biz_fake_ok();

$id = 'B' . gmdate('ymdHis') . strtoupper(bin2hex(random_bytes(3)));
$iph = hash_hmac('sha256', vs_ip(), (string) vs_cfg('AUTH_SECRET', 'aiuseflow'));
$ua = mb_substr((string) ($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 200);
$ts = time();
$ist = (new DateTimeImmutable('@' . $ts))->setTimezone(new DateTimeZone('Asia/Kolkata'))->format('Y-m-d H:i:s T');
$utc = gmdate('Y-m-d H:i:s') . ' UTC';

$dir = biz_leads_dir();
$file = $dir . '/business-leads.csv';
if (!is_dir($dir) && !@mkdir($dir, 0700, true) && !is_dir($dir)) vs_fail500('business lead dir');
$need_header = !is_file($file) || filesize($file) === 0;
$fh = @fopen($file, 'cb');
if (!$fh) vs_fail500('business lead store');
flock($fh, LOCK_EX);
fseek($fh, 0, SEEK_END);
if ($need_header && ftell($fh) === 0) fputcsv($fh, ['id', 'ts_utc', 'ts_ist', 'name', 'email', 'phone', 'message', 'source', 'mailed', 'ip_hash', 'ua']);
fputcsv($fh, [$id, $utc, $ist, $name, $email, $phone, $msg, $source, '0', $iph, $ua]);
flock($fh, LOCK_UN);
fclose($fh);
@chmod($file, 0600);
@chmod($dir, 0700);

$mailed = 0;
$mail_via = '';
$to = BIZ_LEAD_TO;
$from_cfg = trim((string) vs_cfg('MAIL_FROM', 'AIUseFlow <noreply@aiuseflow.com>'));
if ($from_cfg === '') $from_cfg = 'AIUseFlow <noreply@aiuseflow.com>';
$subject = mb_substr(trim(str_replace(["\r", "\n"], ' ', 'New AI solutions lead — ' . $name)), 0, 180);
$paras = [
  'A new lead is interested in AI solutions for business.',
  'Name: ' . $name,
  'Email: ' . ($email_ok ? $email : '(not given)'),
  'Phone: ' . ($phone_ok ? $phone : '(not given)'),
  'Message: ' . ($msg !== '' ? $msg : '(none)'),
  'Time (IST): ' . $ist,
  'Source: ' . $source,
  'Reference ID: ' . $id,
];
$text = "A new lead is interested in AI solutions for business.\n\n"
  . "Name: $name\n"
  . "Email: " . ($email_ok ? $email : '(not given)') . "\n"
  . "Phone: " . ($phone_ok ? $phone : '(not given)') . "\n"
  . "Message: " . ($msg !== '' ? $msg : '(none)') . "\n"
  . "Time (IST): $ist\n"
  . "Source: $source\n"
  . "Reference ID: $id\n";

// Prefer the site's Resend mailer for this owner-only notice. MAIL_KINDS on live
// would skip vs_send_mail() for a new kind, so this path talks to Resend directly
// and only ever sends to BIZ_LEAD_TO. Fall back to PHP mail() if Resend fails.
if (vs_mail_enabled() && vs_valid_email($to)) {
  $payload = [
    'from' => $from_cfg,
    'to' => [$to],
    'subject' => $subject,
    'text' => $text,
  ];
  if (function_exists('vs_mail_html')) $payload['html'] = vs_mail_html('New AI solutions lead', $paras);
  if ($email_ok) $payload['reply_to'] = [$email];
  $payload['tags'] = [['name' => 'kind', 'value' => 'business-lead']];
  $hdrs = [
    'Authorization: Bearer ' . (string) vs_cfg('RESEND_API_KEY'),
    'Content-Type: application/json',
    'User-Agent: aiuseflow-php/1',
    'Idempotency-Key: business-lead:' . $id,
  ];
  $ch = curl_init('https://api.resend.com/emails');
  curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 15,
    CURLOPT_CONNECTTIMEOUT => 8,
    CURLOPT_HTTPHEADER => $hdrs,
    CURLOPT_POSTFIELDS => json_encode($payload, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE),
  ]);
  $r = curl_exec($ch);
  $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
  curl_close($ch);
  $j = is_string($r) ? json_decode($r, true) : null;
  $ok = $code >= 200 && $code < 300 && is_array($j) && !empty($j['id']);
  if (function_exists('vs_mail_log')) {
    vs_mail_log(['kind' => 'business-lead', 'to' => $to, 'ok' => $ok, 'id' => $ok ? (string) $j['id'] : null, 'code' => $code] + ($ok ? [] : ['error' => mb_substr((string) ($j['message'] ?? $r), 0, 300)]));
  }
  if ($ok) { $mailed = 1; $mail_via = 'resend'; }
}

if (!$mailed && function_exists('mail') && vs_valid_email($to)) {
  $from_addr = function_exists('vs_mail_addr') ? vs_mail_addr($from_cfg) : '';
  if ($from_addr === '' || !vs_valid_email($from_addr)) $from_addr = 'noreply@aiuseflow.com';
  $subj = '=?UTF-8?B?' . base64_encode($subject) . '?=';
  $headers = [
    'From: AIUseFlow <' . $from_addr . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-AIUseFlow-ID: ' . $id,
  ];
  if ($email_ok) $headers[] = 'Reply-To: ' . $email;
  try {
    $mailed = @mail($to, $subj, $text, implode("\r\n", $headers), '-f' . $from_addr) ? 1 : 0;
  } catch (Throwable $e) {
    $mailed = 0;
  }
  if ($mailed) $mail_via = 'mail';
  if (function_exists('vs_mail_log')) vs_mail_log(['kind' => 'business-lead', 'to' => $to, 'ok' => (bool) $mailed, 'via' => 'mail']);
  if (!$mailed) error_log('business-lead: mail() failed for ' . $id);
}

if ($mailed) biz_set_mailed($file, $id, 1);

biz_done(200, ['ok' => true, 'id' => $id, 'mailed' => (bool) $mailed, 'mail_via' => $mail_via]);
