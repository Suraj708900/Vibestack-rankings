#!/usr/bin/env python3
"""Insert the rotating use-case cards tag before </head> on preview pages.
Usage (from preview docroot): python3 inject_usecases.py FILELIST
Only adds the tag; the rest of each file stays byte-identical.
"""
import sys, re
TAG = '<link rel="stylesheet" href="/assets/usecases/usecases-d0cd5815b4b6.css" data-usecases><script src="/assets/usecases/usecases-a1608bd3d6c1.js" defer data-usecases></script>'
HEAD = re.compile(r"</head>", re.I)

n_ok = n_has = n_skip = 0
skipped = []
by = {}

def kind(path):
    rel = path[2:] if path.startswith("./") else path
    if "/" not in rel:
        return "(root)"
    return rel.split("/")[0]

files = open(sys.argv[1], encoding="utf-8").read().split()
for f in files:
    try:
        s = open(f, encoding="utf-8", errors="surrogateescape").read()
    except OSError as e:
        n_skip += 1
        skipped.append((f, "unreadable"))
        continue
    k = kind(f)
    if "data-usecases" in s and TAG in s:
        n_has += 1
        by[k] = by.get(k, 0)  # already present, not counted as updated this run
        continue
    if "data-usecases" in s:
        n_skip += 1
        skipped.append((f, "partial-or-different-tag"))
        continue
    if "<head" not in s.lower():
        n_skip += 1
        skipped.append((f, "no-<head>"))
        continue
    m = HEAD.search(s)
    if not m:
        n_skip += 1
        skipped.append((f, "no-</head>"))
        continue
    s2 = s[:m.start()] + TAG + s[m.start():]
    # safety: only the tag was inserted
    if s2.replace(TAG, "", 1) != s:
        n_skip += 1
        skipped.append((f, "safety-mismatch"))
        continue
    open(f, "w", encoding="utf-8", errors="surrogateescape").write(s2)
    n_ok += 1
    by[k] = by.get(k, 0) + 1

print("updated", n_ok, "already", n_has, "skipped", n_skip)
print("updated_by_type")
for k, v in sorted(by.items(), key=lambda kv: (-kv[1], kv[0])):
    if v:
        print(f"  {k}: {v}")
if skipped:
    print("skipped_detail")
    for f, why in skipped[:80]:
        print(f"  {f} ({why})")
