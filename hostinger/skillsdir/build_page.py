#!/usr/bin/env python3
"""Build /agent-skills/index.html from a site page template (header/footer/head chrome) + the snapshot.
usage: build_page.py TEMPLATE.html SNAPSHOT.json OUT_DIR
Template should be a page of the same variant (preview template -> noindex + staging bar are kept as-is).
Only <title>, description/OG/Twitter text, canonical/og:url, page JSON-LD and <main> are replaced; GA, AdSense,
consent.js and every other head tag are left exactly as in the template."""
import hashlib, html, json, os, re, shutil, sys
tpl_path, snap_path, out = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
s = open(tpl_path, encoding='utf-8').read()
snap = json.load(open(snap_path, encoding='utf-8'))
c = snap['counts']
TITLE = 'Agent Skills Directory: Open-Licensed Claude & AI Agent Skills'
DESC = (f"Browse {c['skills']} open-licensed agent skills (SKILL.md) from {c['repos']} public GitHub repositories. "
        "Search by task, filter by category and check each licence before you use it.")
URL = 'https://aiuseflow.com/agent-skills/'
e = html.escape
def sub1(pat, rep, txt):
    new, n = re.subn(pat, lambda m: rep, txt, count=1, flags=re.S)
    if n != 1: raise SystemExit(f'template pattern not found: {pat}')
    return new
s = sub1(r'<title>.*?</title>', f'<title>{e(TITLE)}</title>', s)
s = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(DESC)}">', s)
s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', s)
for prop, val in (('og:title', TITLE), ('og:description', DESC), ('og:url', URL), ('og:image:alt', TITLE)):
    s = sub1(rf'<meta property="{prop}" content="[^"]*">', f'<meta property="{prop}" content="{e(val)}">', s)
for name, val in (('twitter:title', TITLE), ('twitter:description', DESC)):
    s = sub1(rf'<meta name="{name}" content="[^"]*">', f'<meta name="{name}" content="{e(val)}">', s)
s = re.sub(r'<link rel="alternate" hreflang=[^>]*>', '', s)
s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "CollectionPage", "name": TITLE, "description": DESC, "url": URL, "isPartOf": {"@type": "WebSite", "name": "AIUseFlow", "url": "https://aiuseflow.com/"}},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://aiuseflow.com/"},
    {"@type": "ListItem", "position": 2, "name": "Agent Skills", "item": URL}]}]}
def ver(p): return hashlib.sha1(open(p, 'rb').read()).hexdigest()[:10]
css = os.path.join(HERE, 'assets', 'agent-skills.css'); js = os.path.join(HERE, 'assets', 'agent-skills.js')
head_add = (f'<script type="application/ld+json">{json.dumps(ld, separators=(",", ":"))}</script>'
            f'<link rel="stylesheet" href="/agent-skills/agent-skills.css?v={ver(css)}">')
s = sub1(r'</head>', head_add + '</head>', s)
IMG = '/agent-skills/img/grok-agent-skills-'
CAT_INFO = {
 'development': ('Code review, git, frameworks and everyday programming help.', 'A dark developer desk with two monitors of blurred code and glowing bracket and branch shapes.'),
 'ai-agents': ('Prompts, agent workflows, memory, models and multi-agent teamwork.', 'Small glowing orb-shaped AI agents passing task cards along a network of light.'),
 'tools': ('Handy utilities, CLIs and automations that do one job well.', 'A glowing toolkit tray of digital tools, plugs and switches on a dark workbench.'),
 'content-marketing': ('SEO, copywriting, social posts, video scripts and campaigns.', 'A glowing megaphone sending social post cards and upward arrows across a creator studio.'),
 'data': ('Spreadsheets, SQL, dashboards, charts and data pipelines.', 'A holographic dashboard of charts with data cubes flowing into a glowing database.'),
 'research': ('Literature search, citations, papers and scientific workflows.', 'A lab desk with an open book, a microscope and a glowing DNA helix and molecules.'),
 'devops': ('Deployments, containers, CI/CD, cloud and infrastructure.', 'Glowing server racks linked to clouds by light pipelines, with containers on a loop.'),
 'design': ('UI and UX, frontend styling, slides, diagrams and visuals.', 'A design tablet with wireframe screens, colour swatches and pen-tool curves.'),
 'business': ('Strategy, sales, finance, product management and operations.', 'A dark boardroom table with a glowing roadmap, briefcase, handshake and growth arrow.'),
 'testing': ('Unit and end-to-end tests, QA checks and catching bugs.', 'A magnifying glass over circuit-like code with check marks and a bug caught in a net.'),
 'docs': ('Documentation, READMEs, PDFs, specs and technical writing.', 'Stacks of glowing document pages, an open manual, a fountain pen and folders.'),
 'security': ('Security reviews, secrets, auth and hardening agent setups.', 'A glowing shield with a padlock protecting a small network of nodes.'),
}
def pic(slug, alt, sizes, eager=False, cls=''):
    b = IMG + slug
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{b}-480.webp 480w, {b}-960.webp 960w, {b}-1280.webp 1280w" sizes="{sizes}">'
            f'<img class="{cls}" src="{b}-960.webp" width="960" height="540" alt="{e(alt)}" {load}></picture>')
for c_ in snap['categories']:
    if c_['slug'] not in CAT_INFO: raise SystemExit('no image/blurb for category ' + c_['slug'])
tiles = ''.join(
    f'<button type="button" class="ask-tile" data-cat="{c_["slug"]}" aria-label="{e(c_["label"])}: {c_["count"]} skills">'
    f'{pic(c_["slug"], CAT_INFO[c_["slug"]][1], "(max-width:640px) 46vw, (max-width:1000px) 30vw, 250px")}'
    f'<span class="ask-tile-t"><b>{e(c_["label"])}</b><span>{c_["count"]} skills</span></span></button>'
    for c_ in snap['categories'])
cat_json = json.dumps({k: {'blurb': v[0], 'alt': v[1]} for k, v in CAT_INFO.items()}, ensure_ascii=False).replace('</', '<\\/')
lic_txt = ', '.join(f"{l['label']} ({l['count']})" for l in snap['licenses'])
main = f'''<main>
<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Agent Skills</nav>
<script type="application/json" id="ask-catinfo">{cat_json}</script>
<div class="ask" id="ask-app" data-stars="/agent-skills/stars.php" data-img="{IMG}" data-src="/agent-skills/skills.json?v={ver(snap_path)}">
<section class="ask-hero" aria-labelledby="ask-h">
<figure class="ask-hero-img">{pic('hero', 'A glowing robotic hand arranging floating glass tiles with simple icons for tools, search, design, security, data and code.', '(max-width:900px) 100vw, 520px', eager=True)}<figcaption>Image generated with Grok AI</figcaption></figure>
<div class="ask-hero-copy">
<p class="ask-eyebrow">Agent Skills Directory</p>
<h1 id="ask-h">Open-licensed skills for Claude and AI agents</h1>
<p>Find ready-made SKILL.md skills for coding, research, writing, design and more. Every skill links to its original GitHub folder, and only repositories with a permissive licence are listed.</p>
<div class="ask-stats"><span class="ask-stat"><b>{c['skills']}</b> skills</span><span class="ask-stat"><b>{c['repos']}</b> repositories</span><span class="ask-stat"><b>{c['categories']}</b> categories</span></div>
</div>
</section>
<section class="ask-cats" id="ask-cats" aria-labelledby="ask-cats-h">
<h2 id="ask-cats-h" class="ask-h2">Browse by category</h2>
<div class="ask-tiles">{tiles}</div>
</section>
<section class="ask-banner" id="ask-banner" hidden aria-live="polite">
<figure class="ask-banner-img"><img id="ask-banner-img" src="data:," width="960" height="540" alt="" decoding="async"></figure>
<div class="ask-banner-t"><p class="ask-eyebrow">Category</p><h2 id="ask-banner-h"></h2><p id="ask-banner-p"></p>
<button type="button" class="ask-banner-x" id="ask-banner-x">Show all categories</button></div>
</section>
<div class="ask-bar">
<label class="ask-search" for="ask-q"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>
<input id="ask-q" type="search" placeholder="Search skills, e.g. pdf, testing, seo" autocomplete="off" enterkeyhint="search" maxlength="80" aria-label="Search skills">
<button type="button" id="ask-clear" aria-label="Clear search">×</button></label>
<div class="ask-chips" id="ask-chips" role="group" aria-label="Filter by category"></div>
</div>
<div class="ask-tools"><p class="ask-meta" id="ask-meta" aria-live="polite">Loading skills…</p>
<label class="ask-sort">Sort <select id="ask-sort"><option value="default">Featured mix</option><option value="stars">Most stars</option></select></label></div>
<p class="ask-starsinfo" id="ask-starsinfo"></p>
<div class="ask-grid" id="ask-grid"><noscript><div class="ask-empty">Turn on JavaScript to browse and search the skills.</div></noscript></div>
<button type="button" class="ask-more" id="ask-more" hidden>Show more skills</button>
<aside class="ask-note" aria-label="About this list">
<p><b>Where these skills come from:</b> Skills are listed from public GitHub repositories. Only skills whose repository license explicitly permits reuse (MIT, Apache 2.0, BSD, MPL and similar) are included; each skill belongs to its author and links to its original repository.</p>
<p>We show only each skill’s name, its own short description and its licence. The skill files themselves stay on GitHub. Licences in this list: {e(lic_txt)}. Always read the repository’s LICENSE and review a skill’s files before you install it; AIUseFlow does not test or audit these skills.</p>
<p>Categories are assigned automatically from each skill’s name and description, so a few may be approximate. Star counts are the GitHub stars of the whole repository a skill lives in, so skills from the same repository show the same number.</p>
<p>Images generated with Grok AI.</p>
</aside>
</div>
</main>'''
s = sub1(r'<main>.*?</main>', main, s)
s = sub1(r'</body>', f'<script src="/agent-skills/agent-skills.js?v={ver(js)}" defer></script></body>', s)
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
shutil.copy(css, out); shutil.copy(js, out); shutil.copy(os.path.join(HERE, 'stars.php'), out)
os.makedirs(os.path.join(out, 'img'), exist_ok=True)
for f in os.listdir(os.path.join(HERE, 'img')): shutil.copy(os.path.join(HERE, 'img', f), os.path.join(out, 'img'))
# public snapshot: only the fields the page needs
# display order: round-robin across repositories so the first screen shows variety (order within a repo kept)
from collections import OrderedDict as _OD
_by = _OD()
for x in snap['skills']: _by.setdefault(x['repo'], []).append(x)
_order = []
while any(_by.values()):
    for k in list(_by):
        if _by[k]: _order.append(_by[k].pop(0))
snap = dict(snap, skills=_order)
_stars = json.load(open(os.path.join(HERE, 'repo-stars.snapshot.json')))
pub = {'generated': snap['generated'], 'starsAt': _stars['fetchedAt'], 'repoStars': _stars['stars'], 'counts': c, 'licenses': snap['licenses'], 'categories': snap['categories'],
       'skills': [{k: x[k] for k in ('name', 'description', 'category', 'license', 'licenseLabel', 'repo', 'repoUrl', 'url')} for x in snap['skills']]}
json.dump(pub, open(os.path.join(out, 'skills.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('built', out, c)
