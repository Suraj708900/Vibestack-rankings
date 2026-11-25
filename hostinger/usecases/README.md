# Preview-only rotating use-case cards (25 Nov 2026, 16:32 IST)

PREVIEW ONLY. The live site was not touched.

## Assets
- CSS: `/assets/usecases/usecases-d0cd5815b4b6.css`
- JS: `/assets/usecases/usecases-a1608bd3d6c1.js`
- Tag (one insertion before `</head>`):
  `<link rel="stylesheet" href="/assets/usecases/usecases-d0cd5815b4b6.css" data-usecases><script src="/assets/usecases/usecases-a1608bd3d6c1.js" defer data-usecases></script>`
- Existing Klap logo copied into preview only: `/assets/logos/klap-label.svg` (already on live; was missing from the preview logos folder).

## Placement
- Homepage: after the hero / smart-tool-finder block, before the Featured Klap section.
- Tool, blog, Agent Skills and other pages: immediately before `footer.ft`.
- Pages with no footer (newsletter issues, preview `products.html`): at the end of `body`.
- On `/t/<slug>.html`, the card for that tool is omitted.

## Cards (internal /t/ links only; all 200 on preview)
1. Turn a YouTube video into Shorts, with Klap — `/t/klap.html`
2. Turn an idea into an app, with Lovable — `/t/lovable.html` (Floot has a live `/t/floot.html` but that page is not on preview, 404)
3. Build a website using AI, with 10Web — `/t/10web.html`
4. Turn a prompt into a presentation, with Gamma — `/t/gamma.html`
5. Create a talking avatar video, with HeyGen — `/t/heygen.html`
6. Generate a voiceover in seconds, with ElevenLabs — `/t/elevenlabs.html`
7. Write and ship code faster, with Cursor — `/t/cursor.html`
8. Automate work across your apps, with n8n — `/t/n8n.html`

## Backup and rollback
- Backup: `~/aiuseflow_preview_backup_20261125_usecases/` (HTML tarball taken before the tag was added, plus `files.txt`, inject/remove scripts).
- Rollback: see ROLLBACK.md
