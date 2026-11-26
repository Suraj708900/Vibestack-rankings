import os,re,json,glob,html,sys
D=sys.argv[1]; out={}
for f in sorted(glob.glob(D+'/t/*.html'))+sorted(glob.glob(D+'/tools/*.html')):
    s=open(f,encoding='utf-8',errors='ignore').read()
    if 'http-equiv="refresh"' in s.lower(): continue
    rel='/'+os.path.relpath(f,D); u=None
    for m in re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>',s,re.S):
        try: j=json.loads(m.group(1))
        except Exception: continue
        for x in (j if isinstance(j,list) else j.get('@graph',[j])):
            if isinstance(x,dict) and 'Application' in str(x.get('@type','')) and isinstance(x.get('url'),str) and 'aiuseflow' not in x['url']: u=x['url']; break
        if u: break
    pr=None
    for m in re.finditer(r'<a[^>]+href="(https?://[^"]+)"[^>]*rel="[^"]*nofollow',s):
        h=html.unescape(m.group(1))
        if 'aiuseflow' in h: continue
        if not u: u=h
        if re.search(r'pric|plans',h,re.I) and not pr: pr=h
    if u: out[rel]={'url':u,'pricing':pr}
json.dump(out,open('/tmp/flo-urls.json','w'))
print(len(out), sum(1 for v in out.values() if v['pricing']))
