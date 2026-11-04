"""Homepage re-layout (2026-11-04, Suraj): AI content + monetization on top, the 50 utility tools lower.
Usage: python3 hostinger/home_layout.py live-index.html out.html [--preview]
Works on the LIVE homepage HTML (source of truth); keeps head/SEO/schema/asset pins untouched."""
import re,sys
src,out=sys.argv[1],sys.argv[2]; h=open(src).read()
def cut(start_pat,end_pat):
    global h
    i=h.index(start_pat); j=h.index(end_pat,i)+len(end_pat); blk=h[i:j]; h=h[:i]+h[j:]; return blk
# 1) hero copy: AI-focused, quick links instead of PDF/Invoice/QR/Photo buttons
h=h.replace('<p>Explore useful AI tools and get everyday work done with 50 free utilities for PDFs, photos, business and writing.</p>',
 '<p>Find the right AI tool fast: an independent AI directory with honest pricing notes, editor&rsquo;s picks and a free AI playground.</p>',1)
old_pop=re.search(r'<div class="auf-home-popular">.*?</div>',h).group(0)
new_pop=('<nav class="auf-home-popular" aria-label="Start here"><span>START HERE</span>'
 '<a class="auf-qlink" href="/directory/">AI tools directory ↗</a>'
 '<a class="auf-qlink" href="/ai-playground">Free AI playground ↗</a>'
 '<a class="auf-qlink" href="/tools/image-compressor/">Image compressor ↗</a>'
 '<a class="auf-qlink" href="/products.html">Digital products ↗</a>'
 '<a class="auf-qlink" href="#trending">Editor&rsquo;s AI picks ↓</a>'
 '<a class="auf-qlink" href="/compare.html">Compare AI tools ↗</a>'
 '<a class="auf-qlink" href="#free-tools">Free tools (50 utilities) ↓</a></nav>'
 '<div class="auf-home-cta"><a class="auf-cta-main" href="/advertise.html">Advertise / Get featured</a>'
 '<a class="auf-cta-alt" href="/products.html">Our AI products</a><a class="auf-cta-alt" href="/contact.html">Contact</a></div>')
h=h.replace(old_pop,new_pop,1)
h=h.replace('<div class="auf-home-proof"><span>₹0 basic utilities</span><span>No login for basics</span><span>Browser-based file processing</span></div>',
 '<div class="auf-home-proof"><span>Independent picks</span><span>Pricing notes</span><span>Affiliate links disclosed</span></div>',1)
for a,b in (('<span>PDF</span>','<span>AI</span>'),('<span>IMAGE</span>','<span>PICKS</span>'),('<span>INVOICE</span>','<span>COMPARE</span>')):
    h=h.replace(a,b,1)
h=h.replace("placeholder=\"Try ‘make my photo 50KB’ or ‘create an invoice’\"","placeholder=\"Search the 50 free utility tools\"",1)
# 2) move utility block (free-tools + workspace) down, just before the Agent Tools teaser
i=h.index('<section id="free-tools"'); j=h.index('<section class="start-here"',i); util=h[i:j]; h=h[:i]+h[j:]
util=('<h2 class="auf-util-kicker" id="utility-tools">Free utility tools: PDF, image, invoice, QR &amp; more</h2>'+util)
h=h.replace('<section class="at-teaser">',util+'<section class="at-teaser">',1)
# 3) own products teaser up: right after start-here; monetization strip after Klap
pt=cut('<section class="showcase p-teaser">','</section>')
h=h.replace('<!--home-playground-->','<!--home-playground-->'+pt,1)
strip=('<section class="auf-work" aria-labelledby="auf-work-title"><h2 id="auf-work-title">Work with AIUseFlow</h2>'
 '<p>Reach people who are choosing AI tools. Sponsored placements are always labelled.</p><div class="auf-work-row">'
 '<a href="/advertise.html"><b>Advertise / Get featured</b><span>Plans from $30, see the advertise page.</span></a>'
 '<a href="/products.html"><b>Our AI products</b><span>Paid kits and guides by Suraj Kumar.</span></a>'
 '<a href="/contact.html"><b>Contact us</b><span>Partnerships, listings, questions.</span></a></div></section>')
k=h.index('</section>',h.index('id="featured-klap"'))+len('</section>'); h=h[:k]+strip+h[k:]
css=('<style id="auf-home-layout">.auf-home-popular{display:flex;flex-wrap:wrap;gap:8px;align-items:center}'
 '.auf-qlink{display:inline-block;padding:7px 12px;border:1px solid currentColor;border-radius:999px;text-decoration:none;font-size:.9rem;color:#ece8ff!important;border-color:rgba(236,232,255,.45)}'
 '.auf-home-cta{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}.auf-home-cta a{padding:10px 16px;border-radius:10px;text-decoration:none;font-weight:600}'
 '.auf-cta-main{background:#7c3aed;color:#fff!important}.auf-cta-alt{border:1px solid rgba(236,232,255,.6);color:#ece8ff!important}'
 '.auf-work{max-width:1100px;margin:24px auto;padding:0 18px}.auf-work-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}'
 '.auf-work-row a{display:block;padding:14px;border:1px solid rgba(127,127,127,.35);border-radius:12px;text-decoration:none}.auf-work-row span{display:block;font-size:.9rem;opacity:.8;margin-top:4px}'
 '.auf-util-kicker{max-width:1100px;margin:40px auto 0;padding:0 18px}</style>')
h=h.replace('</head>',css+'</head>',1)
if '--preview' in sys.argv:
    h=re.sub(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^"]*"[^>]*></script>','',h)
    h=h.replace('</head>','<meta name="robots" content="noindex, nofollow"></head>',1)
    h=re.sub(r'(<body[^>]*>)',r'\1<div class="staging-ribbon" role="note" style="position:relative;z-index:9999;padding:4px 10px;background:#b45309;color:#fff;font:600 12px/1.4 system-ui;text-align:center">PREVIEW (staging): not the live site · noindex</div>',h,count=1)
open(out,'w').write(h)
