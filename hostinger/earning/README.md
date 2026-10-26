Draft earning pages (PREVIEW ONLY, 26 Oct 2026). Not part of make_dist.sh; production is unchanged.
- build_pages.py: `python3 build_pages.py template-preview-refund.html dist` -> dist/ai-website-audit.html, dist/hire-me.html
- Uploaded by hand to FTP %2Fpreview/ (no remote file existed before). Forms post to /api/contact (subject general, message prefixed "[... enquiry]").
- test_pages.py: Playwright desktop+mobile, /api/contact mocked (no real message sent).
- affiliate-kit.md: application kit. Price "Starting from ₹299" is a DRAFT placeholder awaiting Suraj.

## Creators MVP (preview only, DRAFT, noindex)
Pages: /creators/, /creators/sell, /creators/guidelines (built by `python3 build_creators.py template-preview-refund.html dist`).
API: api/creators.php. GET returns only approved listings. POST stores a submission as *pending* in _data/storage/creators/pending/. Spam checks: same-origin, JSON only, honeypot, a 5 s timing check and IP rate limits. Links must be https. It rejects PAN, IFSC and bank account numbers. It sends no email and handles no payments.
Approval (no SSH): download _data/storage/creators/ by FTP, then run
`php creators_admin.php --dir=<_data> list|show ID|approve ID|reject ID|unpublish ID` (`--sponsored` goes before the command), then upload listings.json back.
Tests: `BASE=... MOCK=1 SHOTS=/workspace/earning/shots /workspace/shotvenv/bin/python3 test_creators.py` (MOCK intercepts POSTs).
