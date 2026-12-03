# AIUseFlow.com: GSC + technical SEO audit and fix (Fri 4 Dec 2026, 00:06-01:10 IST)
Authorisation: Suraj, message `pt898u` (4 Dec 2026 00:05 IST). Live site https://aiuseflow.com, Search Console property `sc-domain:aiuseflow.com`.

## 1. Headline findings
* **Google barely knows the site's content.** Of 147 URLs inspected with the Search Console URL Inspection API: **10 Submitted and indexed, 45 Crawled - currently not indexed, 92 URL is unknown to Google, 0 excluded/errored.** Newest blog posts (Nov-Dec 2026), product, tool-utility, category and most `/t/` pages are *unknown* (never discovered / not queued), and hubs such as `/blog/`, `/directory/`, `/about.html`, `/products.html`, `/categories/`, `/compare.html` are *Crawled - not indexed*. Indexed in the sample: `/`, 4 `/directory/` pages (ai-apis-models, coding-agents, education, productivity), `/tools/crewai.html` and 4 `/t/` pages (pitch, nlsom, automata, data-to-paper). 408 pages have ever had an impression; the last 28 days: **9 clicks / 86 impressions / CTR 10.47% / avg position 64.87** (8 of the clicks are the home page).
* This is a discovery + quality-signal problem, not a robots/noindex bug: robots.txt allows everything public, no wrongly-noindexed page was found, canonicals are self-referential everywhere except the intended cases. Technical hygiene was already good; the fixes below remove the remaining defects and make discovery cleaner. The fastest lever left is manual "Request indexing" (section 6) plus time and internal links.
* The Dec 3 16:20 UTC rebuild had re-introduced the "page in two sitemaps" defect (53 `/tools/<util>/` URLs in both `sitemap.xml` and `tools-sitemap.xml`) and the Google verification file `google90f201efb6ea8dc1.html` in `sitemap.xml`; `build.py` writes `sitemap.xml` with `lastmod = today` for every URL. The new generator fixes both and uses real dates.

## 2. Numbers (verified)
| item | value |
|---|---|
| URLs discovered (sitemaps + BFS crawl) | **2,632** (2,596 HTTP 200, 34 one-hop 301, 1 x 403 = the `/t/` directory index with no listing, 1 x 404 = a JS template string `/tools/${H(id)}.html` in a noindex admin page); includes ~350 query-string variants of compare/checkout/login |
| URLs now in sitemaps | **2,153** (752 + 812 + 88 + 501), each in exactly one sitemap. Before: 1,647 unique (835+812+53 listed, 53 duplicated) |
| noindex pages (excluded from sitemaps) | 420 crawled URLs carry noindex: ~377 root-level (account/login/signup/checkout/admin flows, `compare.html?tools=...` and `checkout.html?p=...` query variants, `ai-playground`, `new.html`, `category.html`), 36 `/deals/`, 3 `/affiliate/`, 3 `/compare/*` (deliberate thin templates; the other 5 compare URLs are 301s to blog twins) |
| GSC inspected | 147 URLs: 10 indexed / 45 crawled-not-indexed / 92 unknown (CSV: `data/gsc_inspection.csv`) |
| coverage honesty | 147 of 2,153 (6.8%) inspected. The Inspection API is one URL per call through the connector; I prioritised hubs, blog, tools, categories, products, then a spread of `/t/` and agent-skills. Quota (~2,000/day) was not the limit, tool-call volume was. `check.py` + the CSV lets a later run extend it. |
| GSC by area | blog 21 (1 CNI, 20 unknown, 0 indexed); `/t/` 33 (4 indexed, 12 CNI, 17 unknown); tools 26 (1 / 7 / 18); directory 7 (4 / 3 / 0); category 9 (0 / 4 / 5); product 9 unknown; root 24 (1 / 11 / 12); alternatives 3 CNI; open-source 4 (1 CNI / 3 unknown); free-apis 3; agent-skills 2 unknown |
| sitemaps in GSC (after resubmit) | 4 sitemaps, 0 errors, 0 warnings: `sitemap.xml` 752, `sitemap-tools.xml` 812, `tools-sitemap.xml` 88, `sitemap-agent-skills.xml` 501 submitted (GSC's "indexed" column is deprecated and always shows 0) |
| IndexNow | `api.indexnow.org` HTTP 200 for 594 URLs (88 changed pages + 501 agent-skills + 6 newsletter issues, de-duplicated) |
| baseline (28 days to 3 Dec, GSC) | 9 clicks, 86 impressions, CTR 10.47%, avg position 64.87. Files `data/gsc_28d_*.json`, `gsc_all_by_page.json` |

## 3. Issues found vs fixed
| issue | found | fixed | how / note |
|---|---|---|---|
| URL in 2 sitemaps | 53 | 53 | generator partitions by folder; verified origin has 0 overlaps (88 `/tools/` only in `tools-sitemap.xml`) |
| verification file in sitemap | 1 | 1 | excluded by name |
| indexable pages in no sitemap | 507 (501 agent-skills, 6 newsletter issues) | 507 | new `sitemap-agent-skills.xml`; newsletter in `sitemap.xml` |
| sitemap `lastmod` = deploy day for all | 835 | all | page's JSON-LD `dateModified` when present, else file mtime. Blog now spreads over real dates |
| duplicate/redirect page `/tools/klap.html` (canonical elsewhere, 200) | 1 | 1 | `.htaccess` 301 -> `/t/klap.html` (one hop) |
| product stubs with no head, description, canonical, OG, schema | 22 | 22 | valid head, unique description (their own tagline + visible price), canonical, OG/Twitter, Product + BreadcrumbList JSON-LD. Prices copied from the visible Buy button only. `p-ld` id kept so `api/product_page.php` can still add real ratings |
| missing BreadcrumbList | 11 blog + `/t/floot`, `/t/klap` = 13 | 13 | Home > Blog > title / Home > Directory > tool |
| `/t/klap.html` no og:image/twitter, wrong schema name ("Klap: ... \| AIUseFlow") | 1 | 1 | |
| titles > 65-70 chars | 4 blog + 89 agent-skills = 93 | 93 | suffix " \| AIUseFlow" dropped (3 blog, 89 skills); ai-news 3 Nov shortened |
| duplicate title + description: `category/app-builders` vs `blog/best-ai-app-builders` | 1 pair | 1 | category page retitled "AI App Builders Ranked 2026: Lovable, Bolt, Replit, v0" with its own description; same edit in repo `seo.json` so a rebuild keeps it |
| orphan pages (0 inlinks) | 305 (296 agent-skills, rest are `.html` aliases of extensionless pages, the verification file, `/tools/klap.html`) | 296 + klap | `site-map.html` now has a crawlable "Agent Skills" section (500 links) and `/agent-skills/` links to it. The 500 skills were reachable only through JS filtering (hub had 28 crawlable links) |
| weakly linked blog posts (< 3 post-to-post inlinks) | 296 | 26 raised, 66 contextual links added in 50 posts | similarity-gated "Related guides" additions (same language, >= 2 shared keywords). Every post still has >= 2 inlinks (hub + category); the rest need real new content to link naturally, I did not force irrelevant links |
| broken internal links | 1 (admin JS template string `/tools/${H(id)}.html`, false positive on a noindex admin page) | n/a | none real |
| redirect chains | 0 (all 34 redirects are one hop to a 200) | n/a | |
| wrong noindex | 0 | n/a | the 3 remaining `/compare/*` pages are deliberate thin-template noindex; left |
| canonicals | 0 non-self on indexable pages after klap fix; 30 pages had none: the 22 product stubs (fixed) + 8 noindex/utility files (verification file, 404 page, admin-promos, affiliate pages, order-status) | | |
| missing alt | 0 `<img>` without `alt`. 11,196 `alt=""`, 78 of them in blog/product = the decorative logo next to the visible wordmark: correct, left | | |
| h1 | exactly one on every page except the verification file | | |
| JSON-LD | 0 invalid blocks across crawled pages (after fixes: re-verified on all 88 changed pages) | | |
| robots.txt | allows public site; now lists all 4 sitemaps | done | |

### Found but deliberately NOT changed (needs Suraj's decision)
1. **29 near-duplicate pairs `/t/<tool>.html` vs `/tools/<tool>.html`** (anthropic-api, bolt, claude-code, cursor, ... same title and description, 80-90% same content, both self-canonical, both in sitemaps). Impressions, all time: `/tools/` 451 vs `/t/` 76. These are produced by two pipelines (the `/t/` price-check batch and `build.py`), so a unilateral canonical would be overwritten or contradict the other worker. Recommendation: canonicalise `/t/<tool>.html` -> `/tools/<tool>.html` for those 29 (the `/tools/` copy already earns 6x the impressions) or the reverse, then let the generator drop the loser from the sitemap automatically (it skips "canonical elsewhere").
2. The 3 `/compare/*` pages stay noindex (thin templates, each had 385-428 words).
3. Indexing is Google's quality decision; no code change forces it.

## 4. Automation (status: **Partial**, one hPanel click remains)
* `~/seo-tools/generate_sitemap.php` (also `/workspace/seo-audit-2026-12-04/server/`): scans root `*.html` + blog, t, tools, category, categories, alternatives, directory, open-source, free-apis, product, compare, tutorials, hosting, hi, ai, agent-skills, newsletter, deals. Skips noindex, meta-refresh redirect stubs, canonical-elsewhere, robots-disallowed paths, `google*.html`/admin/404 files. Four non-overlapping sitemaps, atomic write, previous copies kept in `~/seo-tools/backups/`, refuses to shrink a sitemap by >40%. `--dry-run` reports 0 changes on the current site (idempotent); verified run from `/` with `/usr/bin/php`.
* **SSH cron is not available**: `crontab` is not installed on the Hostinger SSH box. So the daily schedule is **not set**. hPanel step for Suraj: *hPanel > Websites > aiuseflow.com > Advanced > Cron Jobs > Create* : PHP, command `/usr/bin/php /home/u788467405/seo-tools/generate_sitemap.php --quiet`, schedule Daily 03:00 (every day / every hour 3 / minute 0). Output is in `~/seo-tools/last-run.json`.
* Caveat: `build.py` (repo) rewrites `sitemap.xml` + `robots.txt` on a full build deploy; after any such deploy run the generator once (or let the daily cron do it) and re-add the `Sitemap:` lines. `seo.json` already carries the category fix.
* `~/seo-tools/auto_related_links.py`: dry-run default; `--apply` appends similarity-gated Related-guide links; idempotent (rerun = 0 changes). Not scheduled on purpose (content decision).
* `~/seo-tools/apply_seo_fixes.py`: all one-off patches, idempotent (dry rerun = 0 file changes, verified).
* `/workspace/seo-monitor/check.py` + `README.md`: GSC CSV summary + full crawl (status, noindex, canonical, title/desc incl. duplicates, h1, JSON-LD, alt, internal links, sitemap overlaps), dated report in `/workspace/seo-monitor/reports/`, exit 1 on critical issues. Copy also in the repo. A routine can run it weekly.
* Sitemap edge-cache note: hCDN serves sitemaps with `max-age=3600`, so some edge nodes returned the pre-fix 835-URL `sitemap.xml` until their copy expired (~01:05 IST). Googlebot fetched the new one (GSC reports 752). A crawl started before expiry therefore still shows the 88 overlap URLs; the origin file has none.

## 5. Safety
Backups: server `~/aiuseflow_live_backup_20261204_seo/` and local `/workspace/aiuseflow-backups/seo-2026-12-04/` (183 files each, identical: every changed file in its original state + `changed-files.txt`). Rollback = copy the file back. Not touched: AdSense (`ca-pub-2883658344475339`) code/ads.txt, GA/GTM, consent.js, Ahrefs snippet, msvalidate meta, `_data`, payments/API secrets, Vercel. No emails, tickets or purchases. Byline unchanged.

## 6. Manual steps for Suraj (no API exists)
### Request indexing (URL Inspection > paste URL > "Request indexing"; ~10-12 per day limit). Do in this order
1. https://aiuseflow.com/blog/  2. https://aiuseflow.com/directory/  3. https://aiuseflow.com/categories/  4. https://aiuseflow.com/products.html  5. https://aiuseflow.com/hire-me  6. https://aiuseflow.com/about.html  7. https://aiuseflow.com/tools/  8. https://aiuseflow.com/site-map.html  9. https://aiuseflow.com/agent-skills/  10. https://aiuseflow.com/category/app-builders.html  
Next day: 11. /category/coding-agents.html 12. /category/hosting.html 13. /category/ai-apis.html 14. /blog/best-ai-app-builder-for-beginners.html 15. /blog/best-free-ai-website-builder.html 16. /blog/lovable-vs-bolt-vs-floot.html 17. /blog/floot-review-plans-hosting-guide.html 18. /free-tools.html 19. /alternatives/ 20. /contact.html
(Pages that say "URL is unknown to Google" get discovered fastest this way; "Crawled - currently not indexed" pages need quality/internal-link signals first, the request is a nudge.)
### Other Search Console screens
* **Manual actions**: Search Console > Security & Manual Actions > Manual actions. Expect "No issues detected". (API cannot read it.)
* **Security issues**: same menu > Security issues. Expect "No issues detected".
* **Crawl stats**: Settings > Crawl stats > Open report. Check host status (robots/DNS/server) all green and "By response" ~100% 200/301; note average response time.
* **Page indexing > Validate fix**: Indexing > Pages > pick a reason ("Crawled - currently not indexed", "Discovered - currently not indexed") > "Validate fix" only appears for reasons where something was fixed; the 4 Dec fixes (sitemap overlap, canonicals) do not create a validatable reason, so nothing to validate yet. Re-check in ~7 days.
* **Core Web Vitals / PageSpeed**: Experience > Core Web Vitals (needs enough field data, site is too small right now). PageSpeed Insights API returned HTTP 429 "Queries per day" quota for the shared keyless project, so no lab/field numbers were collected. Run https://pagespeed.web.dev/ for `/`, `/blog/best-ai-app-builders.html`, `/t/lovable.html`, `/tools/qr-code/` (mobile).
* **hPanel cron** (section 4).
* Bing Webmaster Tools: sitemap `https://aiuseflow.com/sitemap.xml` + the three others are discovered via robots.txt; IndexNow already pinged.

## 7. Not done / limits
* GSC inspection covers 147 URLs (6.8%), not all 2,153 (see section 2).
* No cron (not possible over SSH on this plan).
* PSI/CWV not measured (quota); manual steps above.
* `/t/` vs `/tools/` duplicates not canonicalised (decision needed).
* Request-indexing, Validate fix, manual actions, security issues, crawl stats: UI only.
* AdSense: the brief's rule text names `ca-pub-2883658344475339`; nothing was edited and live pages already carry that publisher id (`ca-pub-2883658344475339` appears once on the home page).
