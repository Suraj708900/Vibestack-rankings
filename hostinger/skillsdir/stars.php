<?php
/**
 * AIUseFlow /agent-skills/stars.php (PREVIEW ONLY): live GitHub star counts for the repos listed in skills.json.
 * Unauthenticated public GitHub API (no token anywhere). Cache outside public_html, refreshed at most once an hour
 * (41 repos -> 41 requests/hour, under GitHub's 60/hour anonymous limit). On any failure the last real values are served.
 */
declare(strict_types=1);
$HOME = getenv('HOME') ?: '/home/u788467405';
if (!is_dir($HOME . '/domains')) $HOME = '/home/u788467405';
// Live owns the cache (~/aiuseflow-cache/agent-skills-live/) and is the only copy that calls GitHub. The preview copy only
// READS the live cache: preview + live share one server IP and GitHub's anonymous limit is 60 requests/hour per IP.
$IS_PREVIEW = strpos(__DIR__, '/public_html/preview/') !== false;
$DIR = getenv('AGENT_STARS_CACHE_DIR') ?: $HOME . '/aiuseflow-cache/agent-skills-live';
$CACHE = $DIR . '/stars.json';
$TTL = 3600;

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: public, max-age=300');
if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'GET') { http_response_code(405); echo '{"error":"method_not_allowed"}'; exit; }

if (!is_dir($DIR)) @mkdir($DIR, 0700, true);
@chmod($DIR, 0700);
$cache = is_file($CACHE) ? json_decode((string)@file_get_contents($CACHE), true) : null;
if (!is_array($cache)) $cache = ['updatedAt' => 0, 'triedAt' => 0, 'stars' => []];

$out = ['updatedAt' => $cache['updatedAt'] ? gmdate('c', (int)$cache['updatedAt']) : null, 'stars' => new stdClass()];
$st = [];
foreach ($cache['stars'] as $repo => $v) { $st[$repo] = ['n' => (int)$v['n'], 'at' => gmdate('c', (int)$v['at'])]; }
if ($st) $out['stars'] = $st;
echo json_encode($out, JSON_UNESCAPED_SLASHES);

// Refresh after the response is sent: at most once per hour, one refresh at a time (live copy only).
if ($IS_PREVIEW || time() - (int)$cache['triedAt'] < $TTL) exit;
$lock = @fopen($DIR . '/stars.lock', 'c');
if (!$lock || !flock($lock, LOCK_EX | LOCK_NB)) exit;
if (function_exists('fastcgi_finish_request')) fastcgi_finish_request();
ignore_user_abort(true); @set_time_limit(120);
$cache['triedAt'] = time();
$save = function () use (&$cache, $CACHE) {
  $tmp = $CACHE . '.tmp' . getmypid();
  file_put_contents($tmp, json_encode($cache, JSON_UNESCAPED_SLASHES)); @chmod($tmp, 0600); rename($tmp, $CACHE);
};
$save();

$snap = json_decode((string)@file_get_contents(__DIR__ . '/skills.json'), true);
$repos = [];
foreach (($snap['skills'] ?? []) as $s) {
  $r = (string)($s['repo'] ?? '');
  if (preg_match('#^[A-Za-z0-9_.-]{1,100}/[A-Za-z0-9_.-]{1,100}$#', $r)) $repos[$r] = 1;
}
$ok = 0;
foreach (array_keys($repos) as $repo) {
  $hdr = [];
  $ch = curl_init('https://api.github.com/repos/' . $repo);
  curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10, CURLOPT_CONNECTTIMEOUT => 5,
    CURLOPT_USERAGENT => 'AIUseFlow-agent-skills-stars (+https://aiuseflow.com/contact.html)',
    CURLOPT_HTTPHEADER => ['Accept: application/vnd.github+json', 'X-GitHub-Api-Version: 2022-11-28'],
    CURLOPT_HEADERFUNCTION => function ($c, $l) use (&$hdr) { $p = strpos($l, ':'); if ($p) $hdr[strtolower(trim(substr($l, 0, $p)))] = trim(substr($l, $p + 1)); return strlen($l); }]);
  $body = curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_RESPONSE_CODE); curl_close($ch);
  if ($code === 200) {
    $d = json_decode((string)$body, true);
    if (isset($d['stargazers_count']) && is_int($d['stargazers_count']) && strcasecmp((string)($d['full_name'] ?? ''), $repo) === 0) {
      $cache['stars'][$repo] = ['n' => $d['stargazers_count'], 'at' => time()]; $ok++;
    }
  }
  if ($code === 403 || $code === 429 || (isset($hdr['x-ratelimit-remaining']) && (int)$hdr['x-ratelimit-remaining'] < 3)) break; // rate limited: keep last values
  usleep(200000);
}
if ($ok > 0) $cache['updatedAt'] = time();
$save();
flock($lock, LOCK_UN);
