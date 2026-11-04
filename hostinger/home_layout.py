"""Homepage re-layout (2026-11-04, Suraj): AI content + monetization on top, the 50 utility tools lower.
Usage: python3 hostinger/home_layout.py live-index.html out.html [--preview]
Works on the LIVE homepage HTML (source of truth); keeps head/SEO/schema/asset pins untouched."""
import re,sys
src,out=sys.argv[1],sys.argv[2]; h=open(src).read(); FULL=h
HSEARCH=re.search(r'<label class="auf-home-search">.*?</label>',h,re.S).group(0); HPOP=re.search(r'<div class="auf-home-popular">.*?</div>',h,re.S).group(0)
RIB='<div class="staging-ribbon" role="note" style="position:relative;z-index:9999;padding:4px 10px;background:#b45309;color:#fff;font:600 12px/1.4 system-ui;text-align:center">PREVIEW (staging): not the live site · noindex</div>'
def cut(start_pat,end_pat):
    global h
    i=h.index(start_pat); j=h.index(end_pat,i)+len(end_pat); blk=h[i:j]; h=h[:i]+h[j:]; return blk
# 1) hero copy: AI-focused, quick links instead of PDF/Invoice/QR/Photo buttons
h=h.replace('<p>Explore useful AI tools and get everyday work done with 50 free utilities for PDFs, photos, business and writing.</p>',
 '<p>Find the right AI tool fast: an independent AI directory with honest pricing notes, editor&rsquo;s picks and a free AI playground.</p>',1)
old_pop=re.search(r'<div class="auf-home-popular">.*?</div>',h).group(0)
# 4 "start here" cards moved INTO the hero (Suraj 2026-11-04 23:53); separate start-here section removed
_si=h.index('<section class="start-here"'); _se=h.index('</section>',_si)+len('</section>')
_sh=h[_si:_se]; h=h[:_si]+h[_se:]
SHGRID=re.search(r'<div class="sh-grid">.*?</div>\s*(?=</section>)',_sh,re.S).group(0).replace('class="sh-grid"','class="sh-grid auf-hero-cards" role="group" aria-label="Start here"',1)
new_pop=(SHGRID+'<div class="auf-home-cta"><a class="auf-cta-main" href="/advertise.html">Advertise / Get featured</a>'
 '<a class="auf-cta-alt" href="/products.html">Our AI products</a><a class="auf-cta-alt" href="/contact.html">Contact</a></div>')
h=h.replace(old_pop,new_pop,1)
h=h.replace('<div class="auf-home-proof"><span>₹0 basic utilities</span><span>No login for basics</span><span>Browser-based file processing</span></div>',
 '<div class="auf-home-proof"><span>Independent picks</span><span>Pricing notes</span><span>Affiliate links disclosed</span></div>',1)
for a,b in (('<span>PDF</span>','<span>AI</span>'),('<span>IMAGE</span>','<span>PICKS</span>'),('<span>INVOICE</span>','<span>COMPARE</span>')):
    h=h.replace(a,b,1)
h=h.replace("placeholder=\"Try ‘make my photo 50KB’ or ‘create an invoice’\"","placeholder=\"Search tools, e.g. ‘compress image’\"",1)
# 2) move utility block (free-tools + workspace) down, just before the Agent Tools teaser
i=h.index('<section id="free-tools"'); j=h.index('<!--home-playground-->',i); util=h[i:j]; h=h[:i]+h[j:]
h=h.replace('<section class="at-teaser">','<p class="auf-free-link"><a href="/free-tools.html">Free tools</a> (PDF, image, invoice, QR and more) are on their own page.</p><section class="at-teaser">',1)
# hero: drop utility search, utility proof row and PDF/IMAGE/INVOICE visual (Suraj 2026-11-04 screenshots)
h=re.sub(r'<label class="auf-home-search">.*?</label>','',h,count=1,flags=re.S)
h=re.sub(r'<div class="auf-home-proof">.*?</div>','',h,count=1,flags=re.S)
vi=h.index('<div class="auf-home-visual">'); ve=h.index('</section>',vi); h=h[:vi]+h[ve:]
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
 '.auf-hero-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:18px 0 6px}@media(max-width:360px){.auf-hero-cards{grid-template-columns:1fr}}@media(min-width:900px){.auf-hero-cards{grid-template-columns:repeat(4,minmax(0,1fr))}}.auf-hero-cards .sh-card{display:flex;flex-direction:column;gap:4px;padding:12px;border:1px solid rgba(236,232,255,.25);border-radius:12px;background:rgba(255,255,255,.06);color:#ece8ff!important;text-decoration:none;min-width:0}.auf-hero-cards .sh-card:hover,.auf-hero-cards .sh-card:focus-visible{border-color:rgba(236,232,255,.7);background:rgba(255,255,255,.1)}.auf-hero-cards .sh-card b{color:#fff;font-size:.95rem}.auf-hero-cards .sh-card span:not(.sh-ic){font-size:.8rem;opacity:.8}.auf-free-link{max-width:1100px;margin:28px auto;padding:0 18px;font-size:.95rem}.auf-free-link a{font-weight:600}.auf-home-hero{grid-template-columns:1fr!important}</style>')
h=h.replace('</head>',css+'</head>',1)
if '--preview' in sys.argv:
    h=re.sub(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^"]*"[^>]*></script>','',h)
    h=h.replace('</head>','<meta name="robots" content="noindex, nofollow"></head>',1)
    h=re.sub(r'(<body[^>]*>)',r'\1<div class="staging-ribbon" role="note" style="position:relative;z-index:9999;padding:4px 10px;background:#b45309;color:#fff;font:600 12px/1.4 system-ui;text-align:center">PREVIEW (staging): not the live site · noindex</div>',h,count=1)
h=h.replace('href="/#free-tools"','href="/free-tools.html"')
h=h.replace('</head>','<script>if(location.hash==="#free-tools")location.replace("/free-tools.html")</script></head>',1)
open(out,'w').write(h)
# dedicated free tools page (same head/scripts as the live homepage, main = the 50-tool panel only)
f=FULL
a=f.index('<main>')+len('<main>'); z=f.index('</main>')
f=f[:a]+'<h1 class="auf-util-kicker" style="max-width:1100px;margin:28px auto 0;padding:0 18px">Free tools</h1><p style="max-width:1100px;margin:6px auto 0;padding:0 18px">50 free utilities for PDFs, photos, invoices, QR codes, writing and developers. Basics need no login.</p><div style="max-width:1100px;margin:12px auto 0;padding:0 18px">'+HSEARCH+HPOP+'</div>'+util+f[z:]
f=re.sub(r'<script type="application/ld\+json">.*?</script>','',f,flags=re.S)
f=re.sub(r'<title>.*?</title>','<title>Free Tools: PDF, Image, Invoice, QR and More | AIUseFlow</title>',f,count=1)
f=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="50 free browser tools: merge PDF, photo to PDF, image compressor, invoice generator, QR code, photo size KB and more.">',f,count=1)
f=f.replace('<link rel="canonical" href="https://aiuseflow.com/">','<link rel="canonical" href="https://aiuseflow.com/free-tools.html">',1)
f=re.sub(r'<link rel="alternate" hreflang[^>]*>','',f)
f=re.sub(r'<meta property="og:url" content="[^"]*">','<meta property="og:url" content="https://aiuseflow.com/free-tools.html">',f)
if '--preview' in sys.argv:
    f=re.sub(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^"]*"[^>]*></script>','',f)
    f=f.replace('</head>','<meta name="robots" content="noindex, nofollow"></head>',1)
    f=re.sub(r'(<body[^>]*>)',r'\1'+RIB,f,count=1)
f=f.replace('<body data-page="home"','<body data-page="free-tools"',1)
f=re.sub(r'<script src="/app\.min\.js[^"]*"[^>]*></script>','',f)  # homepage-rankings script; needs #cat which this page has not
f=f.replace('href="/#free-tools"','href="/free-tools.html"')
open(out.replace('.html','')+'.free-tools.html','w').write(f)
