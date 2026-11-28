# Live deploy 28 Nov 2026, ~13:50–14:03 IST

Approved by Suraj ("Live kar do", 28 Nov 13:43 IST). Live docroot only; not pushed; Vercel untouched.

1. Homepage title on live `index.html`: title, og:title, og:image:alt, twitter:title, WebPage.name → `AIUseFlow — AI Tools, Coding Agents & App Builders`. Description and og:site_name/WebSite.name unchanged. No noindex.
2. CSS `site-light-f299596f54db.css` swapped on 2171 public pages (from `site-light-caec73aedea9.css`). JS `sd-mq-9eba5c8488ab.js` on live index.html. No homepage markup changes were needed (13 rows already had `data-sd-mq`; Show more already outside the track). Use-case card CSS rules are inert: no live page has `auf-uc-card`.
3. Flo: uploaded `api/flo-chat.php`, `api/flo-sites.json`, `assets/flo/flo-6b4a860f29a2.js`; swapped the Flo script on 2177 public pages. Rate limit 20/min and `Cache-Control: no-store, private` kept.
4. ChatArena spam removed from the tool page, automation-agents listing, search-index, directory JSON indexes, go-directory official URL, and flo-kb.json. `/go/chatarena` now 302s to `/`.

Backup: `~/aiuseflow_live_backup_20261128_four/live-before-four.tgz` and `/workspace/aiuseflow-backups/live-2026-11-28/`.
Rollback: see `/workspace/aiuseflow-backups/live-2026-11-28/ROLLBACK.md`.
Excluded from swaps: preview, .private, bot, public_html, workspace, tmp, vendor, v2.
