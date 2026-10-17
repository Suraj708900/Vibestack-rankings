#!/usr/bin/env python3
"""Google Analytics 4 (gtag.js) for aiuseflow.com: inserted right after <head>, once per page.
Same page rules as the AdSense loader: skips admin*.html, the Google verification file, meta-refresh redirect stubs and files without <head>.
Used by scrub_email.py (production build) and for the isolated live patch:  python3 ga_tag.py <web_root> [--list] [--consent]
preview_variant.py strips it again (staging must not report to GA).
Google Consent Mode v2 + EEA cookie banner (consent=True, env GA_CONSENT=1): CONSENT_SNIPPET is inserted right after <head>, BEFORE the
gtag config: default denied for the EEA/UK/CH region list (wait_for_update 500, everyone else keeps granted), early re-apply of a stored
choice, and /consent.js (banner, hostinger/consent/). make_dist.sh turns it on for VARIANT=preview only; production stays byte-identical
until it is built with GA_CONSENT=1 (prepared, not deployed). In preview the GA loader is stripped, so the consent snippet's own
dataLayer/gtag stub still records every consent command for inspection."""
import os,re,sys
GA_ID='G-CBP9BS8996'
SNIPPET=(f'<!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>'
         f"<script>window.dataLayer = window.dataLayer || [];function gtag(){{dataLayer.push(arguments);}}gtag('js', new Date());gtag('config', '{GA_ID}');</script>")
PRIVACY_LINE='<b>Google Analytics:</b> we use Google Analytics 4 (measurement ID G-CBP9BS8996) to understand aggregate traffic, such as which pages are visited and how visitors find the site. Google Analytics sets first-party cookies (<code>_ga</code> and <code>_ga_CBP9BS8996</code>) that store a random identifier to distinguish visitors; they expire after up to 2 years. Google processes this data under its own privacy policy (<a href="https://policies.google.com/privacy" rel="noopener nofollow" target="_blank">policies.google.com/privacy</a>); see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener nofollow" target="_blank">how Google uses information from sites that use its services</a>. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener nofollow" target="_blank">Google Analytics opt-out browser add-on</a> or by blocking cookies in your browser.'  # privacy policy (Cookies and local storage)
HERE=os.path.dirname(os.path.abspath(__file__)); CONSENT_DIR=os.path.join(HERE,'consent')
# EU-27 (+ outermost regions with their own ISO codes) + EEA (IS, LI, NO) + UK + Switzerland; must match consent/geo.php GEO_EEA
EEA=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE',
     'GF','GP','MQ','RE','YT','MF','IS','LI','NO','GB','CH']
CONSENT_MARK='<!-- Consent Mode v2 (aiuseflow) -->'
def consent_js_version():
    import hashlib
    try: return hashlib.sha1(open(os.path.join(CONSENT_DIR,'consent.js'),'rb').read()).hexdigest()[:10]
    except OSError: return '1'
def consent_snippet():
    reg=','.join("'%s'"%c for c in EEA); keys="ad_storage:c,ad_user_data:c,ad_personalization:c,analytics_storage:c"
    return (CONSENT_MARK+"<script>window.dataLayer = window.dataLayer || [];function gtag(){dataLayer.push(arguments);}"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',"
            "region:["+reg+"],wait_for_update:500});"
            "(function(){try{var c=null;try{c=localStorage.getItem('aiuf_consent')}catch(e){}"
            "if(c!=='granted'&&c!=='denied'){var m=document.cookie.match(/(?:^|;\\s*)aiuf_consent=(granted|denied)/);c=m?m[1]:null}"
            "if(c)gtag('consent','update',{"+keys+"})}catch(e){}})();</script>"
            '<script defer src="/consent.js?v='+consent_js_version()+'"></script>')
def consent_enabled(): return os.environ.get('GA_CONSENT')=='1'
STRIP=re.compile(r'<!-- Google tag \(gtag\.js\) --><script async src="https://www\.googletagmanager\.com/gtag/js\?id=G-[A-Z0-9]+"></script><script>window\.dataLayer.*?</script>',re.S)
HEAD=re.compile(r'<head(\s[^>]*)?>',re.I)
CHARSET=re.compile(r'(?:<script>[^<]{0,600}</script>)?<meta charset="?[\w-]+"?\s*/?>',re.I)  # optional tiny theme-init script first
def eligible(name,s):
    if not name.endswith('.html') or name.startswith('admin') or re.match(r'google[0-9a-f]+\.html$',name): return False
    return 'http-equiv="refresh"' not in s and HEAD.search(s) is not None
def inject_str(s,consent=False):
    if not consent:  # unchanged production behaviour
        if 'googletagmanager.com/gtag/js?id='+GA_ID in s: return s
        return HEAD.sub(lambda m:m.group(0)+SNIPPET,s,count=1)
    if CONSENT_MARK in s: return s
    # consent default must run before gtag('config'): (re)insert consent + GA together, right after <meta charset> when it is
    # the first thing in <head> (keeps the charset declaration inside the first 1024 bytes), else right after <head>
    s=s.replace(SNIPPET,'',1); block=consent_snippet()+SNIPPET
    m=HEAD.search(s)
    if not m: return s
    cm=CHARSET.match(s,m.end())
    at=cm.end() if cm else m.end()
    return s[:at]+block+s[at:]
def inject(root,skip_dirs=('_data','api','img','assets','fonts','storage','products'),consent=None):
    if consent is None: consent=consent_enabled()
    changed=[]
    for dp,ds,fs in os.walk(root):
        ds[:]=[d for d in ds if d not in skip_dirs and not d.startswith('.')]
        for f in fs:
            p=os.path.join(dp,f)
            if not f.endswith('.html'): continue
            s=open(p,encoding='utf-8',errors='surrogateescape').read()
            if not eligible(f,s): continue
            n=inject_str(s,consent)
            if n!=s: open(p,'w',encoding='utf-8',errors='surrogateescape').write(n); changed.append(os.path.relpath(p,root))
    return sorted(changed)
if __name__=='__main__':
    ch=inject(sys.argv[1],consent=('--consent' in sys.argv) or None); print('ga4 tag'+(' + consent mode v2' if ('--consent' in sys.argv or consent_enabled()) else '')+': files changed',len(ch))
    if '--list' in sys.argv: print('\n'.join(ch))
