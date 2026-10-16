<?php
// GET /api/stats?days=N (1..30, default 7): aggregate event counts. Same JSON shape as the Vercel version.
require __DIR__ . '/_boot.php';
$days = (int) ($_GET['days'] ?? 7); if ($days < 1) $days = 7; $days = min(30, max(1, $days));
$out = ['days' => $days, 'since' => null, 'promos' => new stdClass, 'tools' => new stdClass, 'aff' => new stdClass, 'codes' => new stdClass, 'votes' => new stdClass, 'links' => new stdClass, 'interest' => new stdClass, 'stored' => true, 'truncated' => false];
header('Cache-Control: public, max-age=60, s-maxage=300, stale-while-revalidate=600');
try {
  $since = gmdate('Y-m-d', time() - ($days - 1) * 86400); $out['since'] = $since;
  $P = []; $T = []; $AF = []; $C = []; $V = []; $L = []; $I = [];
  $st = vs_db()->prepare('SELECT kind,type,id,COUNT(*) n FROM ev WHERE day>=? GROUP BY kind,type,id'); $st->execute([$since]);
  foreach ($st as $r) { $k = $r['kind']; $t = $r['type']; $id = $r['id']; $n = (int) $r['n'];
    if ($k === 'promo') { $P[$id] ??= ['impressions' => 0, 'clicks' => 0]; $P[$id][$t === 'click' ? 'clicks' : 'impressions'] += $n; }
    elseif ($k === 'tool' && $t === 'click') $T[$id] = ($T[$id] ?? 0) + $n;
    elseif ($k === 'aff') $AF[$id] = ($AF[$id] ?? 0) + $n;
    elseif ($k === 'vote' && ($t === 'up' || $t === 'down')) { $V[$id] ??= ['up' => 0, 'down' => 0]; $V[$id][$t] += $n; }
    elseif ($k === 'link') $L[$id] = ($L[$id] ?? 0) + $n;
    elseif ($k === 'code') $C[$id] = ($C[$id] ?? 0) + $n; }
  foreach (vs_db()->query('SELECT id,COUNT(*) n FROM interest GROUP BY id') as $r) $I[$r['id']] = (int) $r['n'];
  foreach (['promos' => $P, 'tools' => $T, 'aff' => $AF, 'codes' => $C, 'votes' => $V, 'links' => $L, 'interest' => $I] as $k => $v) if ($v) $out[$k] = $v;
} catch (Throwable $e) { $out['error'] = 'stats unavailable'; error_log('stats ' . $e->getMessage()); }
http_response_code(200); header('Content-Type: application/json; charset=utf-8'); echo json_encode($out, JSON_UNESCAPED_SLASHES);
