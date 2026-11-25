# Site-wide premium dark theme (PREVIEW ONLY, 2026-11-24 16:40 IST)
Requested by Suraj (voice 16:03-16:05 IST). Not live; live needs his separate yes.
- `site-dark.css` -> deployed as `/assets/site-dark/site-dark-<sha12>.css` (immutable-safe name).
- `inject.py SRC OUT`: one pass, idempotent. Adds `class="sd-dark"` to <html> and, before </head>, the stylesheet link plus a tiny inline script
  that forces data-theme=dark (MutationObserver keeps it dark). No other bytes change (verified by diff on all 1,743 pages).
- Skipped: products.html (already dark design), admin*, backup/staging dirs (seo-final-qa-*, smart-tools-v4, products-pricing-v1, ...), Google verification file.
- Preview backup: server ~/aiuseflow_preview_backup_20261124_sitewide_dark/preview-html.tgz, local /workspace/aiuseflow-backups/preview-sitewide-dark-2026-11-24/.
- Rollback (preview): `cd ~/domains/aiuseflow.com/public_html/preview && tar xzf ~/aiuseflow_preview_backup_20261124_sitewide_dark/preview-html.tgz && rm -rf assets/site-dark`.

## 25 Nov polish (preview only)
- CSS now `site-dark-6a8f68e746da.css` (swapped by sed in the 1,743 preview pages). Homepage hero gets an `<aside class="sd-showcase">`:
  4 real products with real prices (Prompt Library ₹149, Learning Kit ₹199, Business Toolkit ₹499, Vibe Coding Starter Kit ₹599). Shown on desktop only.
- Backup: ~/aiuseflow_preview_backup_20261125_polish/preview-sitedark-polish-20261125-1600.tgz (the 1,743 pages and the old CSS, before the change).
- Rollback: unpack that file inside preview/ (the old site-dark-163b7b8641fe.css is still on the server).
