<?php
// /go/<slug>[?to=pricing] -> logs an outbound click (kind "aff") then 302s to the active affiliate URL, else the official URL.
require __DIR__ . '/_boot.php';
$pub = vs_public_dir();
$A = vs_read_json_file($pub . '/affiliates.json') ?? ['tools' => []];
$DIR = vs_read_json_file($pub . '/data/go-directory.json') ?? [];
$PR = vs_read_json_file($pub . '/data/go-pricing.json') ?? [];
$today = gmdate('Y-m-d');
$live = function ($a) use ($today) { return is_array($a) && ($a['status'] ?? '') === 'active' && preg_match('#^https://#', (string) ($a['affiliate_url'] ?? ''))
  && (empty($a['start']) || $a['start'] <= $today) && (empty($a['end']) || $a['end'] >= $today); };
$slug = strtolower((string) ($_GET['slug'] ?? ''));
$ok = (bool) preg_match('/^[a-z0-9-]{1,60}$/', $slug);
$a = null;
if ($ok) { if (isset($A['tools'][$slug])) $a = $A['tools'][$slug]; elseif (isset($DIR[$slug]) && preg_match('#^https?://#', (string) $DIR[$slug])) $a = ['official_url' => $DIR[$slug]]; }
if (!$a) { header('Location: /', true, 302); exit; }
$toPricing = ($_GET['to'] ?? '') === 'pricing' && preg_match('#^https://#', (string) ($PR[$slug] ?? ''));
$dest = $toPricing ? $PR[$slug] : ($live($a) ? $a['affiliate_url'] : ($a['official_url'] ?? '/'));
if (!vs_is_bot()) { try { vs_log_event('aff', 'click', $toPricing ? $slug . '-pricing' : $slug); } catch (Throwable $e) { error_log('go log failed ' . $e->getMessage()); } }
header('Cache-Control: no-store'); header('X-Robots-Tag: noindex, nofollow');
header('Location: ' . str_replace(["\r", "\n"], '', (string) $dest), true, 302); exit;
