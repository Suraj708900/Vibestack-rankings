# Hostinger build only: strip the old contact address until the owner supplies a new one.
# Keeps the PayPal payee field ("paypal_email") so PayPal checkout keeps working.
import sys,os,re
P=sys.argv[1]; OLD='kamdevsuraj03@gmail.com'; PH='[contact email coming soon]'
n=0
for dp,_,fs in os.walk(P):
  for f in fs:
    if not f.endswith(('.html','.js','.json','.txt','.xml')): continue
    p=os.path.join(dp,f); s=open(p,encoding='utf-8',errors='surrogateescape').read()
    if OLD not in s: continue
    o=s
    s=s.replace(f' · <a href="mailto:{OLD}">{OLD}</a>','')
    s=re.sub(r'<a [^>]*href="mailto:'+re.escape(OLD)+r'[^"]*"[^>]*>.*?</a>',f'<span class="email-placeholder">{PH}</span>',s,flags=re.S)
    s=re.sub(r'("paypal_email"\s*:\s*")'+re.escape(OLD),r'\1@@PAYPAL@@',s)
    s=s.replace(OLD,PH).replace('@@PAYPAL@@',OLD)
    if s!=o: open(p,'w',encoding='utf-8',errors='surrogateescape').write(s); n+=1
print('email scrub: files changed',n)
# checkout.js: don't display the PayPal payee address (link still works)
cj=os.path.join(P,'checkout.js')
if os.path.exists(cj):
  s=open(cj).read(); s2=s.replace("to <b>'+H(C.paypal_email)+'</b> on PayPal","via the PayPal button below")
  if s2!=s: open(cj,'w').write(s2); print('checkout.js: payee address hidden')
# Footer label: "Privacy" -> "Privacy Policy" on every page; pages with a <footer> but no privacy link get one.
m=0
for dp,_,fs in os.walk(P):
  for f in fs:
    if not f.endswith('.html'): continue
    p=os.path.join(dp,f); s=open(p,encoding='utf-8',errors='surrogateescape').read(); o=s
    s=s.replace('<a href="/privacy">Privacy</a>','<a href="/privacy">Privacy Policy</a>')
    if '<footer' in s and 'href="/privacy"' not in s: s=s.replace('</footer>','<p><a href="/privacy">Privacy Policy</a></p></footer>',1)
    if s!=o: open(p,'w',encoding='utf-8',errors='surrogateescape').write(s); m+=1
print('footer privacy label: files changed',m)
# Google AdSense loader in <head> (skip redirect stubs, admin pages, Google verification file)
ADS='<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2883658344475339" crossorigin="anonymous"></script>'
a=0
for dp,_,fs in os.walk(P):
  for f in fs:
    if not f.endswith('.html') or f.startswith('admin') or re.match(r'google[0-9a-f]+\.html$',f): continue
    p=os.path.join(dp,f); s=open(p,encoding='utf-8',errors='surrogateescape').read()
    if 'http-equiv="refresh"' in s or 'ca-pub-2883658344475339' in s or '</head>' not in s: continue
    open(p,'w',encoding='utf-8',errors='surrogateescape').write(s.replace('</head>',ADS+'</head>',1)); a+=1
print('adsense head: files changed',a)
# Google Analytics 4 right after <head> (same page rules as AdSense)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import ga_tag
print('ga4 tag: files changed',len(ga_tag.inject(P)))
