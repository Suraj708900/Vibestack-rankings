#!/usr/bin/env python3
"""Google Analytics 4 (gtag.js) for aiuseflow.com: inserted right after <head>, once per page.
Same page rules as the AdSense loader: skips admin*.html, the Google verification file, meta-refresh redirect stubs and files without <head>.
Used by scrub_email.py (production build) and for the isolated live patch:  python3 ga_tag.py <web_root> [--list]
preview_variant.py strips it again (staging must not report to GA)."""
import os,re,sys
GA_ID='G-CBP9BS8996'
SNIPPET=(f'<!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>'
         f"<script>window.dataLayer = window.dataLayer || [];function gtag(){{dataLayer.push(arguments);}}gtag('js', new Date());gtag('config', '{GA_ID}');</script>")
PRIVACY_LINE='<b>Google Analytics:</b> we use Google Analytics 4 (measurement ID G-CBP9BS8996) to understand aggregate traffic, such as which pages are visited and how visitors find the site. Google Analytics sets first-party cookies (<code>_ga</code> and <code>_ga_CBP9BS8996</code>) that store a random identifier to distinguish visitors; they expire after up to 2 years. Google processes this data under its own privacy policy (<a href="https://policies.google.com/privacy" rel="noopener nofollow" target="_blank">policies.google.com/privacy</a>); see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener nofollow" target="_blank">how Google uses information from sites that use its services</a>. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener nofollow" target="_blank">Google Analytics opt-out browser add-on</a> or by blocking cookies in your browser.'  # privacy policy (Cookies and local storage)
STRIP=re.compile(r'<!-- Google tag \(gtag\.js\) --><script async src="https://www\.googletagmanager\.com/gtag/js\?id=G-[A-Z0-9]+"></script><script>window\.dataLayer.*?</script>',re.S)
HEAD=re.compile(r'<head(\s[^>]*)?>',re.I)
def eligible(name,s):
    if not name.endswith('.html') or name.startswith('admin') or re.match(r'google[0-9a-f]+\.html$',name): return False
    return 'http-equiv="refresh"' not in s and HEAD.search(s) is not None
def inject_str(s):
    if 'googletagmanager.com/gtag/js?id='+GA_ID in s: return s
    return HEAD.sub(lambda m:m.group(0)+SNIPPET,s,count=1)
def inject(root,skip_dirs=('_data','api','img','assets','fonts','storage','products')):
    changed=[]
    for dp,ds,fs in os.walk(root):
        ds[:]=[d for d in ds if d not in skip_dirs and not d.startswith('.')]
        for f in fs:
            p=os.path.join(dp,f)
            if not f.endswith('.html'): continue
            s=open(p,encoding='utf-8',errors='surrogateescape').read()
            if not eligible(f,s): continue
            n=inject_str(s)
            if n!=s: open(p,'w',encoding='utf-8',errors='surrogateescape').write(n); changed.append(os.path.relpath(p,root))
    return sorted(changed)
if __name__=='__main__':
    ch=inject(sys.argv[1]); print('ga4 tag: files changed',len(ch))
    if '--list' in sys.argv: print('\n'.join(ch))
