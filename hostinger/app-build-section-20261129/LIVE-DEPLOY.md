# Live deploy: apps-and-websites section (29 Nov 2026, 4:26 PM IST)

Suraj approved going live without a preview review (29 Nov 16:14 IST: "Haan, bina dikhaye homepage live karo").

Only the `#auf-app-build` section HTML and `app-build-c18210923b0b.css` were added to the live homepage. The preview index was not copied.

## Live
- https://aiuseflow.com/#auf-app-build
- `public_html/index.html` MD5 after: `10b76ccef7a66fbd7787b173f7525aa5` (209939 bytes)
- CSS: `public_html/assets/app-build/app-build-c18210923b0b.css`
- Placement: after the Klap/Floot featured-affiliates block, immediately before "Work with AIUseFlow"

## Backups
- Server: `~/aiuseflow_live_backup_20261129_app_build/index.html` (MD5 `fdcca3b23a7e280a43fda38dd893daea`)
- Local: `/workspace/aiuseflow-backups/app-build-live-2026-11-29/` with `ROLLBACK.md`
- Backup taken: 29 Nov 2026, 4:25 PM IST, before any live write

## Checks
- https://aiuseflow.com/ returns 200; not noindex
- Title unchanged: AIUseFlow — AI Tools, Coding Agents & App Builders
- AdSense, Bing, consent.js, Flo, ads.txt, robots.txt, sitemap.xml unchanged
- `G-CBP9BS8996` was already absent from live `index.html` (comment `<!-- Google tag (gtag.js) -->` remains; the ID is in consent.js). Not added or removed.
- Diff vs backup is only the stylesheet link + the section HTML
- Playwright 390/1280: section renders, 6 sample templates, no overflow, mailto works, Flo present
- Screenshots: `/workspace/app-build-section/shots-live/`
