# Rollback — preview layout builder (25 Nov 2026)

Preview only. The live docroot was not changed.

Backup directory: `~/aiuseflow_preview_backup_20261125_builder/`
- `index.html` — preview homepage before this job
- `index-before-insert.html` — exact file patched at insert time

To restore the preview homepage and remove the builder:

```
cp -a ~/aiuseflow_preview_backup_20261125_builder/index-before-insert.html \
  ~/domains/aiuseflow.com/public_html/preview/index.html
rm -rf ~/domains/aiuseflow.com/public_html/preview/assets/site-builder
rm -f ~/domains/aiuseflow.com/public_html/preview/api/site-builder-ai.php
```

Assets: `/assets/site-builder/site-builder-8e8203e59b31.css` and `site-builder-7ecbabe2971e.js`
Disabled stub: `/api/site-builder-ai.php` (returns 503, no API key, does not call a paid API)
