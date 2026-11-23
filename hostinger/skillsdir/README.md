# Agent Skills directory (`/agent-skills/`), PREVIEW ONLY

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
