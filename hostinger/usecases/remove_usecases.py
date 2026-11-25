#!/usr/bin/env python3
"""Remove the use-case cards tag from preview pages. Usage: remove_usecases.py FILELIST (from preview/)."""
import sys
TAG = '<link rel="stylesheet" href="/assets/usecases/usecases-d0cd5815b4b6.css" data-usecases><script src="/assets/usecases/usecases-a1608bd3d6c1.js" defer data-usecases></script>'
n=0; miss=[]
for f in open(sys.argv[1]).read().split():
    s=open(f,encoding="utf-8",errors="surrogateescape").read()
    if TAG in s:
        open(f,"w",encoding="utf-8",errors="surrogateescape").write(s.replace(TAG,"",1))
        n+=1
    else:
        miss.append(f)
print("removed",n,"missing",len(miss),miss[:5])
