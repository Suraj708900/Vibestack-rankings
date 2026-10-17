# Staging: preview.aiuseflow.com

Build (local only, nothing is uploaded):  `VARIANT=preview bash hostinger/make_dist.sh`  -> `/workspace/aiuseflow-dist-preview/public_html/`

What the preview variant changes (hostinger/preview_variant.py):
- `.htaccess`: all `https://aiuseflow.com` redirects -> `https://preview.aiuseflow.com`, `X-Robots-Tag: noindex, nofollow, noarchive` on every response, optional Basic-Auth block (commented).
- `robots.txt` = `Disallow: /`; `sitemap.xml` and `ads.txt` removed; every HTML page gets `<meta name="robots" content="noindex, nofollow">`, no AdSense loader, and an orange "PREVIEW (staging)" bar. Canonicals/hreflang keep pointing at https://aiuseflow.com.
- Private data lives inside the preview folder as `_data/` (denied by .htaccess + index.php guards) with its own generated `config.php` (chmod 600, STAGING=true: no emails sent, no analytics logged, fresh secrets), an empty `storage/`, and no paid product zips. Preview never touches production users, orders or messages.
- Production `.htaccess` now returns 404 for `aiuseflow.com/preview/...`, so the staging folder is only reachable on the subdomain.

Owner steps (hPanel):
1. Websites -> aiuseflow.com -> Domains -> Subdomains -> create `preview` (folder `public_html/preview`). SSL -> install the free certificate for preview.aiuseflow.com.
2. Optional: Advanced -> Password Protect Directories -> `public_html/preview`.
3. Upload the CONTENTS of `aiuseflow-dist-preview/public_html/` into `public_html/preview/` (FTP `mirror -R --no-perms`, include dotfiles; keep `_data/config.php` 600).
4. For contact mail on production: create the mailbox contact@aiuseflow.com (Emails -> Mailboxes), enable DKIM, then set CONTACT_TO / CONTACT_FROM in the live `_data/config.php` (or keep the defaults).

Files the live site was missing on 2026-10-17 (now asserted by make_dist.sh): t/harbor.html, t/harmonai.html, t/have-i-been-trained.html, assets/logos/cursor.png, assets/logos/custompod-io.png (+ new favicon.ico, favicon.svg, apple-touch-icon.png).
