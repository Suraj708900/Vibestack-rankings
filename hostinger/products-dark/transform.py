import re,hashlib,shutil,sys
src=open('/workspace/products-dark-live/src/live-products.html').read()
css=open('products-dark.css').read()
h=hashlib.sha256(css.encode()).hexdigest()[:12]
cssname=f'products-dark-{h}.css'
import os
for f in os.listdir('assets/products-dark'): os.remove('assets/products-dark/'+f)
open('assets/products-dark/'+cssname,'w').write(css)
s=src
def rep(old,new,count=1):
    global s
    n=s.count(old)
    assert n==count,(old[:80],n)
    s=s.replace(old,new)
# 1 html class + force dark theme on this page only (stored preference untouched)
rep('<html lang="en" dir="ltr">','<html lang="en" dir="ltr" class="pd-dark" data-theme="dark">')
old_theme=re.search(r'<script>\(function\(\)\{try\{var t=localStorage.getItem\("vs-theme"\).*?</script>',s).group(0)
rep(old_theme,'<script>(function(){var d=document.documentElement;d.dataset.theme="dark";d.dataset.themePref="dark"})()</script>')
# 2 head: bing verification + scoped css (after store css)
rep('<link rel="canonical" href="https://aiuseflow.com/products.html">','<link rel="canonical" href="https://aiuseflow.com/products.html"><meta name="msvalidate.01" content="8B2EBE938D4C8508A6C5F6930240B19B" />')
rep('<link rel="stylesheet" href="/assets/products-smart/store-a339c5d23704.css" data-products-smart-style>','<link rel="stylesheet" href="/assets/products-smart/store-a339c5d23704.css" data-products-smart-style><link rel="stylesheet" href="/assets/products-dark/%s" data-products-dark-style>'%cssname)
# 3 hero -> preview hero
a=s.index('<section class="p-hero"'); b=s.index('</section>',a)+len('</section>')
import re as _re
oldhero=s[a:b]
keep_sub=_re.search(r'<p class="sub">Our own products.*?</p>',oldhero).group(0)
keep_hi=_re.search(r'<p class="p-hi">Practical AI tools.*?</p>',oldhero).group(0)
keep_free=_re.search(r'<a href="/#free-tools">Looking for ₹0 utilities\?</a>',oldhero).group(0)
hero=('<section class="pd-hero" aria-labelledby="products-title"><div><div class="pd-eyebrow">AIUSEFLOW DIGITAL MARKETPLACE</div>'
 '<h1 id="products-title">Everything AI.<br><em>One Marketplace.</em></h1>'
 '<p>Buy practical AI products, workflows, agents, source code, templates and business kits. Built for real work, not empty promises.</p>'
 '<div class="pd-hero-actions"><a class="pd-btn" href="#products-catalog">Explore Products →</a><a class="pd-btn ghost" href="#featured">★ Featured Products</a></div></div>'
 '<div class="pd-orb" aria-hidden="true"><span>Practical AI for study, work and growth</span></div></section>')
s=s[:a]+hero+s[b:]
# 4 catalog -> sidebar + main
a=s.index('<h2 id="products-catalog">'); g=s.index('<div class="sc-grid p-grid">')
head=s[a:g]
h2=re.match(r'<h2 id="products-catalog">Our paid AI products</h2><p class="sub">(.*?)</p>',head); assert h2
goals=re.search(r'<div class="p-smart-goals".*?</div>',head).group(0)
controls=re.search(r'<section class="p-smart-controls".*?</section>',head).group(0)
cbar=re.search(r'<div class="p-smart-compare-bar">.*?</div>',head).group(0)
empty=re.search(r'<div class="p-smart-empty".*?</div>',head).group(0)
assert len(h2.group(0))+len(goals)+len(controls)+len(cbar)+len(empty)==len(head),'unexpected markup between'
mot='<div class="p-smart-motion-row"><button type="button" data-store-motion aria-pressed="false">Pause animation</button></div>'
m=s.index(mot,g)
grid=s[g:m]
new=('<div class="pd-layout" id="featured"><aside class="pd-side" aria-label="Product filters"><h3>Filters</h3>'+controls+
     '<hr><strong>Shop by goal</strong>'+goals+'</aside><div class="pd-main">'
     '<div class="pd-sec-head"><div><span class="pd-eyebrow">★ Featured · AIUseFlow-owned products</span>'
     '<h2 id="products-catalog">Our paid AI products</h2></div></div>'
     '<div class="pd-intro">'+keep_hi+keep_sub.replace('</p>',' '+keep_free+'</p>')+'</div><p class="sub">'+h2.group(1)+'</p>'+cbar+empty+grid+mot+'</div></div>')
s=s[:a]+new+s[m+len(mot):]
# 5 featured highlight on the two products the old live hero artwork showcased
for pid in ('ai-learning-kit','content-creator-ai-pack'):
    rep(f'<article class="card sc-card p-card pe" id="{pid}"><div class="ph">',f'<article class="card sc-card p-card pe pd-featured" id="{pid}"><div class="ph"><span class="pd-feat">★ Featured</span>')
# 6 keep theme dark if any script flips it
rep('<script src="/smart-experience.js?v=20261101-2" defer></script></body>','<script src="/smart-experience.js?v=20261101-2" defer></script><script>(function(){var d=document.documentElement;new MutationObserver(function(){if(d.dataset.theme!=="dark")d.dataset.theme="dark"}).observe(d,{attributes:true,attributeFilter:["data-theme"]})})()</script></body>')
# site.min.js was updated 24 Nov (Agent Skills nav); point at its current md5[:10]
rep('/site.min.js?v=5ad6315f63','/site.min.js?v=f364d85a30')
open('products.html','w').write(s)
print(cssname,len(src),len(s))
