#!/usr/bin/env python3
"""Phase 4 content API tests against a LOCAL php -S copy (fresh data dir). Never prints secrets."""
import base64, hashlib, hmac, json, os, struct, sys, time, sqlite3, requests
BASE = sys.argv[1]; TOKFILE = sys.argv[2]; DATA = os.path.dirname(TOKFILE)
ORIGIN = BASE.split('/preview')[0]; API = BASE + 'api.php?a='
OWNER = 'kamdevsuraj03@gmail.com'; PW = 'Test-only-pass-123!'
fails = 0
def t(name, ok, extra=''):
    global fails; print(('PASS ' if ok else 'FAIL ') + name + (('  ' + extra) if extra and not ok else '')); fails += 0 if ok else 1
def totp(secret, step=None):
    key = base64.b32decode(secret + '=' * (-len(secret) % 8)); c = step if step is not None else int(time.time() // 30)
    h = hmac.new(key, struct.pack('>Q', c), hashlib.sha1).digest(); o = h[19] & 15
    return '%06d' % ((struct.unpack('>I', h[o:o + 4])[0] & 0x7fffffff) % 1000000)
import re
class _S:
    # Manual cookie jar: requests will not send Secure cookies over http://localhost, browsers do.
    def __init__(s): s.ck = None
    def _h(s, h):
        h = dict(h or {})
        if s.ck: h['Cookie'] = '__Host-aiuf_adm=' + s.ck
        return h
    def _keep(s, r):
        m = re.search(r'__Host-aiuf_adm=([^;]*)', r.headers.get('Set-Cookie', ''))
        if m: s.ck = m.group(1) or None
        return r
    def get(s, url, headers=None): return s._keep(requests.get(url, headers=s._h(headers)))
    def post(s, url, data=None, headers=None): return s._keep(requests.post(url, data=data, headers=s._h(headers)))
class C:
    def __init__(s): s.s = _S(); s.csrf = ''
    def get(s, a, q=''): r = s.s.get(API + a + q); return r
    def post(s, a, body=None, origin=ORIGIN, csrf=True):
        h = {'Content-Type': 'application/json'}
        if origin: h['Origin'] = origin
        if csrf and s.csrf: h['X-CSRF-Token'] = s.csrf
        return s.s.post(API + a, data=json.dumps(body or {}), headers=h)
    def status(s): j = s.get('status').json(); s.csrf = j.get('csrf', ''); return j
def cookie_ok(r):
    sc = r.headers.get('Set-Cookie', ''); return '__Host-aiuf_adm=' in sc and 'HttpOnly' in sc and 'Secure' in sc and 'SameSite=Strict' in sc and 'Path=/' in sc

a = C(); st = a.status(); t('status: setup open, google not configured', st['setup_open'] and not st['google_configured'])
SITE = sys.argv[3]   # local staging docroot copy, e.g. /tmp/adm-test/site/preview
def mfa(c):
    sec = c.post('totp-start').json()['secret']; c.post('totp-confirm', {'code': totp(sec)}); c.status()
a = C(); a.status(); a.post('setup', {'token': open(TOKFILE).read().strip(), 'email': OWNER, 'name': 'Owner', 'password': PW}); a.status(); mfa(a)
t('owner has content perms', {'content.publish', 'media.delete'} <= set(a.status()['perms']))
inv = a.post('invite', {'email': 'editor@example.com', 'role': 'editor'}).json()['link_path'].split('/')[-1]
e = C(); e.status(); e.post('accept-invite', {'token': inv, 'password': 'Editor-pass-12345'}); e.status(); mfa(e)
inv = a.post('invite', {'email': 'admin2@example.com', 'role': 'admin'}).json()['link_path'].split('/')[-1]
ad = C(); ad.status(); ad.post('accept-invite', {'token': inv, 'password': 'Admin-pass-123456'}); ad.status(); mfa(ad)
st = e.status(); t('editor: can edit, cannot publish', 'content.edit' in st['perms'] and 'content.publish' not in st['perms'] and 'media.delete' not in st['perms'])
anon = C()
for act in ['blog-list', 'tool-list', 'media-list', 'page-list', 'versions']: t('anon GET %s -> 401' % act, anon.get(act).status_code == 401)
for act in ['blog-save', 'blog-publish', 'tool-save', 'media-upload', 'page-save']: t('anon POST %s -> 403/401' % act, anon.post(act, {'slug': 'x'}).status_code in (401, 403))
# ---- blogs ----
L = a.get('blog-list').json(); t('blog list = 107 staging posts', len(L['items']) == 107, str(len(L['items'])))
g = a.get('blog-get', '&slug=mcp-explained').json()['item']; t('blog-get parses existing post (title, canonical, body)', g['data']['title'] and g['data']['canonical'].startswith('https://aiuseflow.com/') and len(g['data']['body']) > 1000)
orig = open(SITE + '/blog/mcp-explained.html').read()
d = dict(g['data']); d.update(slug='mcp-explained', description='Edited description for test')
t('blog-save without CSRF -> 403', a.post('blog-save', d, csrf=False).status_code == 403)
t('blog-save foreign origin -> 403', a.post('blog-save', d, origin='https://evil.example').status_code == 403)
r = e.post('blog-save', d); t('editor saves draft of existing post', r.status_code == 200 and r.json()['item']['changed'], r.text[:200])
t('save does not touch staging page', open(SITE + '/blog/mcp-explained.html').read() == orig)
dv = e.s.get(API + 'draft-view&type=blog&slug=mcp-explained'); t('draft view renders with banner, no scripts executable', dv.status_code == 200 and 'DRAFT PREVIEW' in dv.text and "script-src 'none'" in dv.headers.get('Content-Security-Policy', ''))
df = open(os.path.join(DATA, 'drafts/blog/mcp-explained.html')).read(); t('draft keeps pinned assets', 'style.min.css?v=e877414890' in df and 'site.min.js?v=5ad6315f63' in df and 'consent.js' in df)
t('draft view strips executable scripts', '<script src' not in dv.text)
t('editor publish -> 403', e.post('blog-publish', {'slug': 'mcp-explained'}).status_code == 403)
t('editor archive -> 403', e.post('blog-archive', {'slug': 'mcp-explained'}).status_code == 403)
r = a.post('blog-publish', {'slug': 'mcp-explained'}); pub = open(SITE + '/blog/mcp-explained.html').read()
t('owner publishes -> staging page updated, canonical kept', r.status_code == 200 and 'Edited description for test' in pub and 'https://aiuseflow.com/blog/mcp-explained' in pub)
t('published page keeps pins + no admin/test markers', 'style.min.css?v=e877414890' in pub and 'DRAFT PREVIEW' not in pub)
cid = r.json()['item']['id']; vs = a.get('versions', '&id=%d' % cid).json()['items']; t('version history (import + save + publish)', len(vs) >= 3, str(len(vs)))
v1 = vs[-1]['id']; r = e.post('version-restore', {'id': cid, 'vid': v1}); t('editor restores original version into draft', r.status_code == 200 and r.json()['item']['data']['description'] != 'Edited description for test')
a.post('blog-publish', {'slug': 'mcp-explained'})
# new post with XSS attempt
x = {'slug': 'phase4-test-post', 'is_new': 1, 'title': 'Phase 4 test <b>post</b>', 'description': 'desc', 'format': 'markdown',
     'body': '## Hello\n\nSome **bold** text.\n\n<script>alert(1)</script>\n\n[x](javascript:alert(1))\n\n<img src=x onerror=alert(1)>', 'canonical': 'https://aiuseflow.com/blog/phase4-test-post'}
r = e.post('blog-save', x); t('editor creates new post draft', r.status_code == 200, r.text[:200])
t('duplicate slug -> 409', e.post('blog-save', x).status_code == 409)
t('existing generator slug as new -> 409', e.post('blog-save', dict(x, slug='mcp-explained')).status_code == 409)
t('bad canonical -> 422', e.post('blog-save', dict(x, is_new=0, canonical='https://evil.example/x')).status_code == 422)
t('bad slug -> 422', e.post('blog-save', dict(x, slug='../etc')).status_code == 422)
dv = a.s.get(API + 'draft-view&type=blog&slug=phase4-test-post').text
body = dv.split('<article', 1)[-1]
t('XSS neutralized in rendered post', '<script>alert' not in body and 'href="javascript:' not in body and not re.search(r'<img[^>]*onerror', body) and '<h2' in body)
t('title escaped', 'Phase 4 test &lt;b&gt;post&lt;/b&gt;' in dv)
r = a.post('blog-schedule', {'slug': 'phase4-test-post', 'at': int(time.time()) + 5}); t('schedule in <60s -> 422', r.status_code == 422)
r = a.post('blog-schedule', {'slug': 'phase4-test-post', 'at': int(time.time()) + 3600}); t('schedule 1h ahead', r.status_code == 200 and r.text.startswith('{') and r.json()['item']['status'] == 'scheduled', r.text[:300])
t('scheduled post not yet on staging', not os.path.exists(SITE + '/blog/phase4-test-post.html'))
db = sqlite3.connect(os.path.join(DATA, 'admin.sqlite')); db.execute("update content set scheduled_at=? where slug='phase4-test-post'", (int(time.time()) - 1,)); db.commit()
L = a.get('blog-list').json(); t('due scheduled post publishes on list open', 'phase4-test-post' in L['scheduled_published'] and os.path.exists(SITE + '/blog/phase4-test-post.html'))
r = a.post('blog-archive', {'slug': 'phase4-test-post'}); t('archive removes staging page', r.status_code == 200 and not os.path.exists(SITE + '/blog/phase4-test-post.html'))
r = a.post('blog-publish', {'slug': 'phase4-test-post'}); t('re-publish restores it', r.status_code == 200 and os.path.exists(SITE + '/blog/phase4-test-post.html'))
a.post('blog-archive', {'slug': 'phase4-test-post'})
# ---- tools ----
TL = a.get('tool-list').json(); t('tool list = 744', len(TL['items']) == 744, str(len(TL['items'])))
tg = a.get('tool-get', '&slug=10web').json()['item']['data']; dep = tg['department']
tool = {'slug': '10web', 'name': tg['name'], 'url': tg['url'], 'description': tg['description'] + ' (edited)', 'department': dep, 'categories': [dep], 'tags': ['wordpress', 'builder'],
        'key_features': tg.get('key_features', []), 'free_plan': 'yes', 'starting_price': '$10/mo', 'pricing_url': '', 'affiliate_url': 'https://10web.io/?ref=test', 'affiliate_disclosure': True, 'featured': True, 'rank': 3, 'promo_code': '', 'logo': tg.get('logo', '')}
t('affiliate without disclosure -> 422', e.post('tool-save', dict(tool, affiliate_disclosure=False)).status_code == 422)
t('javascript: url -> 422', e.post('tool-save', dict(tool, url='javascript:alert(1)')).status_code == 422)
r = e.post('tool-save', tool); t('editor saves tool draft', r.status_code == 200, r.text[:200])
t('editor tool-publish -> 403', e.post('tool-publish', {'slug': '10web'}).status_code == 403)
r = ad.post('tool-publish', {'slug': '10web'}); tp = open(SITE + '/t/10web.html').read()
t('admin publishes tool: page has sponsored CTA + disclosure', r.status_code == 200 and 'https://10web.io/?ref=test' in tp and 'sponsored' in tp and '(edited)' in tp)
dj = json.load(open(SITE + '/data/directory.json')); t10 = [x for x in dj['tools'] if x['slug'] == '10web'][0]
t('directory.json updated, other fields kept, 744 tools', t10['featured'] and t10['rank'] == 3 and 'popularity' in t10 and len(dj['tools']) == 744)
r = a.post('tool-archive', {'slug': '10web'}); dj = json.load(open(SITE + '/data/directory.json'))
t('archive removes tool from directory + page', r.status_code == 200 and len(dj['tools']) == 743 and not os.path.exists(SITE + '/t/10web.html'))
r = a.post('tool-restore', {'slug': '10web'}); dj = json.load(open(SITE + '/data/directory.json'))
t('restore puts it back', r.status_code == 200 and len(dj['tools']) == 744 and os.path.exists(SITE + '/t/10web.html'), r.text[:300])
nt = dict(tool, slug='phase4-test-tool', is_new=1, name='Phase4 Test Tool', affiliate_url='', affiliate_disclosure=False)
t('editor creates new tool draft', e.post('tool-save', nt).status_code == 200)
t('new tool duplicate -> 409', e.post('tool-save', nt).status_code == 409)
# ---- media ----
from io import BytesIO
import zlib
def png(w=4, h=3):
    raw = b''.join(b'\x00' + b'\xff\x00\x00' * w for _ in range(h))
    ch = lambda tg, d: struct.pack('>I', len(d)) + tg + d + struct.pack('>I', zlib.crc32(tg + d) & 0xffffffff)
    return b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b'')
def up(c, name, data, ctype='image/png', csrf=True, extra=None):
    h = {'Origin': ORIGIN}; h.update({'X-CSRF-Token': c.csrf} if csrf else {})
    return c.s._keep(requests.post(API + 'media-upload', files={'file': (name, data, ctype)}, data=extra or {}, headers=c.s._h(h)))
r = up(e, '../../evil name.png', png(), extra={'alt': 'red test'}); j = r.json() if r.status_code == 200 else {}
t('editor uploads png, safe filename', r.status_code == 200 and re.match(r'^/img/uploads/\d{4}/\d{2}/evil-name-[0-9a-f]{8}\.(png|webp)$', j.get('path', '')), r.text[:200])
t('uploaded file exists in staging uploads', os.path.exists(SITE + j.get('path', '/nope')))
t('uploads dir .htaccess blocks scripts', 'Require all denied' in open(SITE + '/img/uploads/.htaccess').read())
t('upload without CSRF -> 403', up(e, 'a.png', png(), csrf=False).status_code == 403)
t('php disguised as png -> 422', up(e, 'shell.png', b'<?php system($_GET[1]); ?>').status_code == 422)
t('svg -> 422', up(e, 'x.svg', b'<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)"/>', 'image/svg+xml').status_code == 422)
t('png with php payload appended is re-encoded (payload gone)', (lambda r: r.status_code == 200 and b'<?php' not in open(SITE + r.json()['path'], 'rb').read())(up(e, 'poly.png', png() + b'<?php echo 1; ?>')))
rb = up(e, 'big.png', png() + b'\0' * (8 * 1024 * 1024 + 10)); t('oversize (>8MB) rejected', rb.status_code in (413, 422), str(rb.status_code) + rb.text[:200])
ml = e.get('media-list').json()['items']; mid = ml[-1]['id'] if ml else 0
t('media list + alt saved', any(m['alt'] == 'red test' for m in ml))
t('editor edits alt text', e.post('media-alt', {'id': mid, 'alt': 'new alt'}).status_code == 200)
t('editor delete -> 403', e.post('media-delete', {'id': mid}).status_code == 403)
p = [m for m in ml if m['id'] == mid][0]['path']
t('admin soft-deletes (file moved out of site)', ad.post('media-delete', {'id': mid}).status_code == 200 and not os.path.exists(SITE + p))
t('trash list + restore', any(m['id'] == mid for m in a.get('media-list', '&trash=1').json()['items']) and a.post('media-restore', {'id': mid}).status_code == 200 and os.path.exists(SITE + p))
# ---- builder pages ----
r = e.post('page-new', {'slug': 'phase4-landing', 'title': 'Phase 4 landing'}); t('editor creates landing page', r.status_code == 200, r.text[:200])
r = e.post('page-new', {'slug': 'home-copy', 'kind': 'home'}); t('editor creates homepage copy', r.status_code == 200 and len(r.json()['item']['data']['html']) > 1000)
t('page duplicate -> 409', e.post('page-new', {'slug': 'home-copy'}).status_code == 409)
r = e.post('page-save', {'slug': 'phase4-landing', 'title': 'Landing', 'html': '<section><h1>Hi</h1><img src=x onerror=alert(1)><script>alert(1)</script><a href="javascript:alert(1)">x</a><button onclick="alert(1)">b</button></section>', 'css': 'h1{color:red}</style><script>alert(1)</script> .x{background:url(javascript:alert(1))}', 'project': {'pages': []}})
t('page save sanitized', r.status_code == 200)
d = a.get('page-get', '&slug=phase4-landing').json()['item']['data']
t('page html/css stored clean', 'onerror' not in d['html'] and '<script' not in d['html'] and 'javascript' not in d['html'] and 'onclick' not in d['html'] and '</style' not in d['css'] and 'javascript' not in d['css'])
t('editor page-publish -> 403', e.post('page-publish', {'slug': 'phase4-landing'}).status_code == 403)
r = a.post('page-publish', {'slug': 'phase4-landing'}); lp = open(SITE + '/lp/phase4-landing.html').read() if os.path.exists(SITE + '/lp/phase4-landing.html') else ''
t('owner publishes to staging /lp/, noindex, site shell', r.status_code == 200 and '<h1>Hi</h1>' in lp and 'noindex' in lp and 'consent.js' in lp)
t('homepage index.html untouched', 'phase4' not in open(SITE + '/index.html').read())
cid = a.get('page-get', '&slug=phase4-landing').json()['item']['id']; vs = a.get('versions', '&id=%d' % cid).json()['items']
t('page versions + restore', len(vs) >= 3 and e.post('version-restore', {'id': cid, 'vid': vs[-1]['id']}).status_code == 200)
# ---- audit ----
au = [x['action'] for x in a.get('audit').json()['items']]
need = ['content.blog.saved', 'content.blog.published', 'content.blog.created', 'content.blog.scheduled', 'content.blog.archived', 'content.blog.version_restored', 'content.tool.saved', 'content.tool.published', 'content.tool.archived', 'content.tool.restored', 'content.media.uploaded', 'content.media.alt_changed', 'content.media.deleted', 'content.page.created', 'content.page.saved', 'content.page.published', 'denied']
t('audit log has every content action', all(n in au for n in need), str([n for n in need if n not in au]))
print('FAILED: %d' % fails if fails else 'ALL CONTENT TESTS PASSED'); sys.exit(1 if fails else 0)
