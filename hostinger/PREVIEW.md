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

## EEA cookie banner + Google Consent Mode v2 (preview only for now)
- Files: `hostinger/consent/consent.js` (banner, copied to `/consent.js`), `hostinger/consent/geo.php` (copied to `/api/geo.php`), consent snippet in `hostinger/ga_tag.py`. Enabled by `GA_CONSENT=1`, which `make_dist.sh` sets automatically for `VARIANT=preview` only.
- `<head>` (before any gtag config): `gtag('consent','default', {...all 4 denied, region:[EU-27 + IS/LI/NO + GB/CH], wait_for_update:500})`, then a stored choice (`localStorage.aiuf_consent` or cookie `aiuf_consent`) is re-applied with `gtag('consent','update',...)`. Non-EEA regions keep Google's default (granted).
- Country: `/api/geo.php` reads Hostinger GeoIP (`GeoIPEnable On` is prepended to `.htaccess`), `CF-IPCountry` or other CDN headers; unknown -> browser timezone `Europe/*`. `?cc=DE` / `?cc=IN` override only when `_data/config.php` has `STAGING=true`.
- Local test: `php -S 127.0.0.1:8080 -t /workspace/aiuseflow-dist-preview/public_html /workspace/aiuseflow-dist-preview/dev/router.php`, open `http://127.0.0.1:8080/?cc=DE` (banner) or `?cc=IN` (no banner). Reset: clear localStorage key `aiuf_consent` + cookie `aiuf_consent`. Reopen: footer "Cookie settings" or `#cookie-settings`.
- Production (prepared, NOT deployed): `GA_CONSENT=1 SITE_BASE=https://aiuseflow.com hostinger/make_dist.sh` puts the same consent snippet before the live GA config on every page.
