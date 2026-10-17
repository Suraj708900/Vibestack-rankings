import sys,re,os
P=sys.argv[1]; s=open(os.path.join(P,'privacy.html')).read()
head=re.search(r'<head>.*?</head>',s,re.S).group(0)
head=re.sub(r'<title>.*?</title>','<title>Page not found | AIUseFlow</title>',head,flags=re.S)
head=re.sub(r'<link rel="canonical"[^>]*>|<meta (property|name)="(og|twitter):[^>]*>|<meta name="description"[^>]*>','',head)
head=head.replace('</head>','<meta name="robots" content="noindex"></head>')
nav=(re.search(r'<header[^>]*>.*?</header>',s,re.S) or [''])[0]; foot=(re.search(r'<footer[^>]*>.*?</footer>',s,re.S) or [''])[0]
if not isinstance(nav,str): nav=nav[0] if nav else ''
open(os.path.join(P,'404.html'),'w').write(f'<!doctype html><html lang="en">{head}<body>{nav}<main class="wrap" style="padding:4em 1em;text-align:center"><h1>Page not found</h1><p>That page does not exist or has moved.</p><p><a href="/">Back to the rankings →</a></p></main>{foot}</body></html>')
