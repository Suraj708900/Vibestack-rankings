#!/usr/bin/env python3
"""Switch preview pages between dark and light theme tags. Usage: switch_theme.py dark|light FILELIST (run in preview/)."""
import sys
DARK='<link rel="stylesheet" href="/assets/site-dark/site-dark-6a8f68e746da.css" data-site-dark><script>(function(d){d.classList.add("sd-dark");d.dataset.theme="dark";new MutationObserver(function(){if(d.dataset.theme!=="dark")d.dataset.theme="dark"}).observe(d,{attributes:true,attributeFilter:["data-theme"]})})(document.documentElement)</script>'
LIGHT='<link rel="stylesheet" href="/assets/site-light/site-light-8fac88840e2d.css" data-site-dark><script>(function(d){d.classList.remove("sd-dark");d.classList.add("sl-light");d.dataset.theme="light";new MutationObserver(function(){if(d.dataset.theme!=="light")d.dataset.theme="light"}).observe(d,{attributes:true,attributeFilter:["data-theme"]})})(document.documentElement)</script>'
to=sys.argv[1]; a,b=(DARK,LIGHT) if to=='light' else (LIGHT,DARK)
n=0;miss=[]
for f in open(sys.argv[2]).read().split():
    s=open(f,encoding='utf-8',errors='surrogateescape').read()
    if s.count(a)==1: open(f,'w',encoding='utf-8',errors='surrogateescape').write(s.replace(a,b)); n+=1
    elif s.count(b)!=1: miss.append(f)
print('switched',n,'to',to,'missing',len(miss),miss[:5])
