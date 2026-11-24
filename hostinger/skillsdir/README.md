# Agent Skills directory (`/agent-skills/`): preview + LIVE (live since 2026-11-24, Suraj approved 15:40 IST)

Static page listing open-licensed agent skills (SKILL.md) from public GitHub repos. No runtime API calls, no keys on the server.

Build (on the box):
```
SNAPSHOT_HTTP_CACHE=/workspace/skillsdir/httpcache PER_REPO=20 MAX_SKILLS=500 \
  python3 hostinger/skillsdir/build_skills_snapshot.py /workspace/skillsdir/agent-skills.json
python3 hostinger/skillsdir/build_page.py <preview template page, e.g. preview faq.html> /workspace/skillsdir/agent-skills.json OUT/agent-skills
```
Deploy: upload `OUT/agent-skills/` (index.html, skills.json, agent-skills.css, agent-skills.js) into `public_html/preview/agent-skills/`.
`make_dist.sh` does NOT include it, so the live site is untouched until Suraj approves.

Source + licence rules (build_skills_snapshot.py):
- Candidates: `candidate_repos.txt` (curated well-known collections + GitHub repo search: topic:claude-skills, topic:agent-skills, name matches), in order.
- Repo licence: `GET /repos/{r}` SPDX id must be permissive (MIT, MIT-0, Apache-2.0, BSD-2/3-Clause, MPL-2.0, ISC, Unlicense, 0BSD, CC0-1.0, Zlib, BSL-1.0 ...) AND `GET /repos/{r}/license` must return the LICENSE file with the same SPDX id.
- Skipped: no licence, NOASSERTION/other, GPL/AGPL/LGPL, CC-BY-SA/NC/ND or anything else; forks/archived; aggregator repos (awesome-*, *registry*, *directory*, *-hub, marketplace).
- Per skill: a LICENSE* file in the skill folder must read as permissive; a `license:` frontmatter field must name a permissive licence; needs frontmatter `name` + `description`; English/Latin-script descriptions only; SKILL.md in dot folders (.claude/, .agents/, .github/) and test/example/template folders skipped (repo-internal); max PER_REPO per repo.
- Only name + description (trimmed to 220 chars) are kept. SKILL.md bodies are never copied.

Category rule (`categorize`): keyword regexes per category (CATEGORY_RULES); hits in the skill name x3, folder path x2, description x1; highest score wins, ties go to the earlier category (Security, Testing & QA, DevOps & Cloud, Data & Analytics, Research, Design & UX, Content & Marketing, Business, Docs & Writing, Development, AI & Agents); no hit -> Tools & Utilities.

## Build + deploy (both variants, separate from make_dist.sh)
```
python3 hostinger/skillsdir/fetch_logos.py SNAPSHOT.json          # owner avatars -> img/logos/ (once; skips existing)
python3 hostinger/skillsdir/build_page.py PREVIEW_TEMPLATE.html SNAPSHOT.json OUT_PREVIEW/agent-skills   # template: preview faq.html (noindex + ribbon)
python3 hostinger/skillsdir/build_page.py LIVE_TEMPLATE.html    SNAPSHOT.json OUT_LIVE/agent-skills      # template: FRESH live faq.html (AdSense/consent as live)
```
Upload OUT_*/agent-skills/ to public_html/preview/agent-skills/ or public_html/agent-skills/ (include .htaccess). `agent-skills-sitemap-fragment.xml` is written next to OUT dir.
- Page parts: hero (unchanged), "What are agent skills?", category photo tiles (Grok AI, one per category), Top starred (8, max 2 per repo, by saved repo stars),
  All skills (search, chips, sort, 24 cards pre-rendered for no-JS/SEO), FAQ (FAQPage JSON-LD), note. JSON-LD: CollectionPage+ItemList(500), BreadcrumbList, FAQPage;
  detail pages: SoftwareSourceCode + BreadcrumbList. No dates in JSON-LD.
- "Popular repo" badge = repository with >= 50,000 GitHub stars (stated on the page).
- Cache: .htaccess -> HTML/JSON no-cache; css/js (always ?v=<content hash>) 1 year immutable; webp 30 days. skills.json ?v= = hash of the public file.
- Stars: stars.php (live copy) calls api.github.com anonymously at most once/hour into ~/aiuseflow-cache/agent-skills-live/stars.json; the preview copy only reads it
  (one shared server IP, 60 req/h anonymous limit). Saved counts in skills.json are the fallback.
- Nav: live site.min.js has an appended snippet (nav-link.snippet.js) adding "Agent Skills" to the More menu and footer Explore. site.min.js?v= did not change,
  so the Hostinger CDN / browsers serve the old copy until the CDN cache is purged (hPanel > Performance > CDN > Flush cache) or expires.

## Go-live checklist (done 2026-11-24)
1. Merge agent-skills-sitemap-fragment.xml into a FRESH live sitemap.xml copy; keep every existing URL and the 6 /newsletter/ URLs (restore them if missing).
2. Live template = live page (no noindex, no staging bar); canonicals already point to https://aiuseflow.com/agent-skills/...
3. robots.txt: /agent-skills/ is not disallowed (checked).
4. Menu link via site.min.js snippet; back up sitemap.xml + site.min.js first; ROLLBACK.md entry.
