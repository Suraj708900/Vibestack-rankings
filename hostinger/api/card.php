<?php
// /report/<id>/card.png|svg — share image for a stored audit. Only real stored values are drawn.
// PNG via PHP GD + FreeType (imagettftext) when available; otherwise (or ?fmt=svg) an SVG card (image/svg+xml).
require __DIR__ . '/_boot.php';
require __DIR__ . '/_auditchat.php';
require __DIR__ . '/_audit.php';
$r = aud_load((string) ($_GET['id'] ?? ''));
header('X-Content-Type-Options: nosniff'); header('X-Robots-Tag: noindex, nofollow');
if (!$r) { http_response_code(404); header('Content-Type: text/plain; charset=utf-8'); header('Cache-Control: no-store'); echo 'Not found'; exit; }
$gd = function_exists('imagecreatetruecolor') && function_exists('imagettftext') && function_exists('imagepng') && is_file(__DIR__ . '/_fonts/DejaVuSans-Bold.ttf');
$fmt = ($_GET['fmt'] ?? 'png') === 'svg' || !$gd ? 'svg' : 'png';
$cats = []; foreach ($r['categories'] as $k => $c) $cats[] = [$c['label'], $c['score']];
$date = (new DateTimeImmutable($r['created_at']))->setTimezone(new DateTimeZone('Asia/Kolkata'))->format('j M Y');
$dom = mb_strimwidth((string) $r['domain'], 0, 40, '…'); $score = $r['score'];
$col = fn($s) => $s === null ? [148, 163, 184] : ($s >= 90 ? [22, 163, 74] : ($s >= 50 ? [217, 119, 6] : [220, 38, 38]));
header('Cache-Control: public, max-age=86400');
if ($fmt === 'svg') {
  header('Content-Type: image/svg+xml; charset=utf-8');
  header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'");
  $e = fn($s) => htmlspecialchars((string) $s, ENT_QUOTES | ENT_XML1, 'UTF-8');
  $rgb = fn($s) => 'rgb(' . implode(',', $col($s)) . ')';
  $o = '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-label="' . $e("Website check for $dom: " . ($score ?? 'n/a') . '/100') . '">'
    . '<rect width="1200" height="630" fill="#0b1220"/><rect x="0" y="0" width="1200" height="8" fill="#6366f1"/>'
    . '<text x="64" y="96" font-family="DejaVu Sans,Arial,sans-serif" font-size="30" fill="#94a3b8">Website SEO &amp; speed check</text>'
    . '<text x="64" y="160" font-family="DejaVu Sans,Arial,sans-serif" font-size="56" font-weight="700" fill="#f8fafc">' . $e($dom) . '</text>'
    . '<circle cx="1010" cy="200" r="120" fill="none" stroke="#1e293b" stroke-width="22"/>'
    . '<circle cx="1010" cy="200" r="120" fill="none" stroke="' . $rgb($score) . '" stroke-width="22" stroke-linecap="round" stroke-dasharray="' . round(754 * ($score ?? 0) / 100, 1) . ' 754" transform="rotate(-90 1010 200)"/>'
    . '<text x="1010" y="222" text-anchor="middle" font-family="DejaVu Sans,Arial,sans-serif" font-size="72" font-weight="700" fill="#f8fafc">' . $e($score ?? '–') . '</text>'
    . '<text x="1010" y="260" text-anchor="middle" font-family="DejaVu Sans,Arial,sans-serif" font-size="22" fill="#94a3b8">out of 100</text>';
  $y = 250;
  foreach ($cats as [$l, $s]) { $o .= '<text x="64" y="' . $y . '" font-family="DejaVu Sans,Arial,sans-serif" font-size="28" fill="#cbd5e1">' . $e($l) . '</text>'
    . '<rect x="470" y="' . ($y - 22) . '" width="300" height="24" rx="12" fill="#1e293b"/><rect x="470" y="' . ($y - 22) . '" width="' . round(3 * ($s ?? 0)) . '" height="24" rx="12" fill="' . $rgb($s) . '"/>'
    . '<text x="790" y="' . $y . '" font-family="DejaVu Sans,Arial,sans-serif" font-size="28" font-weight="700" fill="#f8fafc">' . $e($s ?? 'n/a') . '</text>'; $y += 56; }
  $o .= '<text x="64" y="580" font-family="DejaVu Sans,Arial,sans-serif" font-size="24" fill="#94a3b8">Checked by AIUseFlow · ' . $e($date) . ' · one page, real checks</text></svg>';
  echo $o; exit;
}
$cache = aud_dir('cards') . '/' . $r['id'] . '-' . substr(hash('sha256', json_encode(['card-v2', $r['score'], $r['categories']])), 0, 8) . '.png';
header('Content-Type: image/png');
if (is_file($cache)) { readfile($cache); exit; }
$im = imagecreatetruecolor(1200, 630); $F = __DIR__ . '/_fonts/DejaVuSans-Bold.ttf'; $FR = is_file(__DIR__ . '/_fonts/DejaVuSans.ttf') ? __DIR__ . '/_fonts/DejaVuSans.ttf' : $F;
$c = fn($a) => imagecolorallocate($im, $a[0], $a[1], $a[2]);
imagefilledrectangle($im, 0, 0, 1200, 630, $c([11, 18, 32])); imagefilledrectangle($im, 0, 0, 1200, 8, $c([99, 102, 241]));
$muted = $c([148, 163, 184]); $white = $c([248, 250, 252]); $track = $c([30, 41, 59]);
imagettftext($im, 22, 0, 64, 96, $muted, $FR, 'Website SEO & speed check');
$fs = 42; while ($fs > 18) { $bb = imagettfbbox($fs, 0, $F, $dom); if ($bb[2] - $bb[0] <= 780) break; $fs -= 2; }  // long domains shrink instead of running into the ring
imagettftext($im, $fs, 0, 64, 160, $white, $F, $dom);
imageantialias($im, true);
imagefilledellipse($im, 1010, 200, 264, 264, $track);  // ring = filled disc + score pie + inner disc (smooth edges, no thick-arc artifacts)
if ($score) imagefilledarc($im, 1010, 200, 264, 264, -90, -90 + max(1, (int) round(360 * $score / 100)), $c($col($score)), IMG_ARC_PIE);
imagefilledellipse($im, 1010, 200, 218, 218, $c([11, 18, 32]));
$t = (string) ($score ?? '–'); $bb = imagettfbbox(54, 0, $F, $t); imagettftext($im, 54, 0, 1010 - (int) (($bb[2] - $bb[0]) / 2), 225, $white, $F, $t);
$bb = imagettfbbox(16, 0, $FR, 'out of 100'); imagettftext($im, 16, 0, 1010 - (int) (($bb[2] - $bb[0]) / 2), 262, $muted, $FR, 'out of 100');
$y = 250;
foreach ($cats as [$l, $s]) { imagettftext($im, 21, 0, 64, $y, $c([203, 213, 225]), $FR, $l);
  imagefilledrectangle($im, 470, $y - 22, 770, $y + 2, $track); if ($s) imagefilledrectangle($im, 470, $y - 22, 470 + 3 * $s, $y + 2, $c($col($s)));
  imagettftext($im, 21, 0, 790, $y, $white, $F, (string) ($s ?? 'n/a')); $y += 56; }
imagettftext($im, 18, 0, 64, 580, $muted, $FR, 'Checked by AIUseFlow · ' . $date . ' · one page, real checks');
ob_start(); imagepng($im, null, 6); $png = ob_get_clean(); imagedestroy($im);
@file_put_contents($cache, $png, LOCK_EX); echo $png;
