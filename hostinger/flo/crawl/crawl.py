#!/usr/bin/env python3
"""Polite offline fact check of official tool sites for Flo (no AI). robots.txt respected, 1 req/s per host,
16 hosts at a time (never two requests to one host at once), 10 s timeout, HTML only, max 1.5 MB. Output: flo-sites.json keyed by our tool page URL."""
import json, re, time, html, sys, datetime, threading
from urllib.parse import urlsplit, urljoin
from urllib import robotparser
from concurrent.futures import ThreadPoolExecutor
import requests
UA = 'AIUseFlowFactCheck/1.0 (+https://aiuseflow.com/about.html; checks public tool pages for our directory)'
URLS = json.load(open(sys.argv[1])); OUT = sys.argv[2]
TODAY = datetime.date.today().isoformat()
S = requests.Session(); S.headers.update({'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml', 'Accept-Language': 'en'})
def clean(t, n=220):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t or '')); t = re.sub(r'\s+', ' ', t).strip()
    return t[:n].rsplit(' ', 1)[0] + '…' if len(t) > n else t
def meta(s, name):
    for pat in (r'<meta[^>]+(?:name|property)=["\']%s["\'][^>]*content=["\']([^"\']*)' % re.escape(name), r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:name|property)=["\']%s["\']' % re.escape(name)):
        m = re.search(pat, s, re.I)
        if m: return clean(m.group(1), 260)
    return ''
PRICE = re.compile(r'(free (plan|tier|forever|trial|version|to start|to use)|\$\s?\d[\d,.]*|₹\s?\d|€\s?\d|£\s?\d|\d+\s?(usd|inr)\b|per (month|user|seat)|/\s?mo(nth)?\b|open[- ]source|pay as you go)', re.I)
def price_lines(s):
    body = re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>', ' ', s)
    out = []
    for blk in re.split(r'(?i)</?(?:p|li|h[1-6]|div|td|span|section|br)[^>]*>', body):
        t = clean(blk, 400)
        if 12 <= len(t) <= 140 and PRICE.search(t) and t not in out and not re.search(r'cookie|©|copyright|newsletter', t, re.I):
            out.append(t)
        if len(out) >= 4: break
    return out
robots = {}
def allowed(u):
    p = urlsplit(u); base = '%s://%s' % (p.scheme, p.netloc)
    if base not in robots:  # each host is handled by one thread only, so no lock is needed
        rp = robotparser.RobotFileParser()
        try:
            r = S.get(base + '/robots.txt', timeout=8)
            if r.status_code >= 500: rp = None
            elif r.status_code >= 400: rp.parse([])
            else: rp.parse(r.text[:200000].splitlines())
        except Exception: rp.parse([])  # unreachable robots.txt: page fetch decides
        robots[base] = rp; time.sleep(1)
    rp = robots[base]
    return rp is not None and rp.can_fetch(UA, u)
def get(u):
    if not allowed(u): return None, 'blocked by robots.txt'
    try:
        r = S.get(u, timeout=10, stream=True, allow_redirects=True)
        ct = r.headers.get('content-type', '')
        if r.status_code != 200: return None, 'HTTP %d' % r.status_code
        if 'html' not in ct: return None, 'not HTML'
        b = b''; t0 = time.time()
        for ch in r.iter_content(65536):
            b += ch
            if len(b) > 1500000 or time.time() - t0 > 15: break
        r.close()
        try: txt = b.decode('utf-8')
        except UnicodeDecodeError: txt = b.decode(r.encoding or 'latin-1', 'ignore')
        return (r.url, txt), None
    except Exception as e: return None, type(e).__name__
    finally: time.sleep(1)
def one(item):
    page, v = item; rec = {'src': v['url'], 'checked': TODAY, 'ok': False}
    res, err = get(v['url'])
    if not res: rec['err'] = err; return page, rec
    fin, s = res
    title = clean((re.search(r'(?is)<title[^>]*>(.*?)</title>', s) or [None, ''])[1], 120)
    desc = meta(s, 'description') or meta(s, 'og:description')
    h1 = [clean(x, 120) for x in re.findall(r'(?is)<h1[^>]*>(.*?)</h1>', s)][:1]
    h2 = [t for t in (clean(x, 100) for x in re.findall(r'(?is)<h2[^>]*>(.*?)</h2>', s)) if len(t) > 3][:4]
    if not (title or desc or h1): rec['err'] = 'empty page (probably needs JavaScript)'; return page, rec
    if re.search(r'just a moment|attention required|access denied|verify you are human|captcha', title + ' ' + (h1[0] if h1 else ''), re.I):
        rec['err'] = 'bot check page'; return page, rec
    rec.update(ok=True, final=fin, title=title, desc=desc, h1=h1[0] if h1 else '', h2=h2, price=price_lines(s))
    if v.get('pricing') and urlsplit(v['pricing']).netloc:
        r2, e2 = get(v['pricing'])
        if r2: rec['pricing_url'] = r2[0]; rec['price'] = price_lines(r2[1]) or rec['price']
    return page, rec
# group by host so one host is never hit in parallel
byhost = {}
for k, v in URLS.items(): byhost.setdefault(urlsplit(v['url']).netloc.lower().removeprefix('www.'), []).append((k, v))
res = {}; lock = threading.Lock()
import os
if os.path.exists(OUT):
    try: res = {k: v for k, v in json.load(open(OUT)).items() if v.get('ok')}
    except Exception: res = {}
def host_job(items):
    for it in items:
        if it[0] in res: continue
        k, r = one(it)
        with lock:
            res[k] = r
            if len(res) % 50 == 0: print(len(res), 'done', sum(1 for x in res.values() if x['ok']), 'ok', flush=True); json.dump(res, open(OUT, 'w'), ensure_ascii=False)
with ThreadPoolExecutor(16) as ex: list(ex.map(host_job, byhost.values()))
json.dump(res, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print('total', len(res), 'ok', sum(1 for x in res.values() if x['ok']), 'failed', Counter(x.get('err') for x in res.values() if not x['ok']).most_common(8))
