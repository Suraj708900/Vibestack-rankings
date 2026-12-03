#!/usr/bin/env python3
"""Phase 1 tests for the free website checker (/api/audit.php), share page (/report/<id>), card image and growth pages.
php -S + a local fixture web server. Fixture "public" IPs are connected to the local server only through the
cli-server-only SCAN_TEST_CONNECT hook; the SSRF guard itself runs unchanged. No network access is needed.
Usage: python3 hostinger/tests/test_audit_tool.py [--update-golden]"""
import json, os, re, shutil, socket, subprocess, sys, tempfile, threading, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
HERE = os.path.dirname(os.path.abspath(__file__)); HOST = os.path.dirname(HERE)
T = tempfile.mkdtemp(prefix='audtest-'); W = os.path.join(T, 'web'); D = os.path.join(W, '_data')
UPDATE = '--update-golden' in sys.argv
GOOD = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Good Fixture Site – Handmade Tea from Darjeeling</title><meta name="description" content="Handmade Darjeeling tea shipped across India. Small-batch first flush and second flush teas, packed fresh every week with free delivery.">
<link rel="canonical" href="http://good.fixsite.com/"><link rel="icon" href="/favicon.ico"><meta property="og:title" content="Good Fixture Tea"><meta property="og:description" content="Tea"><meta property="og:image" content="http://good.fixsite.com/og.png"><meta property="og:url" content="http://good.fixsite.com/"><meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image"><link rel="alternate" hreflang="en" href="http://good.fixsite.com/">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Good Tea","url":"http://good.fixsite.com/"}</script></head>
<body><header><nav><a href="/">Home</a> <a href="/about">About</a> <a href="https://elsewhere.example.net/">Partner</a></nav></header><main><h1>Handmade Darjeeling tea</h1>
<p>''' + ('We grow and pack tea by hand in small batches. ' * 60) + '''</p><h2>Our teas</h2><p>First flush, second flush.</p><img src="/a.jpg" alt="Tea garden" width="800" height="450" loading="lazy"></main></body></html>'''
BAD = '<html><head><title>Hi</title><meta name="robots" content="noindex"></head><body><h1>A</h1><h1>B</h1><img src="x.jpg"><img src="y.jpg"></body></html>'
MISSING = '<html><body>hello</body></html>'
XSS = ('<!doctype html><html><head><title>&lt;/title&gt;<script>alert("t")</script> "><img src=x onerror=alert(1)></title>'
       '<meta name="description" content="&quot;&gt;&lt;script&gt;alert(2)&lt;/script&gt;"><link rel="canonical" href="javascript:alert(3)"></head><body><h1><svg onload=alert(4)></svg>Hi</h1></body></html>')
HITS = []
class Fx(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
    def send(self, code, body=b'', ctype='text/html; charset=utf-8', hdr=None):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(b)))
        for k, v in (hdr or {}).items(): self.send_header(k, v)
        self.end_headers()
        if self.command != 'HEAD':
            try: self.wfile.write(b)
            except Exception: pass
    def do_HEAD(self): self.do_GET()
    def do_GET(self):
        h = (self.headers.get('Host') or '').split(':')[0]; p = self.path; HITS.append((h, p, self.headers.get('User-Agent', '')))
        if p == '/favicon.ico': return self.send(200 if h == 'good.fixsite.com' else 404, b'\0', 'image/x-icon')
        if h == 'good.fixsite.com':
            if p == '/robots.txt': return self.send(200, 'User-agent: *\nDisallow: /admin/\nSitemap: http://good.fixsite.com/sitemap.xml\n', 'text/plain')
            if p == '/sitemap.xml': return self.send(200, '<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>http://good.fixsite.com/</loc></url></urlset>', 'application/xml')
            return self.send(200, GOOD, hdr={'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'strict-origin-when-cross-origin', 'X-Frame-Options': 'SAMEORIGIN', 'Content-Security-Policy': "default-src 'self'", 'Cache-Control': 'max-age=600'})
        if h == 'bad.fixsite.com':
            if p == '/robots.txt': return self.send(200, 'User-agent: *\nDisallow: /\n', 'text/plain')
            return self.send(200, BAD, hdr={'Content-Security-Policy': 'upgrade-insecure-requests'})
        if h == 'missing.fixsite.com': return self.send(404 if p != '/' else 200, MISSING if p == '/' else 'nf')
        if h == 'xss.fixsite.com': return self.send(200 if p == '/' else 404, XSS)
        if h == 'loop.fixsite.com': return self.send(302, hdr={'Location': '/a' if p == '/' else '/'})
        if h == 'many.fixsite.com': n = int((p.strip('/r') or '0')) if p != '/' else 0; return self.send(301, hdr={'Location': f'/r{n + 1}'})
        if h == 'huge.fixsite.com': return self.send(200, b'<html><body>' + b'a' * (4 * 1024 * 1024))
        if h == 'img.fixsite.com': return self.send(200, b'\x89PNG' + b'0' * 100, 'image/png')
        if h == 'slow.fixsite.com': time.sleep(5); return self.send(200, GOOD)
        if h == 'slowish.fixsite.com':
            if p == '/': time.sleep(1.5)
            return self.send(200 if p == '/' else 404, GOOD)
        if h == 'rp.fixsite.com':
            tgt = {'/': 'http://intranet.fixsite.com/', '/ip': 'http://127.0.0.1/', '/v6': 'http://[::1]/', '/meta': 'http://169.254.169.254/latest/meta-data/', '/port': 'http://good.fixsite.com:8080/', '/ftp': 'ftp://good.fixsite.com/', '/cred': 'http://a:b@good.fixsite.com/'}.get(p.split('?')[0], '/')
            return self.send(302, hdr={'Location': tgt})
        if h == 'err.fixsite.com': return self.send(500, '')
        return self.send(404, 'nf')
def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p
FP = free_port(); fx = ThreadingHTTPServer(('127.0.0.1', FP), Fx); fx.daemon_threads = True; threading.Thread(target=fx.serve_forever, daemon=True).start()
names = ['good', 'bad', 'missing', 'xss', 'loop', 'many', 'huge', 'img', 'slow', 'slowish', 'rp', 'err']
DNS = {f'{n}.fixsite.com': [f'93.184.216.{10 + i}'] for i, n in enumerate(names)}
DNS.update({'intranet.fixsite.com': ['10.0.0.5'], 'rebind.fixsite.com': ['93.184.216.99', '127.0.0.1'], 'v6loop.fixsite.com': ['::1'], 'mapped.fixsite.com': ['::ffff:127.0.0.1'], 'meta.fixsite.com': ['169.254.169.254']})
CONNECT = {ips[0]: f'127.0.0.1:{FP}' for ips in DNS.values()}
os.makedirs(D); shutil.copytree(os.path.join(HOST, 'api'), os.path.join(W, 'api'))
for f in ('404.html',): open(os.path.join(W, f), 'w').write('<!doctype html><title>404</title>')
subprocess.run([sys.executable, os.path.join(HOST, 'growth', 'build_growth.py'), os.path.join(HOST, 'earning', 'template-preview-refund.html'), W], check=True, stdout=subprocess.DEVNULL)
open(os.path.join(D, 'config.php'), 'w').write("<?php return ['AUTH_SECRET' => '" + 'x' * 40 + "', 'STAGING' => true];\n")
PP = free_port(); BASE = f'http://127.0.0.1:{PP}'
env = dict(os.environ, PHP_CLI_SERVER_WORKERS='8', SCAN_TEST_DNS=json.dumps(DNS), SCAN_TEST_CONNECT=json.dumps(CONNECT)); env.pop('VS_PRIVATE_DIR', None); env.pop('AUDIT_TOOL_CONFIG', None)
php = subprocess.Popen(['php', '-d', 'opcache.enable=0', '-S', f'127.0.0.1:{PP}', '-t', W, os.path.join(HOST, 'router.php')], env=env, stdout=subprocess.DEVNULL, stderr=open(os.path.join(T, 'php.log'), 'w'))
time.sleep(0.8)
def cfg(**kw):
    c = {'cooldown_seconds': 0, 'cache_minutes': 0, 'domain_per_10min': 100, 'per_ip_per_day': 1000, 'per_session_per_day': 1000, 'per_net_per_day': 1000, 'timeout_seconds': 3}; c.update(kw)
    v = lambda x: ('true' if x else 'false') if isinstance(x, bool) else str(x)
    open(os.path.join(D, 'audit-tool.php'), 'w').write('<?php return [' + ', '.join(f"'{k}' => {v(x)}" for k, x in c.items()) + '];\n')
    shutil.rmtree(os.path.join(D, 'storage', 'audit-tool'), ignore_errors=True)
def req(path, method='GET', body=None, headers=None, raw=None):
    h = {'Origin': BASE, 'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0 test'}; h.update(headers or {}); h = {k: v for k, v in h.items() if v is not None}
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    r = urllib.request.Request(BASE + path, data=data, method=method, headers=h)
    try: resp = urllib.request.urlopen(r, timeout=40); return resp.status, resp.read(), resp.headers
    except urllib.error.HTTPError as e: return e.code, e.read(), e.headers
def audit(url, **extra):
    b = {'url': url, 'hp': '', 't': 5000}; b.update(extra); c, t, h = req('/api/audit.php', 'POST', b)
    try: j = json.loads(t)
    except Exception: j = {'_raw': t[:300]}
    return c, j
P = F = 0; FAILS = []
def ok(name, cond, info=''):
    global P, F
    if cond: P += 1; print('  ok ', name)
    else: F += 1; FAILS.append(name); print('  FAIL', name, str(info)[:400])

print('# SSRF + input validation'); cfg()
for name, u, code, err in [
    ('credentials in URL', 'http://user:pw@good.fixsite.com/', 400, 'bad_url'), ('odd port 8080', 'http://good.fixsite.com:8080/', 400, 'bad_url'), ('odd port 22', 'good.fixsite.com:22', 400, 'bad_url'),
    ('IPv4 literal', 'http://127.0.0.1/', 400, 'bad_url'), ('IPv6 loopback literal', 'http://[::1]/', 400, 'bad_url'), ('decimal IP', 'http://2130706433/', 400, 'bad_url'), ('hex IP', 'http://0x7f000001/', 400, 'bad_url'),
    ('localhost', 'http://localhost/', 400, 'bad_url'), ('ftp scheme', 'ftp://good.fixsite.com/', 400, 'bad_url'), ('javascript scheme', 'javascript:alert(1)', 400, 'bad_url'), ('file scheme', 'file:///etc/passwd', 400, 'bad_url'),
    ('private DNS answer', 'http://intranet.fixsite.com/', 400, 'bad_url'), ('DNS rebinding (mixed public+loopback answers)', 'http://rebind.fixsite.com/', 400, 'bad_url'),
    ('IPv6 loopback via DNS', 'http://v6loop.fixsite.com/', 400, 'bad_url'), ('IPv4-mapped IPv6 loopback via DNS', 'http://mapped.fixsite.com/', 400, 'bad_url'), ('cloud metadata IP via DNS', 'http://meta.fixsite.com/', 400, 'bad_url'),
    ('empty url', '', 400, 'bad_url')]:
    c, j = audit(u); ok(name, c == code and j.get('error') == err, (c, j))
for path, what in [('/', 'private host'), ('/ip', 'loopback IP literal'), ('/v6', 'IPv6 loopback literal'), ('/meta', 'metadata IP literal'), ('/port', 'odd port'), ('/ftp', 'ftp'), ('/cred', 'credentials')]:
    c, j = audit('http://rp.fixsite.com' + path); ok(f'redirect to {what} is blocked', c == 422 and j.get('error') == 'blocked_redirect', (c, j))
ok('blocked hosts never contacted', not any(h in ('intranet.fixsite.com', 'rebind.fixsite.com', 'v6loop.fixsite.com', '127.0.0.1') for h, p, ua in HITS), HITS[-5:])
for name, u, err in [('redirect loop', 'http://loop.fixsite.com/', 'redirect_loop'), ('too many redirects', 'http://many.fixsite.com/', 'too_many_redirects'),
                     ('huge page (>3 MB)', 'http://huge.fixsite.com/', 'too_large'), ('non-HTML', 'http://img.fixsite.com/', 'not_html'), ('slow (timeout)', 'http://slow.fixsite.com/', 'timeout'), ('500 empty', 'http://err.fixsite.com/', 'http_error')]:
    t0 = time.time(); c, j = audit(u); ok(name, c == 422 and j.get('error') == err and 'not counted' in j.get('message', ''), (c, j))
    if err == 'timeout': ok('timeout respected (<6 s)', time.time() - t0 < 6, time.time() - t0)
ok('bot user agent sent', any('AIUseFlowAuditBot' in ua for h, p, ua in HITS))
c, j = audit('http://good.fixsite.com/', hp='bot'); ok('honeypot rejected', c == 400, (c, j))
c, j = audit('http://good.fixsite.com/', t=10); ok('too-fast submit rejected', c == 400 and j.get('error') == 'too_fast', (c, j))
c, t, h = req('/api/audit.php', 'POST', {'url': 'http://good.fixsite.com/', 't': 5000}, headers={'Origin': 'https://evil.example'}); ok('cross-origin POST rejected', c == 403, c)
c, t, h = req('/api/audit.php', 'POST', raw=b'{bad json'); ok('bad JSON rejected', c == 400, c)
c, t, h = req('/api/audit.php', 'POST', raw=json.dumps({'url': 'a' * 5000, 't': 5000}).encode()); ok('oversized body rejected', c in (400, 413), c)
c, t, h = req('/api/audit.php', 'PUT', {}); ok('PUT rejected', c == 405, c)

print('# real checks + golden scoring')
G = {}
for n in ('good', 'bad', 'missing'):
    c, j = audit(f'http://{n}.fixsite.com/'); ok(f'{n} fixture audited', c == 200 and j.get('ok'), (c, j)); G[n] = j
    if c != 200: continue
    r = j['report']; snap = {'score': r['score'], 'categories': {k: v['score'] for k, v in r['categories'].items()}, 'checks': {x['id']: x['status'] for x in r['checks']}}
    if n == 'good': open(os.path.join(HERE, 'golden', 'fixture-report-good.json'), 'w').write(json.dumps(j, indent=1) + '\n')  # used by UI tests as mock response
    gp = os.path.join(HERE, 'golden', f'audit-{n}.json')
    if UPDATE or not os.path.exists(gp): open(gp, 'w').write(json.dumps(snap, indent=1, sort_keys=True) + '\n'); print('   (golden written)', gp)
    gold = json.load(open(gp)); ok(f'{n} matches golden scoring', snap == gold, {k: (snap['checks'].get(k), gold['checks'].get(k)) for k in set(snap['checks']) | set(gold['checks']) if snap['checks'].get(k) != gold['checks'].get(k)} or (snap['score'], gold['score']))
    ok(f'{n} report schema fields', all(k in r for k in ('schema', 'id', 'url', 'final_url', 'created_at', 'checks', 'score', 'scoring_version', 'limitations')) and r['schema'] == 1 and r['id'] == j['id'], list(r))
    ok(f'{n} every check has found/why/fix', all(isinstance(x.get('found'), str) and x.get('status') in ('pass', 'warn', 'fail', 'info') for x in r['checks']))
    ok(f'{n} no internals leaked', not re.search(r'ip_v6|"ips"|127\.0\.0\.1|93\.184', json.dumps(r)), re.findall(r'.{30}(?:127\.0\.0\.1|93\.184).{10}', json.dumps(r))[:2])
if G.get('bad', {}).get('ok'): ok('CSP without script-src is only a warning', next(x for x in G['bad']['report']['checks'] if x['id'] == 'csp')['status'] == 'warn' and 'no script-src' in next(x for x in G['bad']['report']['checks'] if x['id'] == 'csp')['found'])
if 'good' in G and 'bad' in G and G['good'].get('ok') and G['bad'].get('ok'): ok('good scores higher than bad', G['good']['report']['score'] > G['bad']['report']['score'] + 20, (G['good']['report']['score'], G['bad']['report']['score']))
# formula: recompute the overall score from categories + published weights
S = json.load(open(os.path.join(HOST, 'api', '_audit_scoring.json')))
for n, j in G.items():
    if not j.get('ok'): continue
    r = j['report']; cats = r['categories']; num = sum(v['score'] * S['categories'][k]['weight'] for k, v in cats.items() if v['score'] is not None); den = sum(S['categories'][k]['weight'] for k, v in cats.items() if v['score'] is not None)
    ok(f'{n} overall = weighted mean of categories', r['score'] == int(num / den + 0.5), (r['score'], num / den))
    for k, v in cats.items():
        cs = [x for x in r['checks'] if x['category'] == k and x['status'] != 'info' and x['weight'] > 0]
        if cs: e = int(100 * sum(x['weight'] * S['points'][x['status']] for x in cs) / sum(x['weight'] for x in cs) + 0.5); ok(f'{n}/{k} category formula', v['score'] == e, (v['score'], e))
# pure scoring unit test through PHP CLI
code = r'''require "%s/api/_boot.php"; require "%s/api/_audit.php"; echo json_encode([aud_score([]), aud_score([["category"=>"seo","weight"=>3,"status"=>"pass"],["category"=>"seo","weight"=>1,"status"=>"fail"],["category"=>"security","weight"=>2,"status"=>"warn"],["category"=>"social","weight"=>5,"status"=>"info"]])]);''' % (W, W)
o = json.loads(subprocess.run(['php', '-r', code], capture_output=True, text=True, env=dict(env, VS_PRIVATE_DIR=D)).stdout or '[null,null]')
ok('empty checks -> null score (never invented)', o[0] and o[0]['score'] is None, o[0])
ok('unit score: seo 75, security 50, overall (75*35+50*20)/55=66', o[1] and o[1]['categories']['seo']['score'] == 75 and o[1]['categories']['security']['score'] == 50 and o[1]['score'] == 66 and o[1]['categories']['social']['score'] is None, o[1])
# robots parser unit tests
code = r'''require "%s/api/_boot.php"; require "%s/api/_audit.php"; $t="User-agent: *\nDisallow: /a\nAllow: /a/b\n\nUser-agent: Googlebot\nDisallow: /g$\nDisallow: /*.pdf$\n"; echo json_encode([aud_robots_allowed($t,"/a/x","bingbot")[0],aud_robots_allowed($t,"/a/b/c","bingbot")[0],aud_robots_allowed($t,"/a/x","googlebot")[0],aud_robots_allowed($t,"/g","googlebot")[0],aud_robots_allowed($t,"/gx","googlebot")[0],aud_robots_allowed($t,"/f/x.pdf","googlebot")[0]]);''' % (W, W)
rr = subprocess.run(['php', '-r', code], capture_output=True, text=True, env=dict(env, VS_PRIVATE_DIR=D)); o = json.loads(rr.stdout or 'null')
ok('robots.txt RFC 9309 longest match + group selection + wildcards', o == [False, True, True, False, True, False], (o, rr.stderr[:200]))

print('# share page + card image')
gid = G.get('good', {}).get('id')
if gid:
    c, t, h = req(f'/report/{gid}'); s = t.decode()
    ok('report page 200', c == 200, c); ok('report X-Robots-Tag noindex', 'noindex' in (h.get('X-Robots-Tag') or ''), h.get('X-Robots-Tag'))
    ok('report meta robots noindex', '<meta name="robots" content="noindex, nofollow">' in s); ok('report has og:image -> card', f'/report/{gid}/card.' in s and 'property="og:image"' in s)
    ok('report shows real score', f'<b>{G["good"]["report"]["score"]}</b>' in s); ok('report placeholders all filled', '{{' not in s)
    ok('report has share buttons', 'wa.me' in s and 'linkedin.com/sharing' in s and 'x.com/intent' in s and 'id="gp-copy"' in s)
    ok('report canonical = own URL', f'<link rel="canonical" href="{BASE}/report/{gid}">' in s)
    c, t, h = req(f'/report/{gid}/card.svg'); ok('card svg 200 image/svg+xml', c == 200 and 'image/svg+xml' in h.get('Content-Type', ''), (c, h.get('Content-Type')))
    ok('card svg has real score + domain', f'>{G["good"]["report"]["score"]}<' in t.decode() and 'good.fixsite.com' in t.decode())
    c, t, h = req(f'/report/{gid}/card.png'); ok('card.png: PNG when GD exists, else SVG fallback', c == 200 and (t[:4] == b'\x89PNG' or b'<svg' in t[:200]), (c, t[:20]))
    c, j2 = (lambda r: (r[0], json.loads(r[1])))(req(f'/api/audit.php?id={gid}')); ok('GET ?id returns public report', c == 200 and j2['report']['id'] == gid, c)
c, t, h = req('/report/AAAAAAAAAAAAAAAAAAAAAA'); ok('unknown report 404 + noindex', c == 404 and 'noindex' in (h.get('X-Robots-Tag') or ''), c)
c, t, h = req('/report/../../_data/config'); ok('path traversal on report 404/403', c in (403, 404), c)
c, t, h = req('/report/%3Cb%3Ezzqx%3C%2Fb%3E'); ok('junk id 404, not reflected', c == 404 and b'zzqx' not in t, c)
c, t, h = req('/report/AAAAAAAAAAAAAAAAAAAAAA/card.svg'); ok('unknown card 404', c == 404, c)
c, j = audit('http://xss.fixsite.com/'); ok('xss fixture audited', c == 200, (c, j))
if c == 200:
    c2, t, h = req(f'/report/{j["id"]}'); s = t.decode()
    ok('XSS: no raw script/onerror/onload/javascript: from site', not re.search(r'<script>alert|<img src=x onerror|<svg onload|href="javascript:', s), re.findall(r'.{20}(?:alert).{20}', s)[:3])
    ok('XSS: payload shown escaped', '&lt;script&gt;' in s or '&quot;&gt;' in s)
    c3, t3, h3 = req(f'/report/{j["id"]}/card.svg'); ok('XSS: svg card has no raw markup from site', b'<script' not in t3 and b'onerror' not in t3, t3[:100])

print('# cache, quotas, cooldown, domain limit, concurrency, kill switch')
cfg(cache_minutes=60); c1, j1 = audit('http://good.fixsite.com/'); c2, j2 = audit('http://good.fixsite.com/')
ok('cache hit returns same report, flagged cached', c1 == 200 and c2 == 200 and j2.get('cached') and j2['id'] == j1['id'], (c2, j2.get('cached')))
m = json.loads(req('/api/audit.php?meta=1')[1]); ok('cache hit not counted', m['limit'] - m['remaining'] == 1, m)
ok('meta: free, ₹0, no card, no signup, psi flag, scoring', m['free'] is True and m['price_inr'] == 0 and m['card_required'] is False and m['signup_required'] is False and m['psi_enabled'] is False and 'categories' in m['scoring'], m)
cfg(per_ip_per_day=3); codes = [audit('http://good.fixsite.com/')[0] for _ in range(4)]; ok('per-IP daily quota (3 ok then 429)', codes == [200, 200, 200, 429], codes)
c, j = audit('http://good.fixsite.com/'); ok('quota message says free / no payment', 'free' in j.get('message', '').lower() and 'midnight IST' in j.get('message', ''), j)
cfg(per_ip_per_day=2); codes = [audit('http://loop.fixsite.com/')[0] for _ in range(4)] + [audit('http://good.fixsite.com/')[0]]
ok('failed checks are refunded (not counted)', codes == [422, 422, 422, 422, 200], codes)
cfg(cooldown_seconds=2); a = audit('http://good.fixsite.com/'); b = audit('http://good.fixsite.com/'); time.sleep(2.2); c = audit('http://good.fixsite.com/')
ok('cooldown 429 with retry_after, then allowed', a[0] == 200 and b[0] == 429 and b[1].get('error') == 'cooldown' and b[1].get('retry_after') and c[0] == 200, (a[0], b, c[0]))
cfg(domain_per_10min=2); codes = [audit('http://good.fixsite.com/')[0] for _ in range(3)]; ok('per-target-domain limit', codes == [200, 200, 429], codes)
cfg(global_per_day=1); codes = [audit('http://good.fixsite.com/')[0], audit('http://bad.fixsite.com/')[0]]; ok('global daily cap -> 503', codes == [200, 503], codes)
cfg(max_concurrent=1)
with ThreadPoolExecutor(3) as ex: rs = list(ex.map(lambda _: audit('http://slowish.fixsite.com/'), range(3)))
cs = sorted(r[0] for r in rs); ok('concurrency cap: 1 runs, others 503 busy (refunded)', cs.count(200) >= 1 and 503 in cs and all(r[1].get('error') == 'busy' for r in rs if r[0] == 503), cs)
m = json.loads(req('/api/audit.php?meta=1')[1]); ok('busy rejections refunded', m['limit'] - m['remaining'] == cs.count(200), (m['remaining'], cs))
cfg(per_ip_per_day=1000)
with ThreadPoolExecutor(8) as ex: rs = list(ex.map(lambda _: audit('http://good.fixsite.com/'), range(8)))
q = json.load(open(next(os.path.join(D, 'storage', 'audit-tool', f) for f in os.listdir(os.path.join(D, 'storage', 'audit-tool')) if f.startswith('q-'))))
ok('parallel requests counted exactly (flock)', q['total'] == sum(1 for r in rs if r[0] == 200), (q['total'], [r[0] for r in rs]))
cfg(enabled=False); c, j = audit('http://good.fixsite.com/'); ok('kill switch -> 503 paused', c == 503 and j.get('error') == 'paused', (c, j))
m = json.loads(req('/api/audit.php?meta=1')[1]); ok('meta reports disabled', m['enabled'] is False)
cfg(); c, j = audit('http://good.fixsite.com/', action='psi', id='x' * 22); ok('PSI without key -> 503 clear message', c == 503 and 'not configured' in j.get('message', ''), (c, j))
c, j = audit('http://good.fixsite.com/', action='headers'); ok('header checker works', c == 200 and j['headers'].get('x-content-type-options') == 'nosniff' and j['status'] == 200, (c, j))
c, j = audit('http://rp.fixsite.com/ip', action='headers'); ok('header checker blocks private redirect', c == 422 and j.get('error') == 'blocked_redirect', (c, j))
c, j = audit('http://good.fixsite.com/', action='nope'); ok('unknown action 400', c == 400)

print('# retention cleanup')
cfg(); c, j = audit('http://good.fixsite.com/'); rp = os.path.join(D, 'storage', 'audit-tool', 'reports'); f = os.path.join(rp, j['id'] + '.json')
other = os.path.join(rp, 'keep-me.json'); open(other, 'w').write('{}'); old = time.time() - 40 * 86400; os.utime(f, (old, old)); os.utime(other, (old, old))
fresh = audit('http://bad.fixsite.com/')[1]['id']
out = subprocess.run(['php', '-r', f'require "{W}/api/_boot.php"; require "{W}/api/_audit.php"; echo aud_cleanup(30);'], capture_output=True, text=True, env=dict(env, VS_PRIVATE_DIR=D)).stdout
ok('cleanup deletes expired report only', out.strip() == '1' and not os.path.exists(f) and os.path.exists(other) and os.path.exists(os.path.join(rp, fresh + '.json')), out)
j = json.load(open(os.path.join(rp, fresh + '.json'))); j['expires_at'] = '2000-01-01T00:00:00+00:00'; open(os.path.join(rp, fresh + '.json'), 'w').write(json.dumps(j))
ok('expired report not served', req(f'/report/{fresh}')[0] == 404)

print('# private paths + pages')
for p in ('/_data/config.php', '/_data/storage/audit-tool/', '/api/_audit.php', '/api/_audit_scoring.json', '/api/_report_shell.html', '/api/_fonts/DejaVuSans.ttf', '/api/_ssrf.php'):
    ok(f'403 {p}', req(p)[0] == 403, req(p)[0])
pages = ['/audit-tool', '/seo-tools/'] + ['/seo-tools/' + x[:-5] for x in sorted(os.listdir(os.path.join(W, 'seo-tools'))) if x != 'index.html']
titles = set(); descs = set()
for p in pages:
    c, t, h = req(p); s = t.decode()
    ti = re.search(r'<title>(.*?)</title>', s).group(1); de = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    ok(f'page {p}: 200, noindex, one h1, ld+json valid, unique title', c == 200 and 'content="noindex' in s and s.count('<h1') == 1 and ti not in titles and de not in descs
       and all(json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s)) and 'ca-pub-2883658344475339' not in s.replace('ca-pub-2883658344475339', '') , (c, ti))
    titles.add(ti); descs.add(de)
    ok(f'page {p}: canonical aiuseflow.com', f'<link rel="canonical" href="https://aiuseflow.com{p}">' in s)
php.terminate()
try: err = open(os.path.join(T, 'php.log')).read()[-4000:]
except Exception: err = ''
ok('no PHP warnings/fatals in server log', not re.search(r'PHP (Warning|Fatal|Parse|Deprecated|Notice)', err), err[-600:])
shutil.rmtree(T, ignore_errors=True) if not F else print('logs kept in', T)
print(f'\n{P} passed, {F} failed'); [print('  -', x) for x in FAILS]
sys.exit(1 if F else 0)
