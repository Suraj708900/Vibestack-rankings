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

## Transactional email via Resend (preview only, 2026-10-18)
- Code: `hostinger/api/_mail.php` (plain curl to `https://api.resend.com`), used by `contact.php`, `subscribe.php`, `order.php`, `admin.php`. Everything is gated by `MAIL_VIA_RESEND=true` in the private config; production config does not set it, so the live site keeps its old behaviour (contact via PHP mail(), single opt-in, no order emails).
- `preview_variant.py` upserts into `_data/config.php` (chmod 600): `MAIL_VIA_RESEND=true`, `MAIL_FROM='AIUseFlow <noreply@aiuseflow.com>'`, `OWNER_NOTIFY_TO` (kamdevsuraj03@gmail.com for now; env `PREVIEW_OWNER_NOTIFY_TO`), `MAIL_SIGNOFF='Suraj Kumar'`, `MAIL_ALLOW_ONLY` (staging safety: only these recipients get mail; env `PREVIEW_MAIL_ALLOW_ONLY`, edit to `''` to mail everyone), `MAIL_DRY_RUN`, `RESEND_SEGMENT_ID` (segment "VibeStack Newsletter"). The API key is copied from the build env `RESEND_API_KEY` into that private file only; it is never in the repo or any public file. Export it before building.
- Contact: owner notification (reply-to = visitor) + visitor auto-ack (max 1 per address per 24h). Honeypot `website`, timing check, per-IP limits 3/h and 8/day, global daily cap, stored in SQLite first.
- Newsletter: double opt-in. POST stores the address unconfirmed and mails a signed 7-day link (`/api/subscribe?confirm=…`, max 1 mail per address per 10 min, per-IP 5/h, 15/day); the link marks it confirmed and adds the contact to the Resend segment (free tier). Local copy always kept in `subscribers` (confirmed_at, synced).
- Orders: buyer "order received" + owner "verify this payment" on submit; when the order is marked paid in `/admin-orders.html`, the buyer gets the download-link email.
- No reply-to on customer emails (receiving is disabled on aiuseflow.com and contact@ is not confirmed); they point to /contact.html. Log of every attempt (no key): `_data/storage/mail.log`.

## AI Studio: Aiqana + Groq + mock (preview only, 2026-10-22)
- Pages: `/ai/` hub, `/ai/chat` (model picker, history kept in the tab via sessionStorage), `/ai/code` (code prompt, code blocks with Copy), `/ai/builder` (prompt -> one HTML file in `<iframe sandbox="allow-scripts">` via srcdoc, no same-origin; Download + View code). The Chat tab on `/ai-playground` uses the same widget; the Agent tab still uses `/api/chat` (unchanged).
- Built by `hostinger/ai_pages.py` (preview only; prod dist deletes `api/ai.php` + `api/_ai.php`), assets `hostinger/ai/`, API `hostinger/api/ai.php` + `_ai.php`, `.htaccess` gets `^api/ai/?$`.
- Provider switch `AI_PROVIDER` = aiqana | groq | mock; Aiqana errors fall back to the free Groq model. Keys only from `_data/config.php` or env.
- Allowlist (ids + USD/1M prices as returned by GET /v1/models on 2026-10-22): groq-oss-20b (free, anon OK), deepseek-v4.1-flash 0.2/0.8, mimo-v2.6-flash 0.2/0.8, glm-5.3-flash 0.6/2.4, kimi-k2.7-code 1.8/7.2, claude-haiku-4-5 1.8/7.2.
- Protection: login required for Aiqana models; anon per-IP 20/h + 60/day; per-user AI_USER_DAILY premium requests; site-wide daily spend ESTIMATE cap AI_DAILY_SPEND_CAP_USD (default $2; worst case reserved before each call, settled with real usage); max tokens per tool; site request cap CHAT_DAILY_CAP. SQLite `ai_log` stores metadata only (time, hashed user/IP, tool, model, provider, fallback, status, tokens, est. cost, ms), never prompt text.
- Tests: `bash hostinger/tests/run_ai_tests.sh` (mock + fake upstreams, 35 checks). Real smoke: `hostinger/tests/ai_real_smoke.php` (env key, $0.05 cap).
