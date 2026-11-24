#!/usr/bin/env python3
"""Build /agent-skills/ (main page + one static detail page per skill) from a site page template + the snapshot.
usage: build_page.py TEMPLATE.html SNAPSHOT.json OUT_DIR
- TEMPLATE: a page of the same variant (preview template -> noindex meta + staging bar are kept as they are). Only <title>,
  description/OG/Twitter, canonical/og:url, hreflang, page JSON-LD and <main> are replaced; GA, AdSense, consent.js and all
  other head tags stay exactly as in the template.
- Inputs next to this file: assets/, img/ (Grok AI category photos), img/logos/ + owners.json (GitHub avatars, fetch_logos.py),
  repo-stars.snapshot.json (saved star counts), stars.php (live stars), htaccess.agent-skills (cache headers).
- Writes OUT_DIR/index.html, OUT_DIR/<owner>-<skill>/index.html, skills.json, assets, img/, .htaccess, and
  OUT_DIR/../agent-skills-sitemap-fragment.xml (for merging into the LIVE sitemap at go-live; not uploaded).
No dates are written into JSON-LD (site rule). Skill text = SKILL.md frontmatter name + description only."""
import hashlib, html, json, os, re, shutil, sys
from collections import OrderedDict, defaultdict
tpl_path, snap_path, out = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = open(tpl_path, encoding='utf-8').read()
snap = json.load(open(snap_path, encoding='utf-8'))
owners = json.load(open(os.path.join(HERE, 'owners.json'), encoding='utf-8'))
stars = json.load(open(os.path.join(HERE, 'repo-stars.snapshot.json')))
report_p = os.path.join(HERE, 'agent-skills.report.json')
lic_files = {r['repo']: r.get('licenseFile') for r in json.load(open(report_p)).get('repos', [])} if os.path.exists(report_p) else {}
c = snap['counts']
SITE = 'https://aiuseflow.com'; BASE = '/agent-skills/'; URL = SITE + BASE
e = html.escape
def ver_bytes(b): return hashlib.sha1(b).hexdigest()[:10]
def ver(p): return ver_bytes(open(p, 'rb').read())
def sub1(pat, rep, txt):
    new, n = re.subn(pat, lambda m: rep, txt, count=1, flags=re.S)
    if n != 1: raise SystemExit(f'template pattern not found: {pat}')
    return new
def ldjson(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'
def fmt(n):
    if n is None: return ''
    def t(x, d): v = f'{x:.{d}f}'; return v[:-2] if v.endswith('.0') else v
    if n >= 1_000_000: return t(n / 1e6, 0 if n >= 10_000_000 else 1) + 'M'
    if n >= 1000: return t(n / 1e3, 0 if n >= 100_000 else 1) + 'k'
    return str(n)
def slugify(s): return re.sub(r'-{2,}', '-', re.sub(r'[^a-z0-9]+', '-', s.lower())).strip('-')[:70].strip('-')

CSS = os.path.join(HERE, 'assets', 'agent-skills.css'); JS = os.path.join(HERE, 'assets', 'agent-skills.js')
DJS = os.path.join(HERE, 'assets', 'agent-skill-detail.js')
OG_IMG = SITE + BASE + 'img/grok-agent-skills-hero-1280.webp'

def page(title, desc, canon, lds, main, js_tags, og_alt):
    s = TPL
    s = sub1(r'<title>.*?</title>', f'<title>{e(title)}</title>', s)
    s = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', s)
    s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', s)
    for prop, val in (('og:title', title), ('og:description', desc), ('og:url', canon), ('og:image', OG_IMG), ('og:image:alt', og_alt)):
        s = sub1(rf'<meta property="{prop}" content="[^"]*">', f'<meta property="{prop}" content="{e(val)}">', s)
    for name, val in (('twitter:title', title), ('twitter:description', desc), ('twitter:image', OG_IMG)):
        s = sub1(rf'<meta name="{name}" content="[^"]*">', f'<meta name="{name}" content="{e(val)}">', s)
    s = re.sub(r'<link rel="alternate" hreflang=[^>]*>', '', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    head_add = ''.join(ldjson(x) for x in lds) + f'<link rel="stylesheet" href="{BASE}agent-skills.css?v={ver(CSS)}">'
    s = sub1(r'</head>', head_add + '</head>', s)
    s = sub1(r'<main>.*?</main>', main, s)
    s = sub1(r'</body>', js_tags + '</body>', s)
    return s

# ---------- skills: owner, slug, page URL, logo, stars ----------
by_repo = OrderedDict()
for x in snap['skills']: by_repo.setdefault(x['repo'], []).append(x)
order = []
while any(by_repo.values()):  # round-robin across repositories so the first screen shows variety
    for k in list(by_repo):
        if by_repo[k]: order.append(by_repo[k].pop(0))
used = set(); skills = []
for x in order:
    owner = x['repo'].split('/')[0]
    folder = x['path'].rsplit('/', 2)[-2] if '/' in x['path'] else x['name']
    base = slugify(owner) + '-' + (slugify(x['name']) or slugify(folder) or 'skill')
    slug, i = base, 2
    while slug in used: slug, i = f'{base}-{i}', i + 1
    used.add(slug)
    o = owners.get(owner, {})
    skills.append(dict(x, owner=owner, ownerName=o.get('name') or owner, ownerType=o.get('type'),
                       logo=(BASE + 'img/' + o['logo']) if o.get('logo') else None, slug=slug, page=BASE + slug + '/',
                       stars=stars['stars'].get(x['repo'])))
cats = snap['categories']; CAT_LABEL = {k['slug']: k['label'] for k in cats}
IMG = BASE + 'img/grok-agent-skills-'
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
for k in cats:
    if k['slug'] not in CAT_INFO: raise SystemExit('no image/blurb for category ' + k['slug'])
def pic(slug, alt, sizes, eager=False):
    b = IMG + slug
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{b}-480.webp 480w, {b}-960.webp 960w, {b}-1280.webp 1280w" sizes="{sizes}">'
            f'<img src="{b}-960.webp" width="960" height="540" alt="{e(alt)}" {load}></picture>')
def initials(o): return (re.sub(r'[^A-Za-z0-9]', '', o)[:2] or '?').upper()
def logo_html(sk, size=40, eager=False):
    alt = f"{sk['ownerName']} logo"
    if not sk['logo']: return f'<span class="ask-logo ask-logo-fb" style="width:{size}px;height:{size}px" role="img" aria-label="{e(alt)}">{e(initials(sk["owner"]))}</span>'
    load = 'decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<span class="ask-logo" style="width:{size}px;height:{size}px" data-initials="{e(initials(sk["owner"]))}">'
            f'<img src="{sk["logo"]}" width="{size}" height="{size}" alt="{e(alt)}" {load}></span>')
SPDX_URL = lambda s: f'https://spdx.org/licenses/{s}.html'
def gh_ok(u): return u if u.startswith('https://github.com/') else None

POPULAR = 50_000  # 'Popular repo' badge: repository has at least this many GitHub stars (honest, stated on the page)
def card_html(sk, hl=False):
    pop = ('<span class="ask-pop" title="This repository has 50k+ GitHub stars">🔥 Popular repo</span>'
           if sk['stars'] is not None and sk['stars'] >= POPULAR else '')
    st = (f'<a class="ask-stars" href="{e(sk["repoUrl"])}" target="_blank" rel="nofollow noopener" data-repo="{e(sk["repo"])}" '
          f'title="{sk["stars"]:,} GitHub stars (whole repository)" aria-label="{e(sk["repo"])}: {sk["stars"]:,} GitHub stars for the repository">★ {fmt(sk["stars"])}</a>') if sk['stars'] is not None else ''
    return (f'<article class="ask-card{" ask-card-hl" if hl else ""}"><div class="ask-top"><span class="ask-cat">{e(CAT_LABEL.get(sk["category"], sk["category"]))}</span>'
            f'{pop}<span class="ask-lic" title="Repository licence (SPDX: {e(sk["license"])})">{e(sk["licenseLabel"])}</span></div>'
            f'<div class="ask-head">{logo_html(sk)}<h3><a href="{sk["page"]}">{e(sk["name"])}</a></h3></div>'
            f'<p>{e(sk["description"])}</p><div class="ask-repo"><span>{e(sk["repo"])}</span>{st}</div>'
            f'<div class="ask-links"><a class="p" href="{sk["page"]}">Skill details</a>'
            f'<a class="s" href="{e(sk["url"])}" target="_blank" rel="nofollow noopener" aria-label="View {e(sk["name"])} on GitHub">GitHub</a></div></article>')

# ---------- public JSON ----------
os.makedirs(out, exist_ok=True)
pub = {'starsAt': stars['fetchedAt'], 'repoStars': stars['stars'], 'counts': c, 'licenses': snap['licenses'], 'categories': cats,
       'skills': [{k: sk[k] for k in ('name', 'description', 'category', 'license', 'licenseLabel', 'repo', 'repoUrl', 'url', 'owner', 'ownerName', 'logo', 'page')} for sk in skills]}
pub_bytes = json.dumps(pub, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
open(os.path.join(out, 'skills.json'), 'wb').write(pub_bytes)
JSON_V = ver_bytes(pub_bytes)  # cache-bust: hash of the exact public file

# ---------- FAQ (facts about the format and this list only) ----------
lic_txt = ', '.join(f"{l['label']} ({l['count']} skills)" for l in snap['licenses'])
FAQ = [
 ('What is an agent skill?', 'An agent skill is a folder with a SKILL.md file. The file starts with a short name and description, followed by instructions (and sometimes scripts or reference files) that an AI agent such as Claude can load when a task needs them.'),
 ('How do I install a skill from this list?', 'Open the skill on GitHub, read its files and licence, then copy the skill folder into the skills folder your agent uses (for Claude Code that is ~/.claude/skills/ or a project’s .claude/skills/). Some repositories also offer their own install command in their README.'),
 ('Can I use these skills for free?', f'Every skill here comes from a repository with a permissive open-source licence ({lic_txt}). These licences allow reuse, including commercial use, as long as you keep the licence and copyright notice. Always check the repository’s LICENSE file.'),
 ('Are these skills safe to install?', 'AIUseFlow does not test or audit these skills. A skill can include scripts that run on your computer, so read the SKILL.md and every file in the folder before you install it.'),
 ('How was this list built?', f'We scanned public GitHub repositories that contain SKILL.md files and kept only repositories whose licence (checked with the GitHub licence API) is permissive. Skills with their own non-permissive licence were left out. The list has {c["skills"]} skills from {c["repos"]} repositories. We copy only each skill’s name and short description and link to the original folder.'),
 ('What do the star counts mean?', 'The star count is the number of GitHub stars of the whole repository a skill lives in, so skills from the same repository share one number. It is refreshed from GitHub about once an hour.'),
 ('How are categories chosen?', 'Categories are assigned automatically from keywords in each skill’s name and description, so a few may be approximate.'),
]
faq_html = ''.join(f'<details class="faq-item"><summary><h3>{e(q)}</h3></summary><p>{e(a)}</p></details>' for q, a in FAQ)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

# ---------- main page ----------
TITLE = f'Agent Skills Directory: {c["skills"]} Open-Licensed Claude Skills (SKILL.md)'
DESC = (f"Browse {c['skills']} free, open-licensed agent skills for Claude and AI agents from {c['repos']} GitHub repositories. "
        "Search by task, filter by category, compare licences and stars.")
tiles = ''.join(
    f'<button type="button" class="ask-tile" data-cat="{k["slug"]}" aria-label="{e(k["label"])}: {k["count"]} skills">'
    f'{pic(k["slug"], CAT_INFO[k["slug"]][1], "(max-width:640px) 46vw, (max-width:1000px) 30vw, 250px")}'
    f'<span class="ask-tile-t"><b>{e(k["label"])}</b><span>{k["count"]} skills</span></span></button>' for k in cats)
cat_json = json.dumps({k: {'blurb': v[0], 'alt': v[1]} for k, v in CAT_INFO.items()}, ensure_ascii=False).replace('</', '<\\/')
first_cards = ''.join(card_html(sk) for sk in skills[:24])
# Top starred: highest repository stars (saved copy), max 2 skills per repository, 8 skills
_top, _per = [], defaultdict(int)
for sk in sorted([x for x in skills if x['stars'] is not None], key=lambda x: -x['stars']):
    if _per[sk['repo']] >= 2: continue
    _per[sk['repo']] += 1; _top.append(sk)
    if len(_top) >= 8: break
top_html = ''.join(card_html(sk, hl=True) for sk in _top)
main_ld = [
 {"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLE, "description": DESC, "url": URL, "inLanguage": "en",
  "isPartOf": {"@type": "WebSite", "name": "AIUseFlow", "url": SITE + "/"},
  "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMG, "caption": "Image generated with Grok AI"},
  "mainEntity": {"@type": "ItemList", "name": "Open-licensed agent skills", "numberOfItems": len(skills),
                 "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + sk['page'], "name": sk['name']} for i, sk in enumerate(skills)]}},
 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
   {"@type": "ListItem", "position": 2, "name": "Agent Skills", "item": URL}]},
 faq_ld]
main = f'''<main>
<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Agent Skills</nav>
<script type="application/json" id="ask-catinfo">{cat_json}</script>
<div class="ask" id="ask-app" data-stars="{BASE}stars.php" data-img="{IMG}" data-src="{BASE}skills.json?v={JSON_V}">
<section class="ask-hero" aria-labelledby="ask-h">
<figure class="ask-hero-img">{pic('hero', 'A glowing robotic hand arranging floating glass tiles with simple icons for tools, search, design, security, data and code.', '(max-width:900px) 100vw, 520px', eager=True)}<figcaption>Image generated with Grok AI</figcaption></figure>
<div class="ask-hero-copy">
<p class="ask-eyebrow">Agent Skills Directory</p>
<h1 id="ask-h">Open-licensed skills for Claude and AI agents</h1>
<p>Find ready-made SKILL.md skills for coding, research, writing, design and more. Every skill links to its original GitHub folder, and only repositories with a permissive licence are listed.</p>
<div class="ask-stats"><span class="ask-stat"><b>{c['skills']}</b> skills</span><span class="ask-stat"><b>{c['repos']}</b> repositories</span><span class="ask-stat"><b>{c['categories']}</b> categories</span></div>
</div>
</section>
<section class="ask-intro" aria-labelledby="ask-what">
<h2 id="ask-what" class="ask-h2">What are agent skills?</h2>
<p>An agent skill is a small folder with a <code>SKILL.md</code> file: a name, a one-line description and instructions that an AI agent such as Claude loads when a task needs them. This directory lists {c['skills']} skills from {c['repos']} public GitHub repositories. Each one comes from a repository with a permissive licence ({e(lic_txt)}), and each links to its original folder.</p>
</section>
<section class="ask-cats" id="ask-cats" aria-labelledby="ask-cats-h">
<h2 id="ask-cats-h" class="ask-h2">Browse by category</h2>
<div class="ask-tiles">{tiles}</div>
</section>
<section class="ask-top-sec" id="ask-topstar" aria-labelledby="ask-top-h">
<h2 id="ask-top-h" class="ask-h2"><span class="ask-h2-ic" aria-hidden="true">★</span> Top starred skills</h2>
<p class="ask-sub">Skills from the GitHub repositories with the most stars (at most 2 per repository). Stars belong to the whole repository, not the single skill.</p>
<div class="ask-grid">{top_html}</div>
</section>
<section class="ask-banner" id="ask-banner" hidden aria-live="polite">
<figure class="ask-banner-img"><img id="ask-banner-img" src="data:," width="960" height="540" alt="" decoding="async"></figure>
<div class="ask-banner-t"><p class="ask-eyebrow">Category</p><h2 id="ask-banner-h">Category</h2><p id="ask-banner-p"></p>
<button type="button" class="ask-banner-x" id="ask-banner-x">Show all categories</button></div>
</section>
<section aria-labelledby="ask-all-h">
<h2 id="ask-all-h" class="ask-h2">All skills</h2>
<div class="ask-bar">
<label class="ask-search" for="ask-q"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>
<input id="ask-q" type="search" placeholder="Search skills, e.g. pdf, testing, seo" autocomplete="off" enterkeyhint="search" maxlength="80" aria-label="Search skills">
<button type="button" id="ask-clear" aria-label="Clear search">×</button></label>
<div class="ask-chips" id="ask-chips" role="group" aria-label="Filter by category"></div>
</div>
<div class="ask-tools"><p class="ask-meta" id="ask-meta" aria-live="polite">Showing 24 of {len(skills)} skills</p>
<label class="ask-sort">Sort <select id="ask-sort"><option value="default">Featured mix</option><option value="stars">Most stars</option></select></label></div>
<p class="ask-starsinfo" id="ask-starsinfo">★ = GitHub stars of the whole repository.</p>
<div class="ask-grid" id="ask-grid">{first_cards}</div>
<button type="button" class="ask-more" id="ask-more">Show more skills</button>
</section>
<section class="ask-faq" aria-labelledby="ask-faq-h">
<h2 id="ask-faq-h" class="ask-h2">Agent skills FAQ</h2>
{faq_html}
</section>
<aside class="ask-note" aria-label="About this list">
<p><b>Where these skills come from:</b> Skills are listed from public GitHub repositories. Only skills whose repository license explicitly permits reuse (MIT, Apache 2.0, BSD, MPL and similar) are included; each skill belongs to its author and links to its original repository.</p>
<p>We show only each skill’s name, its own short description and its licence. The skill files themselves stay on GitHub. Always read the repository’s LICENSE and review a skill’s files before you install it; AIUseFlow does not test or audit these skills. Owner logos are the owners’ public GitHub avatars. “Popular repo” marks repositories with 50,000 or more GitHub stars.</p>
<p>Images generated with Grok AI.</p>
</aside>
</div>
</main>'''
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(
    page(TITLE, DESC, URL, main_ld, main, f'<script src="{BASE}agent-skills.js?v={ver(JS)}" defer></script>', 'Agent Skills Directory on AIUseFlow'))

# ---------- detail pages ----------
by_owner = defaultdict(list); by_cat = defaultdict(list)
for sk in skills: by_owner[sk['owner']].append(sk); by_cat[sk['category']].append(sk)
def mini(lst):
    return '<ul class="ask-mini">' + ''.join(f'<li>{logo_html(x, 28)}<a href="{x["page"]}">{e(x["name"])}</a></li>' for x in lst) + '</ul>'
for sk in skills:
    d = os.path.join(out, sk['slug']); os.makedirs(d, exist_ok=True)
    canon = SITE + sk['page']; cat = CAT_LABEL.get(sk['category'], sk['category'])
    lf = lic_files.get(sk['repo'])
    lic_link = f'https://github.com/{sk["repo"]}/blob/HEAD/{lf}' if lf else sk['repoUrl']
    title = f"{sk['name']}: Agent Skill by {sk['owner']} ({sk['licenseLabel']}) | AIUseFlow"
    desc = sk['description'] if len(sk['description']) <= 155 else sk['description'][:152].rstrip(' ,.;:') + '…'
    answer = (f'<b>{e(sk["name"])}</b> is an agent skill by <b>{e(sk["ownerName"])}</b>, published in the {e(sk["repo"])} GitHub repository under the {e(sk["licenseLabel"])} licence.'
              + (f' Its own description says: “{e(sk["description"])}”' if sk['description'] else ''))
    st = (f'<span class="ask-stars" data-repo="{e(sk["repo"])}" title="GitHub stars of the whole repository">★ <span data-n>{fmt(sk["stars"])}</span></span>'
          f' <span class="ask-starsnote" data-note>GitHub stars (repository, saved copy)</span>') if sk['stars'] is not None else ''
    same_owner = [x for x in by_owner[sk['owner']] if x is not sk][:6]
    same_cat = [x for x in by_cat[sk['category']] if x is not sk and x['owner'] != sk['owner']][:6]
    author = {"@type": sk['ownerType'] if sk['ownerType'] in ('Person', 'Organization') else ('Person' if sk['ownerType'] == 'User' else 'Organization'),
              "name": sk['ownerName'], "url": f"https://github.com/{sk['owner']}"}
    lds = [
      {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": sk['name'], "description": sk['description'], "url": canon,
       "codeRepository": sk['repoUrl'], "sameAs": sk['url'], "license": SPDX_URL(sk['license']), "author": author,
       "programmingLanguage": "Markdown", "isPartOf": {"@type": "CollectionPage", "name": "Agent Skills Directory", "url": URL},
       **({"image": SITE + sk['logo']} if sk['logo'] else {})},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Agent Skills", "item": URL},
        {"@type": "ListItem", "position": 3, "name": sk['name'], "item": canon}]}]
    main = f'''<main>
<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="{BASE}">Agent Skills</a> › {e(sk['name'])}</nav>
<div class="ask ask-detail" id="ask-detail" data-stars="{BASE}stars.php" data-repo="{e(sk['repo'])}">
<article class="ask-dcard">
<div class="ask-dhead">{logo_html(sk, 64, eager=True)}<div><p class="ask-eyebrow ask-cat">{e(cat)} · Agent skill</p><h1>{e(sk['name'])}</h1>
<p class="ask-by">by <a href="https://github.com/{e(sk['owner'])}" target="_blank" rel="nofollow noopener">{e(sk['ownerName'])}</a></p></div></div>
<p class="ask-answer">{answer}</p>
<div class="ask-links"><a class="p" href="{e(sk['url'])}" target="_blank" rel="nofollow noopener">View skill on GitHub</a><a class="s" href="{e(sk['repoUrl'])}" target="_blank" rel="nofollow noopener">Repository</a></div>
<h2 class="ask-h2">Skill facts</h2>
<dl class="ask-facts">
<dt>Owner</dt><dd>{e(sk['ownerName'])} (<a href="https://github.com/{e(sk['owner'])}" target="_blank" rel="nofollow noopener">@{e(sk['owner'])}</a>)</dd>
<dt>Repository</dt><dd><a href="{e(sk['repoUrl'])}" target="_blank" rel="nofollow noopener">{e(sk['repo'])}</a> {st}</dd>
<dt>Licence</dt><dd><a href="{e(lic_link)}" target="_blank" rel="nofollow noopener">{e(sk['licenseLabel'])}</a> (repository licence, SPDX: {e(sk['license'])})</dd>
<dt>Category</dt><dd><a href="{BASE}?cat={sk['category']}">{e(cat)}</a> (assigned automatically)</dd>
<dt>File</dt><dd><code>{e(sk['path'])}</code></dd>
</dl>
<h2 class="ask-h2">Before you install</h2>
<p>Read the SKILL.md and every file in the skill folder on GitHub, and keep the licence notice if you copy it. AIUseFlow does not test or audit this skill; it only lists its name, its own description and a link to the original repository.</p>
</article>
{('<section><h2 class="ask-h2">More skills from ' + e(sk['ownerName']) + '</h2>' + mini(same_owner) + '</section>') if same_owner else ''}
{('<section><h2 class="ask-h2">More ' + e(cat) + ' skills</h2>' + mini(same_cat) + '</section>') if same_cat else ''}
<p class="ask-back"><a href="{BASE}">← All {c['skills']} agent skills</a></p>
</div>
</main>'''
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
        page(title, desc, canon, lds, main, f'<script src="{BASE}agent-skill-detail.js?v={ver(DJS)}" defer></script>', f"{sk['name']} by {sk['owner']}"))

# ---------- assets, images, headers, sitemap fragment ----------
for f in (CSS, JS, DJS, os.path.join(HERE, 'stars.php')): shutil.copy(f, out)
shutil.copy(os.path.join(HERE, 'htaccess.agent-skills'), os.path.join(out, '.htaccess'))
shutil.copytree(os.path.join(HERE, 'img'), os.path.join(out, 'img'), dirs_exist_ok=True)
frag = ['<?xml version="1.0" encoding="UTF-8"?>', '<!-- Agent Skills: merge these <url> entries into the FRESH live sitemap.xml at go-live (keep the 6 /newsletter/ URLs). -->',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', f'  <url><loc>{URL}</loc></url>']
frag += [f'  <url><loc>{SITE}{sk["page"]}</loc></url>' for sk in skills]
frag.append('</urlset>')
open(os.path.join(os.path.dirname(os.path.abspath(out)), 'agent-skills-sitemap-fragment.xml'), 'w').write('\n'.join(frag) + '\n')
print('built', out, c, 'detail pages:', len(skills), 'json v', JSON_V)
