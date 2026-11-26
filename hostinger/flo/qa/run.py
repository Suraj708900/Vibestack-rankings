import json,sys,requests,time
URL=sys.argv[1]; prox={"https":"socks5h://127.0.0.1:1080"} if 'preview' in URL else None
Q=json.load(open('/workspace/flo/qa/questions.json')); ok=0; fails=[]
UA="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36"
for q,intent,must in Q:
    r=requests.post(URL,json={'q':q},headers={'User-Agent':UA},proxies=prox,timeout=20)
    j=r.json() if r.headers.get('content-type','').startswith('application/json') else {}
    a=j.get('answer','') or j.get('error',''); it=j.get('intent')
    good=(it==intent or (intent=='faq' and it in('faq','payment')) or (intent=='page' and it in('page','search'))) and (must.lower() in (a+' '.join(c.get('title','')+' '+c.get('meta','') for c in j.get('cards',[]))).lower())
    if good: ok+=1
    else: fails.append((q,intent,it,a[:90].replace('\n',' / ')))
    if 'preview' in URL: time.sleep(3.2)
print('PASS %d/%d'%(ok,len(Q)))
for f in fails: print('FAIL',f)
