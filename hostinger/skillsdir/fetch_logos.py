#!/usr/bin/env python3
"""Download each repo owner's official GitHub avatar once (https://github.com/OWNER.png?size=96) -> img/logos/OWNER.webp (80x80).
usage: fetch_logos.py SNAPSHOT.json   (polite: 1 request/second, skips owners already downloaded)"""
import io, json, os, re, sys, time, urllib.request
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img', 'logos'); os.makedirs(OUT, exist_ok=True)
snap = json.load(open(sys.argv[1]))
owners = sorted({s['repo'].split('/')[0] for s in snap['skills']}, key=str.lower)
done = {}
for o in owners:
    if not re.match(r'^[A-Za-z0-9_.-]+$', o): continue
    f = os.path.join(OUT, o.lower() + '.webp')
    if not os.path.exists(f):
        req = urllib.request.Request(f'https://github.com/{o}.png?size=96', headers={'User-Agent': 'AIUseFlow-logo-fetch (+https://aiuseflow.com/contact.html)'})
        try:
            with urllib.request.urlopen(req, timeout=20) as r: data = r.read()
            im = Image.open(io.BytesIO(data)).convert('RGBA').resize((80, 80), Image.LANCZOS)
            im.save(f, 'WEBP', quality=82, method=6)
        except Exception as ex:
            print('FAIL', o, ex, file=sys.stderr); continue
        time.sleep(1)
    done[o] = 'logos/' + o.lower() + '.webp'
json.dump(done, open(os.path.join(HERE, 'logos.json'), 'w'), indent=0, sort_keys=True)
print(len(owners), 'owners,', len(done), 'logos')
