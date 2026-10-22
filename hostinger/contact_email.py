# Hostinger build: show the public contact mailbox (CONTACT_EMAIL) across the site.
# Runs AFTER scrub_email.py: fills the "[contact email coming soon]" placeholders, adds a footer mailto,
# contact/about/products help lines, Organization contactPoint and an llms.txt contact line.
# The PayPal payee (paypal_email) is never touched.
import sys,os,re
P=sys.argv[1]; EM=os.environ.get('CONTACT_EMAIL','').strip()
if not EM: print('contact email: CONTACT_EMAIL not set, skipped'); sys.exit(0)
A=f'<a href="mailto:{EM}">{EM}</a>'
PH='<span class="email-placeholder">[contact email coming soon]</span>'
ORG='"@type": "Organization", "@id": "https://aiuseflow.com/#org"'
CP=f', "contactPoint": {{"@type": "ContactPoint", "contactType": "customer support", "email": "{EM}", "availableLanguage": ["en", "hi"]}}'
n=0
for dp,_,fs in os.walk(P):
  if '/_data' in dp or dp.endswith('/api'): continue
  for f in fs:
    p=os.path.join(dp,f); rel=os.path.relpath(p,P)
    if not f.endswith(('.html','.js','.json','.txt')): continue
    s=open(p,encoding='utf-8',errors='surrogateescape').read(); o=s
    s=s.replace(PH,A).replace('[contact email coming soon]',EM)
    if f.endswith('.html'):
      # footer: mailto next to the owner line
      s=re.sub(r'(<div class="ft-bot"><span>[^<]*)(</span>)',lambda m:m.group(1)+' · '+A+m.group(2) if EM not in m.group(0) else m.group(0),s,count=1)
      # Organization JSON-LD contactPoint
      if ORG in s and '"contactPoint"' not in s:
        s=re.sub(r'('+re.escape(ORG)+r'.*?"logo": \{[^}]*\})',lambda m:m.group(1)+CP,s,count=1,flags=re.S)
      if rel=='contact.html' and 'contact-email' not in s:
        s=s.replace('<h2>Other ways</h2><ul>',f'<h2>Other ways</h2><ul><li class="contact-email">Email: {A}</li>',1)
      if rel=='about.html' and f'Email {A}' not in s:
        s=s.replace('use the <a href="/contact.html">contact page</a>.',f'use the <a href="/contact.html">contact page</a> or email {A}.',1)
        s=s.replace('<p><a class="cta-aff sm" href="/contact.html">Contact</a></p>',f'<p class="owner-p"><a href="mailto:{EM}">{EM}</a></p><p><a class="cta-aff sm" href="/contact.html">Contact</a></p>',1)
      if rel.startswith('product/') and 'p-help' not in s:
        s=s.replace('<p><a href="/products.html">← All products</a></p>',f'<p class="sub p-help">Questions about this product or your order? Email {A} with your order ID.</p><p><a href="/products.html">← All products</a></p>',1)
      if rel=='products.html' and 'p-help' not in s:
        s=re.sub(r'(<script src="/product-engage.js" defer></script>)?</main>',lambda m:f'<p class="sub p-help">Questions about a product or your order? Email {A} with your order ID. See our <a href="/refund">refund &amp; delivery policy</a>.</p>'+(m.group(1) or '')+'</main>',s,count=1)
    if rel=='llms.txt' and EM not in s:
      s=s.rstrip('\n')+f'\n\n## Contact\n- Email: {EM} (questions, listing corrections, advertising, product orders)\n- [Contact page](https://aiuseflow.com/contact.html)\n'
    if s!=o: open(p,'w',encoding='utf-8',errors='surrogateescape').write(s); n+=1
print('contact email:',EM,'files changed',n)
