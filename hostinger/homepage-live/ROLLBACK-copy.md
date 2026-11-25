# AIUseFlow live rollback: snapshot 2026-10-17

PRIVATE: this folder contains `_data/config.php` (AUTH_SECRET, ADMIN_TOKEN), user/order JSON and vs.sqlite.
Never commit it, upload it to Drive/GitHub, or serve it. Folder perms are 700, files 600.

## What is in the snapshot
| item | value |
|---|---|
| Source | FTP 91.108.107.137:21 (passive), user `u788467405.devsu1900`; FTP root = web root of aiuseflow.com |
| Taken | 2026-10-17, 13:55–14:18 IST (UTC+5:30) via `lftp mirror --parallel=4 / live-2026-10-17/` |
| Build live at the time | branch `hostinger-php`, commits 0b293ff + 0c3dbd0 |
| Mirror dir | `/workspace/aiuseflow-backups/live-2026-10-17/` (4,421 files, 57 dirs, 104,871,387 bytes ≈ 100 MiB) |
| Archive | `/workspace/aiuseflow-backups/live-2026-10-17.tar.gz` (82,641,032 bytes) |
| Archive sha256 | `0f2d103951b813f8b70737262a473beeb59ca9fceff3988b89407fe1080e8b5a` (also in `.tar.gz.sha256`) |
| Per-file manifest | `live-2026-10-17.MANIFEST.sha256` (sha256 of all 4,421 files) |
| Verified | the remote `find` after the mirror listed 4,419 files, all of them present locally. The 2 extra local files are `_data/storage/vs.sqlite-wal`/`-shm`, captured while SQLite was live. |

Private/runtime parts: `_data/config.php`, `_data/config.sample.php`, `_data/products/*.zip` (11 paid products),
`_data/storage/{vs.sqlite,users/,orders/}`, `.private/config.json` (Hostinger's own hPanel file; leave it alone).

## 0. Check the archive first
```bash
cd /workspace/aiuseflow-backups
sha256sum -c live-2026-10-17.tar.gz.sha256
# if the mirror dir is gone, re-extract it:
tar -xzf live-2026-10-17.tar.gz          # -> live-2026-10-17/
(cd live-2026-10-17 && sha256sum -c --quiet ../live-2026-10-17.MANIFEST.sha256)
```

## 1. Restore the site code/content (the usual rollback). Runtime data is not touched.
This puts every public file back exactly as it was. The command does NOT delete files added since.
It also leaves out the runtime data that has changed since the snapshot (sqlite, users, orders), so new signups, orders and events are kept.
```bash
cd /workspace/aiuseflow-backups/live-2026-10-17
LFTP_PASSWORD="$HOSTINGER_FTP_PASSWORD" lftp --env-password -u u788467405.devsu1900 -p 21 91.108.107.137 -e "
  set ftp:passive-mode on; set ftp:ssl-allow no; set net:max-retries 3; set net:timeout 30;
  mirror -R --no-perms --parallel=4 --verbose=1 \
     --exclude-glob _data/storage/ --exclude-glob _data/storage/** \
     --exclude-glob .private/ --exclude-glob .private/** \
     ./ /;
  bye"
```
**Always keep `--no-perms`.** The local copy is locked to 700/600 for privacy, and without that flag lftp would chmod the live dirs to 700 and the files to 600, which can break serving. Live perms are 755 for dirs and 644 for files.
Tested 2026-10-17 14:2x IST with `--dry-run` (it lists, changes nothing): live matched the snapshot, nothing needed uploading, and the excludes kept `_data/storage` and `.private` out of the plan.
Note: lftp `mirror -R` without `--only-newer` re-uploads any file whose size or mtime differs. Files keep their snapshot mtimes.

### 1b. Full rollback, also removing files added after the snapshot (dangerous)
Add `--delete` only after a dry run, and keep the same excludes so runtime storage and Hostinger's `.private` are never deleted:
```bash
# dry run: lists what would be uploaded/deleted, changes nothing
LFTP_PASSWORD="$HOSTINGER_FTP_PASSWORD" lftp --env-password -u u788467405.devsu1900 -p 21 91.108.107.137 -e "
  set ftp:passive-mode on; set ftp:ssl-allow no;
  mirror -R --no-perms --dry-run --delete --exclude-glob _data/storage/ --exclude-glob _data/storage/** \
     --exclude-glob .private/ --exclude-glob .private/** ./ /; bye"
# if the list looks right, run it again without --dry-run
```

## 2. Restore runtime data (only if data was corrupted or lost)
This sets accounts, orders and analytics back to the 2026-10-17 state and loses everything written after it. Take a fresh backup of the live `_data/storage` first.
```bash
# a) fresh copy of the current live storage
LFTP_PASSWORD="$HOSTINGER_FTP_PASSWORD" lftp --env-password -u u788467405.devsu1900 -p 21 91.108.107.137 -e "
  set ftp:passive-mode on; set ftp:ssl-allow no; mirror /_data/storage /workspace/aiuseflow-backups/storage-before-restore-$(date +%F-%H%M); bye"
# b) restore. Upload vs.sqlite together with its -wal/-shm, or first checkpoint locally:
python3 -c "import sqlite3;c=sqlite3.connect('live-2026-10-17/_data/storage/vs.sqlite');c.execute('PRAGMA wal_checkpoint(TRUNCATE)');c.close()"   # optional: merges the WAL into the main file (do it on a COPY of the snapshot dir)
LFTP_PASSWORD="$HOSTINGER_FTP_PASSWORD" lftp --env-password -u u788467405.devsu1900 -p 21 91.108.107.137 -e "
  set ftp:passive-mode on; set ftp:ssl-allow no;
  mirror -R --no-perms --verbose=1 live-2026-10-17/_data/storage /_data/storage; bye"
```
Skip the `*.tmp` files in `storage/users` and `storage/orders`. They are leftovers from interrupted atomic writes.

## 3. Config only
If only `config.php` was broken: `put live-2026-10-17/_data/config.php -o /_data/config.php` in the same lftp session, then `chmod 600 /_data/config.php`.

## 4. Smoke test after any restore (use ?cb= to bypass the hCDN cache)
```bash
for p in / /directory/ /t/cursor.html /tools/cursor.html /blog/ /about /privacy /terms /disclaimer /sitemap.xml /robots.txt /ads.txt /api/stats; do
  printf '%-22s %s\n' "$p" "$(curl -s -o /dev/null -w '%{http_code}' "https://aiuseflow.com$p?cb=$(date +%s)")"; done
# all should be 200; these should be 403:
for p in /_data/config.php /_data/storage/vs.sqlite /api/_lib.php; do curl -s -o /dev/null -w "$p %{http_code}\n" "https://aiuseflow.com$p"; done
```
If pages look stale, purge the CDN cache: hPanel → Websites → aiuseflow.com → Performance → CDN → Flush cache.

## tools-2026-10-30
Live backup: tools-2026-10-30/live (MANIFEST.sha256). Restore: cd tools-2026-10-30/live && tar cf - data directory recently-added.html feed.xml sitemap-tools.xml sitemap.xml | ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 "cd domains/aiuseflow.com/public_html && tar xf -"; then delete t/{hob,spec-first,sectr,storerouter}.html.

## 2026-10-31 footer owner/location removal
Removed " · Owned by Suraj Kumar · Patna City, Bihar, India" from footer (.ft-bot) in 2068 live files (incl. i18n/en.json foot.owner).
Backup: /workspace/aiuseflow-backups/footer-owner-2026-10-31/live-files.tgz (list: filelist.txt)
Rollback: cat live-files.tgz | ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && tar xzf -'
Repo: news-1600/wt hostinger-php commit 9e85695 (i18n foot.owner).

## SEO batch 6 go-live (2026-10-31)
Backup of pre-deploy live files: /workspace/aiuseflow-backups/seo6-live-2026-10-31/ (sitemap.xml + blog/*.html, 9 files).
Rollback: cd that dir && tar cf - sitemap.xml blog | ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'tar xf - -C ~/domains/aiuseflow.com/public_html'

## Advertise page go-live (2026-10-31, ~18:50–19:00 IST)
Backups: /workspace/aiuseflow-backups/advertise-live-2026-10-31/ (featured.html, sitemap.xml, privacy.html, preview-privacy.html, adv-footer-backup-20261031.tgz = 2,187 footer-patched pages + featured/sitemap/privacy, adv-footer-files.txt). Server copy: ~/adv-footer-backup-20261031.tgz, ~/adv-footer-files.txt
SSH="ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137"; R=domains/aiuseflow.com/public_html; B=/workspace/aiuseflow-backups/advertise-live-2026-10-31
# 1. Remove live advertise page (back to 404):
$SSH "rm -f $R/advertise.html"
# 2. Restore footer links on all 2,187 pages (exact reverse of the patch, safe even if routines rebuilt pages):
$SSH "cd $R && xargs -d '\n' sed -i 's#<a href=\"/advertise.html\">Advertise / Get featured</a>#<a href=\"/featured.html\">Advertise / Get featured</a>#' < ~/adv-footer-files.txt"
#    (or full restore from tar — overwrites any newer routine edits:  $SSH "cd $R && tar xzf ~/adv-footer-backup-20261031.tgz")
# 3. Restore featured.html:   $SSH "cat > $R/featured.html" < $B/featured.html
# 4. Sitemap: remove the one added line (keeps newer routine URLs):
$SSH "sed -i '\#<loc>https://aiuseflow.com/advertise.html</loc>#d' $R/sitemap.xml"
# 5. Preview privacy:          $SSH "cat > $R/preview/privacy.html" < $B/preview-privacy.html
# 6. Preview mail allowlist (earlier task): $SSH "cp -p ~/config.preview.bak-20261031 $R/preview/_data/config.php"
# Live privacy.html and .htaccess were NOT changed.

## 2026-10-31 (19:45 IST) Advertise go-live with AI advisor + server inquiry form
Backups: /workspace/aiuseflow-backups/advertise-live-2026-10-31b/ (advertise.html, privacy.html, sitemap.xml, featured.html — pre-change live)
Server-side private backup (contains secrets, never download/print): ~/adv-live-backup-20261031b/ (config.php, advertise.html, privacy.html), chmod 700.
Rollback (SSH="ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137"):
  # page + privacy
  $SSH 'f=domains/aiuseflow.com/public_html/advertise.html; cat > $f.tmp && mv $f.tmp $f' < /workspace/aiuseflow-backups/advertise-live-2026-10-31b/advertise.html
  $SSH 'f=domains/aiuseflow.com/public_html/privacy.html; cat > $f.tmp && mv $f.tmp $f' < /workspace/aiuseflow-backups/advertise-live-2026-10-31b/privacy.html
  # config (removes ADVERTISE_API/ADVERTISE_MAIL/MAIL_FROM/ADVERTISE_NOTIFY_TO and the Resend key) + endpoint
  $SSH 'cd ~/domains/aiuseflow.com/public_html && cp -p ~/adv-live-backup-20261031b/config.php _data/config.php && chmod 600 _data/config.php && rm -f api/advertise.php'
  # quick off-switch only: set 'ADVERTISE_API' => false in _data/config.php (endpoint 404s; page JS falls back to mailto on fetch failure)

## 2026-10-31 20:05 IST — Nav "More" dropdown fix LIVE
Backup: /workspace/aiuseflow-backups/nav-more-live-2026-10-31/live-before.tgz (live style.min.css, site.min.js + the 2195 HTML files referencing them, paths relative to ~/domains/aiuseflow.com/public_html). New files in ./new/.
Rollback (restores old CSS/JS and all old ?v= strings exactly):
  scp -i ~/.ssh/hostinger_ed25519 -P 65002 /workspace/aiuseflow-backups/nav-more-live-2026-10-31/live-before.tgz u788467405@91.108.107.137:/tmp/
  ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && tar xzf /tmp/live-before.tgz'
  (Note: restores those pages to their 20:05 state; pages edited later by routines would be reverted too — alternatively only restore style.min.css site.min.js and sed ?v=e877414890->feebbbf1db, ?v=5ad6315f63->71b415d0e9.)
Preview rollback: nav-more-preview-2026-10-31/server-preview-before.tgz -> extract in public_html/preview/.

## Tools run 2026-11-02 18:00 IST (Winch, CiteLLM, Kilasec, CodeConnect, Corollary) — commit d73207c
Uploaded file list: /workspace/aiuseflow-backups/tools-2026-11-02-1800/uploaded-files.txt
Rollback: re-upload pre-change copies from /workspace/aiuseflow-backups/tools-2026-11-02-1800/live/ (directory/*.html, recently-added.html, feed.xml, sitemap-tools.xml, search-index.json, data/directory-index.json, data/go-directory.json):
  cd /workspace/aiuseflow-backups/tools-2026-11-02-1800/live && tar cf - directory recently-added.html feed.xml sitemap-tools.xml search-index.json data/directory-index.json data/go-directory.json | ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd domains/aiuseflow.com/public_html && tar xf -'
then delete new files: t/{winch,citellm,kilasec,codeconnect,corollary}.html, assets/logos/<same>.png, img/photos/b-<same>-{480,960,1600}.webp. Repo: git revert d73207c.

## 2026-11-24 ~02:40 IST: Five explainer blog posts LIVE (commit 7f421bd on hostinger-php, not pushed)
Posts: blog/{what-is-an-ai-agent,agentic-ai-vs-generative-ai,what-is-rag-in-ai,how-to-write-ai-prompts,what-is-an-llm}.html + img/photos/grok-<slug>-cover-{480,960,1280}.webp
Backups (pre-change live blog/index.html, sitemap.xml, credits.html): server ~/aiuseflow_live_backup_20261124_five_blog_posts_b/ ; local /workspace/aiuseflow-backups/blog5b-2026-11-24/live-before/ (SHA256SUMS)
Rollback: cd /workspace/aiuseflow-backups/blog5b-2026-11-24/live-before && tar cf - blog/index.html sitemap.xml credits.html | ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && tar xf -'
then delete the 5 posts and 15 webps above on the server. Repo: git revert 7f421bd.

## 2026-11-24 ~15:46 IST: Agent Skills directory LIVE at /agent-skills/ (500 detail pages; commit see hostinger-php log "Agent Skills live")
Changed on live: NEW public_html/agent-skills/ (index, 500 <owner>-<skill>/index.html, skills.json, css/js, stars.php, img/, img/logos/, .htaccess);
sitemap.xml (831 -> 1338 URLs: +501 agent-skills, +6 /newsletter/ URLs restored); site.min.js (appended "aiuf-agent-skills-link" snippet: More-menu + footer link).
Stars cache: ~/aiuseflow-cache/agent-skills-live/stars.json (preview stars.php only reads it).
Backups: server ~/aiuseflow_live_backup_20261124_agent_skills_live/ (sitemap.xml, site.min.js, site.js, robots.txt, NOTE.txt: agent-skills absent before);
local /workspace/aiuseflow-backups/agent-skills-live-2026-11-24/ (same + *.deployed copies).
Rollback: ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && cp -a ~/aiuseflow_live_backup_20261124_agent_skills_live/sitemap.xml ~/aiuseflow_live_backup_20261124_agent_skills_live/site.min.js . && rm -rf agent-skills ~/aiuseflow-cache/agent-skills-live'
(then purge Hostinger CDN cache). Preview copy: public_html/preview/agent-skills (backups ~/aiuseflow_preview_backup_20261124_agent_skills*). Repo: git revert the agent-skills commits.

## 2026-11-24 15:53 IST: /products.html dark 'Everything AI. One Marketplace' design LIVE (commit f8e25c2 on hostinger-php, not pushed)
Changed on server: public_html/products.html (replaced); NEW public_html/assets/products-dark/products-dark-55341b4be020.css (nothing else references it). Homepage, shared CSS/JS, ads.txt, robots, .htaccess untouched.
Backups (pre-change products.html + store css/js, product-engage.js, style.min.css, motion/professional css, .htaccess, SHA256SUMS): server ~/aiuseflow_live_backup_20261124_products_dark/ ; local /workspace/aiuseflow-backups/products-dark-2026-11-24/
Pre-change products.html sha256 374caae3837844fbb595d428b5fd52c902cf74e809033d5b2e6184e45c084062 ; first deploy 1c5f3b45…, final (15:58 IST, site.min.js?v=f364d85a30) 8c911e785e3679552c04f8484b737a71bcc3e4e6d5c3aa58747ca87a05a33e95
Rollback (one command, server-side copy):
  ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cp -p ~/aiuseflow_live_backup_20261124_products_dark/products.html ~/domains/aiuseflow.com/public_html/products.html.tmp && mv ~/domains/aiuseflow.com/public_html/products.html.tmp ~/domains/aiuseflow.com/public_html/products.html'
Optional cleanup after rollback: rm ~/domains/aiuseflow.com/public_html/assets/products-dark/products-dark-55341b4be020.css. Repo: git revert 187caf0 f8e25c2.


## 2026-11-24 ~16:05 IST: site.min.js ?v= bump 5ad6315f63 -> f364d85a30 (Agent Skills nav link)
- Live: sed-only `s#/site.min.js?v=5ad6315f63#/site.min.js?v=f364d85a30#g` on 2,111 served HTML files (list: files-to-change.txt). products.html skipped (other executor already uses f364d85a30). `.private/` copies untouched.
- Backup: server ~/aiuseflow_live_backup_20261124_sitejs_version/ (affected-html-before.tgz, files.txt, files-to-change.txt); local /workspace/aiuseflow-backups/sitejs-version-2026-11-24/
- Rollback: `cd ~/domains/aiuseflow.com/public_html && xargs -d "\n" sed -i "s#/site\.min\.js?v=f364d85a30#/site.min.js?v=5ad6315f63#g" < ~/aiuseflow_live_backup_20261124_sitejs_version/files-to-change.txt` (or restore the tgz, excluding products.html).

## 2026-11-25 ~16:15 IST: LIVE light theme (10Web style), site-wide
Approved by Suraj (voice, 25 Nov 16:03 IST). The theme tag (CSS /assets/site-light/site-light-3d499931dae6.css plus an inline light script) was added to 2,170 live pages, and the product showcase was added to the homepage hero. products.html, admin pages, the Google verification file, redirect stubs and the head-less product stubs were not touched.
Backup: server ~/aiuseflow_live_backup_20261125_light/live-html.tgz (all 2,221 HTML files, taken before the change), files.txt, changed-files.txt; local copy in /workspace/aiuseflow-backups/live-light-2026-11-25/.
UNDO (one line; restores only the 2,170 changed pages):
  ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && tar xzf ~/aiuseflow_live_backup_20261125_light/live-html.tgz -T ~/aiuseflow_live_backup_20261125_light/changed-files.txt'
The CSS files in /assets/site-light/ can stay; nothing references them after the undo.

## 2026-11-25 ~23:15 IST: LIVE /products.html dark -> light (homepage-matched)
Approved by Suraj (voice 16:23 and 23:04 IST). Changes are theme-only: the CSS link now points to /assets/products-light/products-light-d3ee89e83a8d.css, the site-light theme tag was added, and the 3 theme switches went from "dark" to "light". The products-dark CSS is still on the server.
Backup: ~/aiuseflow_live_backup_20261125_products_light/products-live-2300.tgz (products.html, assets/products-dark, assets/products-smart); local copy in /workspace/aiuseflow-backups/products-light-2026-11-25/2300/.
UNDO: ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && tar xzf ~/aiuseflow_live_backup_20261125_products_light/products-live-2300.tgz products.html'

## 2026-11-25 preview: AI Solutions headline + contrast + orbit + products ring (PREVIEW only)
- Backups: ~/aiuseflow_preview_backup_20261125_headline/preview-before-headline.tgz (before ai-sol), ~/aiuseflow_preview_backup_20261125_orbit/preview-before-orbit.tgz (before orbit/ring, CSS 873710ebb218)
- Rollback orbit/ring: ssh ... 'cd ~/domains/aiuseflow.com/public_html/preview && tar xzf ~/aiuseflow_preview_backup_20261125_orbit/preview-before-orbit.tgz && sed -i s/site-light-d6e1ae074737/site-light-873710ebb218/ ~/aiuseflow_preview_backup_20261125_light/switch_theme.py'
- Rollback all incl. headline: same with ~/aiuseflow_preview_backup_20261125_headline/preview-before-headline.tgz

## 2026-11-25 ~23:55 IST preview: shared card marquee (13 rows) + 2 products in homepage products row (PREVIEW only)
- Backup: ~/aiuseflow_preview_backup_20261125_marquee/preview-before-marquee.tgz (1,743 html, CSS d6e1ae074737) + switch_theme.py copy
- Rollback: ssh ... 'cd ~/domains/aiuseflow.com/public_html/preview && tar xzf ~/aiuseflow_preview_backup_20261125_marquee/preview-before-marquee.tgz && cp ~/aiuseflow_preview_backup_20261125_marquee/switch_theme.py ~/aiuseflow_preview_backup_20261125_light/switch_theme.py'

## 2026-11-25 ~23:57 IST LIVE: homepage changes (Klap/white text CSS, headline, contrast, orbit, ring, marquee rows, 6 products, builder)
- Backup: ~/aiuseflow_live_backup_20261125_homepage/live-before-homepage.tgz (2,450 live html incl. index.html, free-tools.html); local: /workspace/aiuseflow-backups/homepage-live-2026-11-25/
- Rollback (restores all 2,450 pages exactly, removes new assets):
  ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html && tar xzf ~/aiuseflow_live_backup_20261125_homepage/live-before-homepage.tgz && rm -rf assets/site-builder api/site-builder-ai.php assets/site-light/site-light-caec73aedea9.css assets/site-light/sd-mq-da39bb2ffa64.js'
