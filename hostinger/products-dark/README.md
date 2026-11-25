# /products.html dark marketplace design (LIVE 2026-11-24 15:53 IST)

Approved by Suraj (voice, 24 Nov 15:40 IST): preview's dark "Everything AI. One Marketplace" design on live /products.html,
with live content and prices unchanged.

- `transform.py`: builds `live/products.html` from the pre-change live file (backup:
  /workspace/aiuseflow-backups/products-dark-2026-11-24/products.html). It swaps in the preview hero, moves the existing
  filters into a sidebar, adds Featured highlights to two cards, adds the scoped stylesheet, and forces dark on this page only.
- `products-dark.css`: scoped to `html.pd-dark`, which only products.html sets. Deployed as `/assets/products-dark/products-dark-<sha12>.css` (versioned file name).
- `test_cand.py`: Playwright checks (route mode = exact bytes against live assets; live mode = real URL).
- Rollback: see /workspace/aiuseflow-backups/ROLLBACK.md (2026-11-24 products dark entry).

## 2026-11-25: LIVE products.html is now LIGHT (homepage-matched)
- `build_light.py` builds `products-light.css` from `products-dark.css` by mapping colours rule by rule, then appends an ALIGN block that copies the homepage's light tokens. Output: `assets/products-light/products-light-<sha12>.css`.
- `live/products-light.html` is the deployed page: the CSS link swapped, the site-light tag added, and the theme scripts set to "light". Future builds: run transform.py, then build_light.py, then apply these same 3 edits. Do not deploy the dark output.
