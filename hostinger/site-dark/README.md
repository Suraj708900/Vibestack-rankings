# Site-wide premium dark theme (PREVIEW ONLY, 2026-11-24 16:40 IST)
Requested by Suraj (voice 16:03-16:05 IST). Not live; live needs his separate yes.
- `site-dark.css` -> deployed as `/assets/site-dark/site-dark-<sha12>.css` (immutable-safe name).
- `inject.py SRC OUT`: one pass, idempotent. Adds `class="sd-dark"` to <html> and, before </head>, the stylesheet link plus a tiny inline script
  that forces data-theme=dark (MutationObserver keeps it dark). No other bytes change (verified by diff on all 1,743 pages).
- Skipped: products.html (already dark design), admin*, backup/staging dirs (seo-final-qa-*, smart-tools-v4, products-pricing-v1, ...), Google verification file.
- Preview backup: server ~/aiuseflow_preview_backup_20261124_sitewide_dark/preview-html.tgz, local /workspace/aiuseflow-backups/preview-sitewide-dark-2026-11-24/.
- Rollback (preview): `cd ~/domains/aiuseflow.com/public_html/preview && tar xzf ~/aiuseflow_preview_backup_20261124_sitewide_dark/preview-html.tgz && rm -rf assets/site-dark`.
