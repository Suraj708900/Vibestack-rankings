# Preview only: apps-and-websites section (29 Nov 2026)

Live site was not touched.

## What was added
A homepage section `#auf-app-build` on **preview.aiuseflow.com only**, placed after the Klap feature and immediately before "Work with AIUseFlow" (just under AI Solutions).

- Headline: AIUseFlow builds professional, high-quality apps and websites for businesses.
- No pricing.
- **Get a quote** button: `mailto:contact@aiuseflow.com?subject=Quote%20for%20an%20app%20or%20website`
- Secondary link to `/contact.html`.
- Gallery of 6 unique CSS/HTML sample-template previews (restaurant, clinic, coaching institute, salon, local shop, portfolio). Labelled "Sample templates" / "Sample template". Note: "These are not client work."
- No photos, no stock images, no fake testimonials, client counts, stats, logos or urgency.

## Preview files changed
- `~/domains/aiuseflow.com/public_html/preview/index.html` (stylesheet link + section HTML)
- `~/domains/aiuseflow.com/public_html/preview/assets/app-build/app-build-c18210923b0b.css` (new)

## Backup
`~/aiuseflow_preview_backup_20261129_app_build/index.html`

To revert preview:

```
cp ~/aiuseflow_preview_backup_20261129_app_build/index.html \
   ~/domains/aiuseflow.com/public_html/preview/index.html
rm -f ~/domains/aiuseflow.com/public_html/preview/assets/app-build/app-build-c18210923b0b.css
```

## Checks
- Preview stays `noindex, nofollow` (meta + `X-Robots-Tag`).
- AdSense `ca-pub-2883658344475339`, Bing `msvalidate.01`, `consent.js` untouched.
- Live `public_html/index.html` checksum unchanged (`fdcca3b23a7e280a43fda38dd893daea`).
- Playwright at 390px and 1280px: layout holds, no new console errors. One pre-existing 404 remains: `/api/business-lead.php?geo=1` (AI Solutions form, not introduced here).
- Screenshots: `/workspace/app-build-section/shots/`
