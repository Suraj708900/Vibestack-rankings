import sys
BOX='<aside class="card" role="note" style="border-left:4px solid #f59e0b;padding:12px 16px;margin:1.5em 0"><p><strong>Disclaimer:</strong> This article is for educational purposes only and is not investment advice. AIUseFlow and the author are not SEBI-registered investment advisers or research analysts. Examples use hypothetical or simulated numbers. Trading involves risk, including loss of capital. Please do your own research and consult a SEBI-registered adviser before investing. See our <a href="/disclaimer">full disclaimer</a>.</p></aside>'
for p in sys.argv[1:]:
    t=open(p,encoding='utf-8').read()
    if 'not SEBI-registered investment advisers' in t: print('skip',p); continue
    k='<section class="card author-box"'; assert t.count(k)==1,p
    open(p,'w',encoding='utf-8').write(t.replace(k,BOX+k)); print('ok',p)
