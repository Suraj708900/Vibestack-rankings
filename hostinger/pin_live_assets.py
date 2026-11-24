#!/usr/bin/env python3
"""Pin HTML refs to the CURRENT LIVE style.min.css / site.min.js (hostinger/live-assets/).
usage: pin_live_assets.py <dir-or-html>... [--copy-assets DIR]
Rewrites /style.min.css?v=<hex> and /site.min.js?v=<hex> to md5[:10] of the live copies; nothing else.
Update live-assets/ whenever live style.min.css / site.min.js change (2026-10-31: e877414890 / 5ad6315f63; 2026-11-24 site.min.js -> f364d85a30, +Agent Skills nav link)."""
import hashlib,os,re,sys,shutil,glob
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'live-assets')
V={a:hashlib.md5(open(os.path.join(H,a),'rb').read()).hexdigest()[:10] for a in ('style.min.css','site.min.js') if os.path.exists(os.path.join(H,a))}
args=sys.argv[1:]; cp=None
if '--copy-assets' in args: i=args.index('--copy-assets'); cp=args[i+1]; del args[i:i+2]
if cp:
    for a in V: shutil.copyfile(os.path.join(H,a),os.path.join(cp,a))
files=[]
for p in args: files+= [p] if os.path.isfile(p) else glob.glob(os.path.join(p,'**','*.html'),recursive=True)
n=0
for f in files:
    s=open(f,encoding='utf-8').read(); o=s
    for a,h in V.items(): s=re.sub(r'/'+re.escape(a)+r'\?v=[0-9a-f]+',f'/{a}?v={h}',s)
    if s!=o: open(f,'w',encoding='utf-8').write(s); n+=1
print('pin_live_assets',V,'files changed',n,'of',len(files))
