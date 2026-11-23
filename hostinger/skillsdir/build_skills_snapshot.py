#!/usr/bin/env python3
"""Build the static Agent Skills snapshot (data/agent-skills.json) from public GitHub repos.

Run on the box (never on the server):  python3 hostinger/skillsdir/build_skills_snapshot.py OUT.json
Auth: uses the box's `gh auth token` in memory only (never printed or written). No keys ship with the site.

Rules (documented on purpose, see README.md):
- Repo licence from GET /repos/{r} (SPDX id) AND GET /repos/{r}/license must return a LICENSE file.
- Include only permissive SPDX ids (PERMISSIVE). Skip: no licence, NOASSERTION/other, copyleft (GPL/AGPL/LGPL...),
  non-commercial / no-derivatives CC, anything else.
- Per skill: if the skill folder has its own LICENSE* file it must read as permissive; if the SKILL.md frontmatter has a
  `license:` field it must name a permissive licence. Otherwise the skill is skipped.
- Only frontmatter `name` + `description` are kept (trimmed). SKILL.md bodies are never copied.
- Aggregator repos (awesome-*, *registry*, *directory*, *-hub) are skipped so copies of other authors' skills are not re-listed.
"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error, urllib.parse
from collections import Counter, OrderedDict

OUT = sys.argv[1] if len(sys.argv) > 1 else 'agent-skills.json'
CANDIDATES = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), 'candidate_repos.txt')
PER_REPO = int(os.environ.get('PER_REPO', '25'))
MAX_SKILLS = int(os.environ.get('MAX_SKILLS', '600'))
API_DELAY, RAW_DELAY = 0.6, 0.3
TOKEN = subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True).stdout.strip()
UA = 'AIUseFlow-skills-snapshot (+https://aiuseflow.com/contact.html)'

PERMISSIVE = {'MIT', 'MIT-0', 'Apache-2.0', 'BSD-2-Clause', 'BSD-3-Clause', 'MPL-2.0', 'ISC', 'Unlicense', '0BSD',
              'CC0-1.0', 'Zlib', 'BSL-1.0', 'BlueOak-1.0.0', 'PostgreSQL', 'UPL-1.0'}
LICENSE_LABEL = {'MIT': 'MIT', 'MIT-0': 'MIT-0', 'Apache-2.0': 'Apache 2.0', 'BSD-2-Clause': 'BSD 2-Clause',
                 'BSD-3-Clause': 'BSD 3-Clause', 'MPL-2.0': 'MPL 2.0', 'ISC': 'ISC', 'Unlicense': 'Unlicense',
                 '0BSD': '0BSD', 'CC0-1.0': 'CC0 1.0', 'Zlib': 'Zlib', 'BSL-1.0': 'Boost 1.0'}

def classify_spdx(spdx):
    if not spdx: return 'skip', 'no licence'
    if spdx in PERMISSIVE: return 'ok', spdx
    if spdx == 'NOASSERTION': return 'skip', 'licence not recognised (NOASSERTION/other)'
    if re.search(r'GPL', spdx): return 'skip', 'copyleft licence (GPL family)'
    if re.search(r'NC|ND', spdx) and spdx.startswith('CC'): return 'skip', 'non-commercial / no-derivatives CC'
    return 'skip', f'other licence ({spdx})'

_last = [0.0]
CACHE_DIR = os.environ.get('SNAPSHOT_HTTP_CACHE', '')  # optional box-only cache dir (no auth headers stored)
def http(url, api=True, accept='application/vnd.github+json'):
    if CACHE_DIR:
        import hashlib
        cf = os.path.join(CACHE_DIR, hashlib.sha1(url.encode()).hexdigest())
        if os.path.exists(cf):
            d = open(cf, 'rb').read(); return int(d[:3]), d[4:]
        st, b = _http(url, api, accept)
        if st in (200, 404): os.makedirs(CACHE_DIR, exist_ok=True); open(cf, 'wb').write(b'%03d\n' % st + b)
        return st, b
    return _http(url, api, accept)

def _http(url, api, accept):
    wait = (API_DELAY if api else RAW_DELAY) - (time.time() - _last[0])
    if wait > 0: time.sleep(wait)
    h = {'User-Agent': UA, 'Accept': accept}
    if api and TOKEN: h['Authorization'] = 'Bearer ' + TOKEN
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            _last[0] = time.time(); body = r.read()
            rem = r.headers.get('X-RateLimit-Remaining')
            if api and rem is not None and int(rem) < 200:
                print('rate limit low, stopping API use', file=sys.stderr); raise SystemExit(3)
            return r.status, body
    except urllib.error.HTTPError as e:
        _last[0] = time.time(); return e.code, b''
    except Exception:
        _last[0] = time.time(); return 0, b''

def gh(path):
    st, b = http('https://api.github.com' + path)
    return st, (json.loads(b) if st == 200 and b else None)

def raw(repo, ref, path):
    url = f'https://raw.githubusercontent.com/{repo}/{urllib.parse.quote(ref)}/{urllib.parse.quote(path)}'
    st, b = http(url, api=False, accept='text/plain')
    return b.decode('utf-8', 'replace') if st == 200 else None

def frontmatter(text):
    m = re.match(r'^\ufeff?---\s*\n(.*?)\n---\s*(\n|$)', text, re.S)
    if not m: return {}
    fm, cur, buf = {}, None, []
    for line in m.group(1).splitlines():
        km = re.match(r'^([A-Za-z_][\w-]*):\s?(.*)$', line)
        if km:
            if cur: fm[cur] = ' '.join(buf).strip()
            cur, v = km.group(1).lower(), km.group(2).strip(); buf = [] if v in ('|', '>', '|-', '>-') else [v]
        elif cur and line.startswith((' ', '\t')):
            buf.append(line.strip())
    if cur: fm[cur] = ' '.join(buf).strip()
    for k, v in fm.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'': fm[k] = v[1:-1]
    return fm

PERM_TEXT = [r'\bMIT License\b', r'Permission is hereby granted, free of charge', r'Apache License,?\s+Version 2\.0',
             r'Redistribution and use in source and binary forms', r'Mozilla Public License,? v?\.? ?2\.0',
             r'This is free and unencumbered software', r'CC0 1\.0', r'Permission to use, copy, modify, and/or distribute']
BAD_TEXT = [r'proprietary', r'all rights reserved', r'source[- ]available', r'may not (use|copy|modify|distribute)',
            r'non-?commercial', r'GNU (Affero )?(Lesser )?General Public License']
def text_is_permissive(t):
    if not t: return False
    if any(re.search(p, t, re.I) for p in BAD_TEXT) and not re.search(r'Permission is hereby granted, free of charge', t): return False
    return any(re.search(p, t, re.I) for p in PERM_TEXT)
def fm_license_ok(v):
    v = v.strip()
    if not v: return True
    if re.search(r'proprietary|source[- ]available|all rights reserved|non-?commercial|GPL', v, re.I): return False
    return bool(re.search(r'\b(MIT|Apache|BSD|MPL|ISC|Unlicense|0BSD|CC0)\b', v, re.I))

# Category rules: first match wins, matched on name + description (+ folder path), word boundaries, case-insensitive.
CATEGORY_RULES = OrderedDict([
    ('security', ('Security', r'security|vulnerab\w*|pentest\w*|penetration|threat\w*|exploit\w*|malware|cve|owasp|secrets?|auth(?:entication|orization)?|red[- ]team|bug ?bount\w*|forensic\w*|xss|csrf|fuzz\w*')),
    ('testing', ('Testing & QA', r'testing|tests|test suites?|unit tests?|qa|playwright|cypress|jest|pytest|vitest|tdd|e2e|regression tests?')),
    ('devops', ('DevOps & Cloud', r'deploy\w*|docker\w*|kubernetes|k8s|terraform|ci/cd|ci|github actions|aws|gcp|azure|cloudflare|vercel|infra\w*|devops|monitoring|observability|serverless|helm|ansible|sre')),
    ('data', ('Data & Analytics', r'data|dataset\w*|sql|postgres\w*|database\w*|analytics|csv|excel|xlsx|spreadsheets?|pandas|etl|visuali[sz]ation|charts?|dashboards?|bigquery|statistic\w*')),
    ('research', ('Research', r'research\w*|papers?|academic|scientific|science|literature|citations?|arxiv|scholar\w*|bioinformatics|chemistry|genomic\w*')),
    ('design', ('Design & UX', r'(?:ui|ux|web|visual|graphic|frontend|interface|product|motion) design|ui/ux|ux|figma|css|tailwind|typography|colou?r palettes?|logos?|svg|animations?|illustrations?|icons?|brand guidelines|slides?|slide decks?|pptx|powerpoint|diagrams?|frontend aesthetics?')),
    ('content-marketing', ('Content & Marketing', r'marketing|seo|copywrit\w*|content (?:marketing|strategy|calendars?|creation|writing)|blog\w*|social media|newsletter\w*|ads?|advertis\w*|campaigns?|video\w*|podcast\w*|writing|writer|humani[sz]\w*|storytelling|tweets?|linkedin')),
    ('business', ('Business', r'business|sales|finance|financial|accounting|invoice\w*|product manage\w*|pm|strategy|startup\w*|legal|contracts?|hr|hiring|recruit\w*|crm|customer\w*|meetings?|trading|stocks?|investment\w*|pricing|okrs?|roadmap\w*')),
    ('docs', ('Docs & Writing', r'documentation|docs?|readme|docstrings?|changelog\w*|technical writing|pdf|docx|word documents?|manuals?|specs?')),
    ('development', ('Development', r'code|coding|refactor\w*|debug\w*|apis?|git|github|typescript|javascript|python|react|next\.?js|vue|svelte|rust|golang|go|java|kotlin|swift|ios|android|backend|frontend|programming|review\w*|lint\w*|sdk|cli|web ?apps?|mobile')),
    ('ai-agents', ('AI & Agents', r'agents?|agentic|llms?|prompts?|prompting|mcp|rag|claude|ai|models?|subagents?|memory|context engineering|embeddings?|openai|gpt|gemini')),
])
CATEGORY_RE = {k: re.compile(r'\b(?:' + pat + r')\b', re.I) for k, (_, pat) in CATEGORY_RULES.items()}
def categorize(name, desc, path):
    """1) If the skill NAME (or its folder name) matches a category, the first match in CATEGORY_RULES order wins.
    2) Otherwise score the description: number of keyword hits per category; highest wins, ties -> earlier category.
    3) No hit at all -> Tools & Utilities."""
    nm = f"{name} {path.rsplit('/', 1)[-1]}".replace('-', ' ').replace('_', ' ')
    for k in CATEGORY_RULES:
        if CATEGORY_RE[k].search(nm): return k
    best, best_score = 'tools', 0
    for k in CATEGORY_RULES:
        sc = len(CATEGORY_RE[k].findall(desc))
        if sc > best_score: best, best_score = k, sc
    return best

AGGREGATOR = re.compile(r'awesome|registry|directory|[-_]hub$|marketplace', re.I)
def mostly_latin(s):
    letters = [c for c in s if c.isalpha()]
    return bool(letters) and sum(1 for c in letters if ord(c) < 0x250) / len(letters) >= 0.85
def clean(s, n):
    s = re.sub(r'<[^>]+>', '', s); s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1].rstrip(' ,.;:') + '…'

def main():
    repos = []
    for line in open(CANDIDATES):
        line = line.split('#')[0].strip()
        if line and line not in repos: repos.append(line)
    report = {'repos': [], 'skippedSkills': Counter()}
    skills, seen = [], set()
    for repo in repos:
        if len(skills) >= MAX_SKILLS: break
        rec = {'repo': repo}
        report['repos'].append(rec)
        if AGGREGATOR.search(repo.split('/')[1]):
            rec['status'] = 'skipped'; rec['reason'] = 'aggregator / list repo'; continue
        st, meta = gh(f'/repos/{repo}')
        if not meta: rec['status'] = 'skipped'; rec['reason'] = f'repo not reachable ({st})'; continue
        repo = meta['full_name']; rec['repo'] = repo
        if meta.get('fork') or meta.get('archived') or meta.get('private'):
            rec['status'] = 'skipped'; rec['reason'] = 'fork or archived'; continue
        spdx = (meta.get('license') or {}).get('spdx_id')
        rec['spdx'] = spdx or 'none'
        ok, why = classify_spdx(spdx)
        if ok != 'ok': rec['status'] = 'skipped'; rec['reason'] = why; continue
        st, lic = gh(f'/repos/{repo}/license')
        if not lic or not lic.get('path'):
            rec['status'] = 'skipped'; rec['reason'] = 'licence API: no LICENSE file'; continue
        if ((lic.get('license') or {}).get('spdx_id')) != spdx:
            rec['status'] = 'skipped'; rec['reason'] = 'licence API mismatch'; continue
        rec['licenseFile'] = lic['path']
        ref = meta['default_branch']
        st, tree = gh(f'/repos/{repo}/git/trees/{urllib.parse.quote(ref)}?recursive=1')
        if not tree: rec['status'] = 'skipped'; rec['reason'] = f'tree not readable ({st})'; continue
        paths = [t['path'] for t in tree.get('tree', []) if t.get('type') == 'blob']
        skill_paths = sorted(p for p in paths if p.split('/')[-1].lower() == 'skill.md'
                             and not re.search(r'(^|/)\.[^/]+/', p)  # repo-internal (.claude/, .agents/, .github/ ...)
                             and not re.search(r'(^|/)(node_modules|\.git|vendor|dist|build|test|tests|fixtures|examples?|templates?)/', p, re.I))
        rec['skillFiles'] = len(skill_paths); rec['truncatedTree'] = bool(tree.get('truncated'))
        if not skill_paths: rec['status'] = 'skipped'; rec['reason'] = 'no SKILL.md found'; continue
        pathset = set(paths); added = 0; skipped = Counter()
        for sp in skill_paths:
            if added >= PER_REPO or len(skills) >= MAX_SKILLS: break
            folder = sp.rsplit('/', 1)[0] if '/' in sp else ''
            if folder:
                own = [p for p in pathset if p.rsplit('/', 1)[0] == folder and re.match(r'licen[cs]e', p.split('/')[-1], re.I)]
                if own and not text_is_permissive(raw(repo, ref, own[0]) or ''):
                    skipped['skill-level licence not permissive'] += 1; continue
            text = raw(repo, ref, sp)
            if not text: skipped['SKILL.md not readable'] += 1; continue
            fm = frontmatter(text)
            name, desc = fm.get('name', '').strip(), fm.get('description', '').strip()
            if not name or not desc: skipped['no name/description frontmatter'] += 1; continue
            if not fm_license_ok(fm.get('license', '')): skipped['frontmatter licence not permissive'] += 1; continue
            if not (mostly_latin(desc)): skipped['description not in English/Latin script'] += 1; continue
            key = (repo.lower(), name.lower())
            if key in seen: skipped['duplicate name in repo'] += 1; continue
            seen.add(key)
            cat = categorize(name, desc, folder)
            skills.append({
                'name': clean(name, 80), 'description': clean(desc, 220), 'category': cat,
                'license': spdx, 'licenseLabel': LICENSE_LABEL.get(spdx, spdx),
                'repo': repo, 'repoUrl': f'https://github.com/{repo}',
                'url': f'https://github.com/{repo}/tree/{ref}/{folder}' if folder else f'https://github.com/{repo}/blob/{ref}/{sp}',
                'path': sp,
            })
            added += 1
        rec['status'] = 'included' if added else 'skipped'
        if not added: rec['reason'] = 'no qualifying skills'
        rec['skills'] = added; rec['skippedSkills'] = dict(skipped)
        if len(skill_paths) > added + sum(skipped.values()): rec['capped'] = True
        report['skippedSkills'].update(skipped)
        print(f"{repo}: {rec['status']} {added} skills (files {len(skill_paths)}) {dict(skipped)}", file=sys.stderr)
    cats = [{'slug': k, 'label': v[0], 'count': sum(1 for s in skills if s['category'] == k)} for k, v in CATEGORY_RULES.items()]
    cats.append({'slug': 'tools', 'label': 'Tools & Utilities', 'count': sum(1 for s in skills if s['category'] == 'tools')})
    cats = [c for c in cats if c['count']]
    cats.sort(key=lambda c: -c['count'])
    lic = Counter(s['license'] for s in skills)
    inc = [r for r in report['repos'] if r.get('status') == 'included']
    snap = {
        'generated': time.strftime('%Y-%m-%d'),
        'source': 'Public GitHub repositories (GitHub REST API: repo licence + tree; SKILL.md frontmatter only)',
        'counts': {'skills': len(skills), 'repos': len(inc), 'categories': len(cats)},
        'licenses': [{'spdx': k, 'label': LICENSE_LABEL.get(k, k), 'count': v} for k, v in lic.most_common()],
        'categories': cats,
        'repos': [{'repo': r['repo'], 'license': r['spdx'], 'skills': r['skills']} for r in inc],
        'skills': skills,
    }
    json.dump(snap, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    report['skippedSkills'] = dict(report['skippedSkills'])
    json.dump(report, open(OUT.replace('.json', '') + '.report.json', 'w'), indent=1)
    print(json.dumps(snap['counts']), json.dumps(snap['licenses']), file=sys.stderr)

def recategorize(path):
    snap = json.load(open(path, encoding='utf-8'))
    for x in snap['skills']:
        x['category'] = categorize(x['name'], x['description'], x['path'].rsplit('/', 1)[0] if '/' in x['path'] else '')
    cats = [{'slug': k, 'label': v[0], 'count': sum(1 for s in snap['skills'] if s['category'] == k)} for k, v in CATEGORY_RULES.items()]
    cats.append({'slug': 'tools', 'label': 'Tools & Utilities', 'count': sum(1 for s in snap['skills'] if s['category'] == 'tools')})
    snap['categories'] = sorted([c for c in cats if c['count']], key=lambda c: -c['count'])
    snap['counts']['categories'] = len(snap['categories'])
    json.dump(snap, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print([(c['label'], c['count']) for c in snap['categories']])

if __name__ == '__main__':
    if os.environ.get('RECATEGORIZE'): recategorize(OUT)
    else: main()
