# aiuseflow.com on Hostinger Premium (Apache/LiteSpeed + PHP 8.3, no Node)

Built from branch `hostinger-php` of github.com/Suraj708900/Vibestack-rankings with
`hostinger/make_dist.sh` (static build runs with `SITE_BASE=https://aiuseflow.com`; the Vercel build is unchanged).

## 1. Folder layout on the server

Hostinger puts each domain at `/home/<uXXXXXXX>/domains/aiuseflow.com/`. Upload so it looks like this:

```
domains/aiuseflow.com/
├── public_html/            <- contents of ./public_html (web root)
│   ├── .htaccess           clean URLs, /go/* + /api/* -> PHP, HTTPS, caching, 404, deny rules
│   ├── 404.html
│   ├── index.html, *.html, blog/, tools/, t/, category/, img/, data/ ...
│   └── api/                PHP port of the Vercel functions
│       ├── .htaccess       denies _lib.php / _boot.php
│       ├── _boot.php, _lib.php
│       └── subscribe.php track.php stats.php auth.php account.php interest.php order.php admin.php download.php go.php
└── private/                <- contents of ./private (NOT web-accessible: sibling of public_html)
    ├── .htaccess           "Require all denied" (defence in depth)
    ├── config.php          YOU CREATE THIS from config.sample.php (chmod 600)
    ├── config.sample.php
    ├── products/*.zip      paid downloads (11 zips)
    └── storage/            created/filled at runtime: users/*.json, orders/*.json, vs.sqlite (events, interest, rate limits)
```

The PHP code finds the private dir automatically at `../private` relative to `public_html`
(fallbacks: env `VS_PRIVATE_DIR`, or `public_html/_private/` which `.htaccess` also denies).
`private/storage` must be writable by PHP (on Hostinger the FTP user = PHP user, so 755/700 dirs are fine).

`dev/router.php` is only for local `php -S` testing; do not upload it.

## 2. config.php (fill on the server only, never commit)

Copy `private/config.sample.php` to `private/config.php` and fill:

| key | value |
|---|---|
| `AUTH_SECRET` | >= 32 random chars (signs session cookies and download links). `php -r 'echo bin2hex(random_bytes(32)),"\n";'` |
| `ADMIN_TOKEN` | >= 24 random chars; paste into /admin-orders.html when prompted (sent as `Authorization: Bearer`). |
| `RESEND_API_KEY` | Resend full-access API key (newsletter contacts + order emails). |
| `RESEND_AUDIENCE_ID` | Resend audience id for /api/subscribe. |
| `RESEND_FROM` | e.g. `AIUseFlow <orders@aiuseflow.com>` once aiuseflow.com is verified in Resend; leave `''` until then (admin "mark paid" still returns the link to copy manually). |
| `SITE_URL` | `https://aiuseflow.com` (base of emailed download links). |

Reusing the Vercel `AUTH_SECRET` is optional; there are no real user accounts to migrate.

Then: `chmod 600 private/config.php`.

## 3. Upload with lftp (password from env, never typed on the command line)

```bash
export HOSTINGER_FTP_USER='u123456789'          # hPanel -> Files -> FTP Accounts
export HOSTINGER_FTP_HOST='ftp.aiuseflow.com'   # or the IP shown in hPanel
read -rs HOSTINGER_FTP_PASSWORD && export HOSTINGER_FTP_PASSWORD

cd /workspace/aiuseflow-dist
lftp -e "set ftp:ssl-allow yes; set ssl:verify-certificate no; set net:max-retries 3; \
  mirror -R --parallel=8 --only-newer --verbose --exclude-glob .DS_Store public_html domains/aiuseflow.com/public_html; \
  mirror -R --parallel=4 --only-newer --verbose --exclude-glob storage/ --exclude-glob config.php private domains/aiuseflow.com/private; \
  bye" \
  -u "$HOSTINGER_FTP_USER","$HOSTINGER_FTP_PASSWORD" "$HOSTINGER_FTP_HOST"
```

lftp also reads the password from `LFTP_PASSWORD` with `--env-password`; equivalent:
`LFTP_PASSWORD="$HOSTINGER_FTP_PASSWORD" lftp --env-password -u "$HOSTINGER_FTP_USER" "$HOSTINGER_FTP_HOST" -e "..."`.

Notes:
- If the FTP account is rooted directly at `public_html`, replace `domains/aiuseflow.com/public_html` with `.`
  and upload `private/` via hPanel File Manager to `domains/aiuseflow.com/private` (it must sit outside public_html).
- Do not use `--delete` on the private mirror: it would wipe runtime `storage/`.
- Create `config.php` in hPanel File Manager (or upload it once separately) so it is never part of a repeatable sync.
- `ssl:verify-certificate no` is only needed if Hostinger's FTP cert does not match the hostname; prefer `yes`.

## 4. After upload

1. hPanel -> Advanced -> PHP Configuration: PHP 8.3, extensions `curl`, `pdo_sqlite`, `mbstring` enabled (default on Premium).
2. hPanel -> Security -> SSL: install the free SSL for aiuseflow.com (the .htaccess forces HTTPS + redirects www -> apex).
3. Smoke test:
   ```bash
   curl -sI https://aiuseflow.com/ | head -1                       # 200
   curl -sI https://aiuseflow.com/privacy | head -1                # 200 (clean URL)
   curl -sI https://aiuseflow.com/go/bolt | grep -i location       # affiliate/official URL
   curl -s  https://aiuseflow.com/api/auth/me                      # {"user":null}
   curl -s  "https://aiuseflow.com/api/stats?days=1"               # "stored":true
   curl -sI https://aiuseflow.com/api/_lib.php | head -1           # 403
   ```
4. Place a test order on /checkout.html, mark it paid on /admin-orders.html, open the link, confirm the zip downloads.
5. Search Console: add the aiuseflow.com property and submit https://aiuseflow.com/sitemap.xml.

## Rebuilding

`cd <repo> && git checkout hostinger-php && hostinger/make_dist.sh /workspace/aiuseflow-dist /workspace/products`
(keeps an existing `private/config.php` in the dist folder; never overwrites server storage when lftp excludes `storage/`).

## 2026-10-22: products feature published live (targeted FTP)
Commits 3aa8be8 + 5a0ebcc only. Live products.html and /product/*.html were built by patching the LIVE chrome (header/footer/head) with only the product
parts, so unapproved preview changes (i18n, owner page, contact, consent, Resend, footer) did NOT go live. .htaccess: only the /product/<slug>.html ->
api/product_page.php rewrite and `product` in the /api list were added. sitemap.xml: 11 /product/ URLs appended. Backup + rollback:
/workspace/aiuseflow-backups/products-live-2026-10-22/ROLLBACK.md. Note: a future full prod build needs PRODUCT_ENGAGE=1 PRODUCT_ASSET_BASE=https://aiuseflow.com.
