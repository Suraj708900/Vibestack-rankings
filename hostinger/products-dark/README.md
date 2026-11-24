# /products.html dark marketplace design (LIVE 2026-11-24 15:53 IST)

Approved by Suraj (voice, 24 Nov 15:40 IST): preview's dark "Everything AI. One Marketplace" design on live /products.html,
with live content and prices unchanged.

- `transform.py`: builds `live/products.html` from the pre-change live file (backup:
  /workspace/aiuseflow-backups/products-dark-2026-11-24/products.html). It swaps in the preview hero, moves the existing
  filters into a sidebar, adds Featured highlights to two cards, adds the scoped stylesheet, and forces dark on this page only.
- `products-dark.css`: scoped to `html.pd-dark`, which only products.html sets. Deployed as `/assets/products-dark/products-dark-<sha12>.css` (versioned file name).
- `test_cand.py`: Playwright checks (route mode = exact bytes against live assets; live mode = real URL).
- Rollback: see /workspace/aiuseflow-backups/ROLLBACK.md (2026-11-24 products dark entry).
