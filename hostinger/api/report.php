<?php
// /report/<id> — public share page for one stored audit. noindex (third-party site data); reachable only by its
// unguessable 128-bit link. Everything from the audited site is escaped with htmlspecialchars. Only real stored values.
require __DIR__ . '/_boot.php';
require __DIR__ . '/_auditchat.php';
require __DIR__ . '/_audit.php';
$id = (string) ($_GET['id'] ?? ''); $r = aud_load($id);
$e = fn($s) => htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE | ENT_HTML5, 'UTF-8');
header('X-Robots-Tag: noindex, nofollow, noarchive'); header('X-Content-Type-Options: nosniff'); header('Referrer-Policy: strict-origin-when-cross-origin');
header('Cache-Control: no-cache'); header('Content-Type: text/html; charset=utf-8');
$shell = @file_get_contents(__DIR__ . '/_report_shell.html');
if ($shell === false) vs_fail500('report shell missing');
$scheme = (($_SERVER['HTTPS'] ?? '') !== '' && $_SERVER['HTTPS'] !== 'off') || ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https' ? 'https' : 'http';
$host = preg_match('/^[a-z0-9.-]+(:\d+)?$/i', (string) ($_SERVER['HTTP_HOST'] ?? '')) ? $_SERVER['HTTP_HOST'] : 'preview.aiuseflow.com';
$base = $scheme . '://' . $host;
if (!$r) {
  http_response_code(404);
  $main = '<div class="gp"><h1>Report not found</h1><p>This report does not exist or has expired. Reports are kept for ' . aud_int('retention_days', 1, 365) . ' days.</p><p><a class="gp-btn" href="/audit-tool">Check a website for free</a></p></div>';
  echo strtr($shell, ['{{TITLE}}' => 'Report not found · AIUseFlow', '{{DESC}}' => 'This website report does not exist or has expired.', '{{URL}}' => $e($base . '/report/'), '{{IMAGE}}' => '', '{{MAIN}}' => $main]); exit;
}
$gd = function_exists('imagettftext') && function_exists('imagepng');
$self = $base . '/report/' . $r['id'];
$img = $self . '/card.' . ($gd ? 'png' : 'svg');
$date = (new DateTimeImmutable($r['created_at']))->setTimezone(new DateTimeZone('Asia/Kolkata'))->format('j M Y, g:i A') . ' IST';
$band = fn($s) => $s === null ? 'na' : ($s >= 90 ? 'good' : ($s >= 50 ? 'ok' : 'bad'));
$cats = '';
foreach ($r['categories'] as $k => $c) $cats .= '<li class="gp-cat gp-' . $band($c['score']) . '"><span class="gp-cat-n">' . $e($c['score'] ?? 'n/a') . '</span><span class="gp-cat-l">' . $e($c['label']) . '</span><span class="gp-cat-c">' . (int) $c['pass'] . ' passed · ' . (int) $c['warn'] . ' to improve · ' . (int) $c['fail'] . ' failed</span></li>';
$order = ['fail' => 0, 'warn' => 1, 'pass' => 2, 'info' => 3]; $checks = $r['checks']; usort($checks, fn($a, $b) => $order[$a['status']] <=> $order[$b['status']] ?: $b['weight'] <=> $a['weight']);
$lab = ['fail' => 'Failed', 'warn' => 'Improve', 'pass' => 'Passed', 'info' => 'Info'];
$rows = '';
foreach ($checks as $c) $rows .= '<details class="gp-chk gp-s-' . $e($c['status']) . '"' . ($c['status'] === 'fail' ? ' open' : '') . '><summary><span class="gp-badge">' . $lab[$c['status']] . '</span> ' . $e($c['label']) . ' <span class="gp-catname">' . $e($r['categories'][$c['category']]['label'] ?? '') . '</span></summary>'
  . '<p><b>Found:</b> ' . $e($c['found']) . '</p>' . ($c['why'] ? '<p><b>Why it matters:</b> ' . $e($c['why']) . '</p>' : '') . ($c['status'] !== 'pass' && $c['fix'] ? '<p><b>How to fix:</b> ' . $e($c['fix']) . '</p>' : '')
  . ($c['learn'] ? '<p><a href="' . $e($c['learn']) . '" rel="noopener nofollow" target="_blank">Learn more</a></p>' : '') . '</details>';
$psi = '';
if (!empty($r['psi'])) { $p = $r['psi']; $psi = '<h2>Google PageSpeed Insights lab data (mobile)</h2><ul class="gp-psi">';
  foreach (['performance' => 'Performance', 'accessibility' => 'Accessibility', 'best_practices' => 'Best practices', 'seo' => 'SEO'] as $k => $l) $psi .= '<li><b>' . $e($p['scores'][$k] ?? 'n/a') . '</b> ' . $l . '</li>';
  $psi .= '</ul><p class="gp-small">Lab metrics: LCP ' . $e($p['lab']['lcp'] ?? 'n/a') . ', CLS ' . $e($p['lab']['cls'] ?? 'n/a') . ', TBT ' . $e($p['lab']['tbt'] ?? 'n/a') . '. Source: Google PageSpeed Insights API, Lighthouse ' . $e($p['lighthouse_version']) . '. These are separate from our score.</p>'; }
else $psi = '<p class="gp-small">Speed lab data not available (PageSpeed API not configured). Core Web Vitals are not shown because we do not estimate them.</p>';
$txt = 'Website check for ' . $r['domain'] . ': ' . ($r['score'] ?? 'n/a') . '/100';
$share = rawurlencode($self); $stxt = rawurlencode($txt . ' — checked by AIUseFlow');
$lim = ''; foreach ($r['limitations'] as $l) $lim .= '<li>' . $e($l) . '</li>';
$main = '<div class="gp gp-report"><p class="gp-kicker">Shared website report · ' . $e($date) . '</p>'
  . '<h1>Website check: <span class="gp-dom">' . $e($r['domain']) . '</span></h1>'
  . '<p class="gp-small">Page checked: <code>' . $e(mb_strimwidth($r['final_url'], 0, 120, '…')) . '</code></p>'
  . '<div class="gp-hero"><div class="gp-ring gp-' . $band($r['score']) . '" style="--v:' . (int) ($r['score'] ?? 0) . '"><b>' . $e($r['score'] ?? 'n/a') . '</b><small>/100</small></div><ul class="gp-cats">' . $cats . '</ul></div>'
  . '<p><img class="gp-card" src="' . $e($img) . '" width="1200" height="630" alt="' . $e($txt) . ' (score card image)" loading="lazy" decoding="async"></p>'
  . '<div class="gp-share" role="group" aria-label="Share this report"><button type="button" class="gp-btn" id="gp-copy" data-url="' . $e($self) . '">Copy link</button>'
  . '<a class="gp-btn gp-ghost" href="https://wa.me/?text=' . $stxt . '%20' . $share . '" target="_blank" rel="noopener nofollow">WhatsApp</a>'
  . '<a class="gp-btn gp-ghost" href="https://x.com/intent/post?text=' . $stxt . '&amp;url=' . $share . '" target="_blank" rel="noopener nofollow">X</a>'
  . '<a class="gp-btn gp-ghost" href="https://www.linkedin.com/sharing/share-offsite/?url=' . $share . '" target="_blank" rel="noopener nofollow">LinkedIn</a>'
  . '<a class="gp-btn gp-ghost" href="' . $e($img) . '" download="aiuseflow-' . $e($r['domain']) . '-score.' . ($gd ? 'png' : 'svg') . '">Download image</a><span id="gp-copied" role="status" aria-live="polite"></span></div>'
  . '<p class="gp-small">Anyone with this link can see the report. It is not listed anywhere and search engines are asked not to index it. It expires on ' . $e((new DateTimeImmutable($r['expires_at']))->setTimezone(new DateTimeZone('Asia/Kolkata'))->format('j M Y')) . '.</p>'
  . '<h2>All checks</h2>' . $rows . $psi
  . '<h2>Limitations</h2><ul class="gp-lim">' . $lim . '</ul>'
  . '<p><a class="gp-btn" href="/audit-tool">Check your own website (free)</a> <a class="gp-btn gp-ghost" href="/seo-tools/">Free SEO tools</a></p></div>'
  . '<script>(function(){var b=document.getElementById("gp-copy"),s=document.getElementById("gp-copied");if(!b)return;b.addEventListener("click",function(){var u=b.getAttribute("data-url");(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){s.textContent="Link copied."},function(){s.textContent=u})})})();</script>';
echo strtr($shell, ['{{TITLE}}' => $e($txt . ' · AIUseFlow'), '{{DESC}}' => $e('Real one-page SEO, speed, security and mobile checks for ' . $r['domain'] . ', checked on ' . $date . '.'), '{{URL}}' => $e($self), '{{IMAGE}}' => $e($img), '{{MAIN}}' => $main]);
