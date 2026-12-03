<?php
/**
 * aiuseflow.com sitemap generator (rebuildable, idempotent, CLI only).
 *
 * Scans the public_html content folders, keeps only pages that are
 *   - a real file (served 200), not a redirect stub (meta refresh),
 *   - NOT noindex (meta robots / googlebot),
 *   - self-canonical on https://aiuseflow.com (canonical must resolve to the same file),
 *   - not blocked by robots.txt (User-agent: *),
 * and writes four non-overlapping sitemaps with <lastmod> = the page's JSON-LD dateModified when present, otherwise the file mtime (UTC date):
 *   sitemap.xml               everything except /t/, /tools/, /agent-skills/
 *   sitemap-tools.xml         /t/            (tool review pages)
 *   tools-sitemap.xml         /tools/        (ranked tool pages + utility pages)
 *   sitemap-agent-skills.xml  /agent-skills/
 * Every URL appears in exactly one sitemap. Verification files (google*.html) never appear.
 *
 * Usage:  php generate_sitemap.php [--dry-run] [--force] [--root=/path/to/public_html] [--outdir=/other/dir] [--quiet]
 * Safe by design: atomic write (tmp + rename), previous copy kept in ./backups, writes nothing when
 * the content is unchanged, refuses to shrink a sitemap by >40% unless --force.
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
$opt = getopt('', ['dry-run', 'force', 'quiet', 'root::', 'base::', 'outdir::']);
$dry = isset($opt['dry-run']); $force = isset($opt['force']); $quiet = isset($opt['quiet']);
$root = rtrim($opt['root'] ?? '/home/u788467405/domains/aiuseflow.com/public_html', '/');
$base = rtrim($opt['base'] ?? 'https://aiuseflow.com', '/');
$toolDir = __DIR__;
$outDir = rtrim($opt['outdir'] ?? $root, '/');
if ($outDir !== $root) @mkdir($outDir, 0755, true);
date_default_timezone_set('UTC');

// Folders whose pages are public content. (Admin/api/preview/v2/bot/workspace/backups are never scanned.)
$folders = ['blog','t','tools','category','categories','alternatives','directory','open-source','free-apis',
            'product','compare','tutorials','hosting','hi','ai','agent-skills','newsletter','deals'];
$skipRootName = '#^(google[0-9a-f]+|404|500|403|offline|admin[-_].*|_.*)\.html$#i';

// robots.txt Disallow rules for User-agent: *
$disallow = [];
$rb = @file_get_contents($root . '/robots.txt');
if ($rb !== false) {
    $applies = false;
    foreach (preg_split('/\R/', $rb) as $ln) {
        $ln = trim(preg_replace('/#.*/', '', $ln));
        if (stripos($ln, 'user-agent:') === 0) { $applies = trim(substr($ln, 11)) === '*'; continue; }
        if ($applies && stripos($ln, 'disallow:') === 0) { $p = trim(substr($ln, 9)); if ($p !== '') $disallow[] = $p; }
    }
}
$blocked = function ($path) use ($disallow) { foreach ($disallow as $d) if (strpos($path, $d) === 0) return true; return false; };

$skipped = []; $items = [];
$consider = function ($file, $cand) use (&$items, &$skipped, $root, $base, $blocked, $skipRootName) {
    $rel = ltrim(substr($file, strlen($root)), '/');
    $head = @file_get_contents($file, false, null, 0, 40000);
    if ($head === false) { $skipped[] = [$rel, 'unreadable']; return; }
    if (preg_match('#<meta[^>]+http-equiv=["\']?refresh#i', $head)) { $skipped[] = [$rel, 'meta-refresh redirect']; return; }
    if (preg_match_all('#<meta\b[^>]*>#i', $head, $mm)) {
        foreach ($mm[0] as $m) {
            if (preg_match('#name=["\'](robots|googlebot)["\']#i', $m) && preg_match('#content=["\'][^"\']*noindex#i', $m)) {
                $skipped[] = [$rel, 'noindex']; return;
            }
        }
    }
    $url = $base . $cand;
    if (preg_match('#<link\b[^>]*rel=["\']canonical["\'][^>]*>#i', $head, $cm) && preg_match('#href=["\']([^"\']+)["\']#i', $cm[0], $hm)) {
        $c = html_entity_decode($hm[1]);
        $cp = parse_url($c); $cpath = $cp['path'] ?? '/';
        $host = $cp['host'] ?? parse_url($base, PHP_URL_HOST);
        $okForms = [$cand, preg_replace('#\.html$#', '', $cand), rtrim($cand, '/'), rtrim($cand, '/') . '/'];
        if ($host !== parse_url($base, PHP_URL_HOST) || ($cp['scheme'] ?? 'https') !== 'https' || !in_array($cpath, $okForms, true)) {
            $skipped[] = [$rel, 'canonical elsewhere: ' . $c]; return;
        }
        $url = $base . $cpath;           // the canonical form is the authoritative one
    }
    $path = parse_url($url, PHP_URL_PATH);
    if ($blocked($path)) { $skipped[] = [$rel, 'robots.txt disallow']; return; }
    // lastmod: the page's own dateModified (JSON-LD) when it declares one, else the file mtime (UTC date). Never in the future.
    $lm = date('Y-m-d', filemtime($file));
    if (preg_match('#"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})#', $head, $dm) && $dm[1] <= date('Y-m-d')) $lm = $dm[1];
    $items[$url] = $lm;
};

// root pages
if (is_file($root . '/index.html')) $consider($root . '/index.html', '/');
foreach (glob($root . '/*.html') as $f) {
    $n = basename($f);
    if ($n === 'index.html') continue;
    if (preg_match($skipRootName, $n)) { $skipped[] = [$n, 'excluded file name']; continue; }
    $consider($f, '/' . $n);
}
// folders (recursive)
foreach ($folders as $d) {
    if (!is_dir("$root/$d")) continue;
    $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator("$root/$d", FilesystemIterator::SKIP_DOTS));
    foreach ($it as $fi) {
        if (!$fi->isFile() || substr($fi->getFilename(), -5) !== '.html') continue;
        $rel = substr($fi->getPathname(), strlen($root));
        if (preg_match('#/(_[^/]*|backup[^/]*|bak[^/]*)/#i', $rel)) continue;
        if (basename($rel) === 'index.html') $cand = rtrim(dirname($rel), '/') . '/';
        else $cand = $rel;
        $consider($fi->getPathname(), $cand);
    }
}
ksort($items);

// partition: each URL in exactly one file
$groups = ['sitemap.xml' => [], 'sitemap-tools.xml' => [], 'tools-sitemap.xml' => [], 'sitemap-agent-skills.xml' => []];
foreach ($items as $u => $lm) {
    $p = parse_url($u, PHP_URL_PATH);
    if (strpos($p, '/t/') === 0) $g = 'sitemap-tools.xml';
    elseif (strpos($p, '/tools/') === 0) $g = 'tools-sitemap.xml';
    elseif (strpos($p, '/agent-skills/') === 0) $g = 'sitemap-agent-skills.xml';
    else $g = 'sitemap.xml';
    $groups[$g][$u] = $lm;
}
$report = ['when' => date('c'), 'dry_run' => $dry, 'total' => count($items), 'skipped' => count($skipped), 'files' => []];
@mkdir($toolDir . '/backups', 0755, true);
foreach ($groups as $name => $urls) {
    $x = '<?xml version="1.0" encoding="UTF-8"?>' . "\n" . '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
    foreach ($urls as $u => $lm) $x .= '<url><loc>' . htmlspecialchars($u, ENT_XML1) . '</loc><lastmod>' . $lm . '</lastmod></url>' . "\n";
    $x .= '</urlset>' . "\n";
    $dest = "$outDir/$name"; $old = is_file($dest) ? file_get_contents($dest) : '';
    $oldN = preg_match_all('#<loc>#', $old);
    $state = 'unchanged';
    if (count($urls) > 50000) $state = 'REFUSED (>50000 urls)';
    elseif ($oldN > 20 && count($urls) < 0.6 * $oldN && !$force) $state = "REFUSED (shrinks $oldN -> " . count($urls) . '; use --force)';
    elseif (count($urls) === 0) $state = 'REFUSED (empty)';
    elseif ($x !== $old) {
        $state = $dry ? 'would-change' : 'written';
        if (!$dry) {
            if ($old !== '') @file_put_contents($toolDir . '/backups/' . $name . '.' . date('Ymd-His'), $old);
            $tmp = $dest . '.tmp' . getmypid();
            file_put_contents($tmp, $x); chmod($tmp, 0644); rename($tmp, $dest);
        }
    }
    $report['files'][$name] = ['urls' => count($urls), 'previous_urls' => $oldN, 'state' => $state];
}
$report['skipped_detail'] = $skipped;
if (!$dry) file_put_contents($toolDir . '/last-run.json', json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES));
if (!$quiet) {
    echo "sitemap generator " . ($dry ? '(dry run)' : '') . " total_urls={$report['total']} skipped={$report['skipped']}\n";
    foreach ($report['files'] as $n => $f) echo sprintf("  %-26s %5d urls (was %5d)  %s\n", $n, $f['urls'], $f['previous_urls'], $f['state']);
    $why = []; foreach ($skipped as $s) { $k = preg_replace('#: .*#', '', $s[1]); $why[$k] = ($why[$k] ?? 0) + 1; }
    foreach ($why as $k => $n) echo "  skipped[$k]=$n\n";
}
exit(0);
