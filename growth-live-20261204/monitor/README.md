# AIUseFlow SEO monitor

`check.py` is a dependency-free (Python 3.8+) health check for https://aiuseflow.com. It does two things and writes a dated report.

1. **GSC index status** – reads a CSV of Search Console URL-inspection results (default
   `/workspace/seo-audit-2026-12-04/data/gsc_inspection.csv`, columns `url,verdict,coverageState,...`) and tallies indexed /
   crawled-not-indexed / unknown per site area. If an earlier report exists it prints the change since then.
2. **Live crawl** – downloads `robots.txt` + every sitemap listed in it and checks each URL for: HTTP status, noindex (header or meta),
   canonical (missing / not self / not https), title (missing / too short / >70 chars / duplicate), meta description
   (missing / short / long / duplicate), exactly one `<h1>`, JSON-LD that parses, `<img>` without an `alt` attribute, broken or
   redirecting internal links (sample of pages), and sitemap hygiene (URL in more than one sitemap, non-200 or noindex URL in a sitemap).

## Run
```
python3 /workspace/seo-monitor/check.py                  # full run (~5 min, 6 workers)
python3 /workspace/seo-monitor/check.py --max-urls 300   # quick sample
python3 /workspace/seo-monitor/check.py --no-crawl       # CSV summary only
python3 /workspace/seo-monitor/check.py --csv other.csv --out /tmp/reports
```
Output: `reports/seo-report-YYYY-MM-DD.md` (human) and `.json` (machine). Exit code 1 when a CRITICAL issue exists
(http error, noindex/non-200/duplicate URL in a sitemap, canonical not self, missing title, broken internal link, invalid JSON-LD,
robots.txt blocking everything), else 0 – so it can be used from cron/CI.

## Refreshing the GSC CSV
The CSV comes from the Search Console URL Inspection API (one URL per call, ~2,000/day per property). The 4 Dec 2026 audit used the
`inspect_url` connector tool and `/workspace/seo-audit-2026-12-04/scripts/gsc_collect.py` to turn the raw results into the CSV.
Keep the same header and the monitor keeps working; re-inspect the priority URLs weekly and compare reports.

## Related server-side automation (on the Hostinger box, not in this folder)
* `~/seo-tools/generate_sitemap.php` – rebuilds the 4 sitemaps from the files on disk (see `/workspace/seo-audit-2026-12-04/REPORT.md`).
* `~/seo-tools/auto_related_links.py` – adds topical "Related guides" links (dry-run by default, `--apply` to write).
* `~/seo-tools/apply_seo_fixes.py` – the one-off fixes from the 4 Dec audit (idempotent).
