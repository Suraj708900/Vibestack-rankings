#!/usr/bin/env python3
"""Generate the AIUseFlow product cover images (local tool, not part of build.py; *.py is excluded from dist).
Designed in HTML/CSS (own art: gradient + digital-kit box mockup + stroke icon, no photos, no third-party logos),
rendered with headless Chrome, saved as WebP: img/products/<slug>-1200.webp (1200x900) and -600.webp (600x450).
Alt text: data/product-covers.json. Usage: python3 product_covers.py [catalog.json]"""
import json,os,sys,subprocess,tempfile,html
from PIL import Image
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'img','products'); os.makedirs(OUT,exist_ok=True)
CAT=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/workspace/products/catalog.json'))
E=lambda s:html.escape(str(s))
# stroke icons (24x24 viewBox, drawn for this project)
I={
 'cap':'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/><path d="M22 9v6"/>',
 'lib':'<rect x="3" y="4" width="4" height="16" rx="1"/><rect x="9" y="4" width="4" height="16" rx="1"/><path d="M15.5 5.2l3.8-1 3.2 15.6-3.8 1z"/><path d="M4 8h2M10 8h2"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/><path d="M7 16h4"/>',
 'board':'<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M12 16v4M8 20h8"/><path d="M7 12l3-3 2 2 4-4"/>',
 'cv':'<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="9" r="2.5"/><path d="M8.5 15c1-2 6-2 7 0M8 18h8"/>',
 'cam':'<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/><circle cx="9" cy="12" r="2.5"/>',
 'shop':'<path d="M3 9l1.5-5h15L21 9"/><path d="M3 9c0 2 3 2 3 0 0 2 3 2 3 0 0 2 3 2 3 0 0 2 3 2 3 0 0 2 3 2 3 0"/><path d="M5 11v9h14v-9"/><path d="M10 20v-5h4v5"/>',
 'pen':'<path d="M4 20l1-5L16 4l4 4L9 19z"/><path d="M14 6l4 4"/><path d="M4 20h7"/>',
 'code':'<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
 'bldg':'<rect x="4" y="3" width="10" height="18" rx="1"/><path d="M14 9h6v12h-6"/><path d="M7 7h1M10 7h1M7 11h1M10 11h1M7 15h1M10 15h1M17 13h1M17 17h1"/>',
 'head':'<path d="M4 14v-2a8 8 0 0116 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/>',
}
# slug: (icon, accent A, accent B, kit label, 3 feature chips, file-type tabs)
D={
 'ai-learning-kit':('cap','#8b5cf6','#22d3ee','Beginner course',['7-part course','50 exercises','3 tracks'],['PDF','CSV','XLSX']),
 'ai-prompt-library':('lib','#a855f7','#f472b6','Prompt library',['500 prompts','5 categories','Searchable CSV'],['PDF','CSV']),
 'ai-knowledge-membership':('mail','#7c3aed','#facc15','Weekly digest',['New AI tools','1 tutorial','1 template'],['PDF','TXT','XLSX']),
 'live-ai-training':('board','#6d28d9','#fb923c','Live workshop',['2-hour session','Workbook','Hands-on'],['PDF','PPT']),
 'resume-job-hunt-ai-pack':('cv','#7c5cff','#34d399','Career pack',['ATS templates','60 prompts','Interview bank'],['DOCX','PDF','XLSX']),
 'content-creator-ai-pack':('cam','#9333ea','#fb7185','Creator pack',['100 hooks','40 prompts','Content planner'],['PDF','XLSX']),
 'ai-business-toolkit':('shop','#7c3aed','#2dd4bf','Small business',['WhatsApp replies','Quotations','Follow-ups'],['PDF','DOCX','XLSX']),
 'freelancer-ai-proposal-kit':('pen','#8b5cf6','#60a5fa','Freelancer kit',['Proposals','Pricing','Outreach'],['DOCX','PDF']),
 'vibe-coding-starter-kit':('code','#6d5dfc','#4ade80','Starter kit',['First web apps','No coding needed','Launch guide'],['PDF','MD','ZIP']),
 'industry-ai-kits':('bldg','#7e22ce','#38bdf8','5 mini kits',['Doctors · Agents','Teachers · Shops','Agencies'],['PDF','CSV']),
 'ai-receptionist-setup':('head','#5b21b6','#f59e0b','DIY blueprint',['24/7 replies','WhatsApp','Website chat'],['PDF','JSON','XLSX']),
}
def svg(k,c,w=2): return f'<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg>'
def page(p):
    ic,a,b,lab,chips,tabs=D[p['slug']]; name=p['name']; tag=p['tagline']
    title_sz=88 if len(name)<=16 else (74 if len(name)<=22 else 66)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}html,body{{width:1200px;height:900px;overflow:hidden}}
body{{font-family:'Inter',sans-serif;color:#eef0ff;background:#0b0916;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(900px 700px at 100% 0%,{a}77,transparent 60%),radial-gradient(520px 420px at 82% 70%,{b}38,transparent 70%),radial-gradient(700px 600px at 0% 100%,{b}33,transparent 60%),linear-gradient(160deg,#120d26 0%,#0b0916 55%,#07060f 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:48px 48px;mask-image:radial-gradient(700px 600px at 70% 60%,#000,transparent)}}
.brand{{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:14px;font:700 26px 'Poppins';letter-spacing:.2px}}
.mark{{width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#7c5cff,{b});display:grid;place-items:center;box-shadow:0 8px 24px {a}66}}
.mark svg{{width:26px;height:26px}}
.txt{{position:absolute;left:72px;top:170px;width:590px;display:flex;flex-direction:column;align-items:flex-start;gap:26px}}
.chip{{padding:8px 18px;border-radius:999px;border:1.5px solid {b}88;color:{b};font:600 20px 'Inter';letter-spacing:2px;text-transform:uppercase;background:#ffffff08}}
h1{{font:800 {title_sz}px/1.02 'Poppins';letter-spacing:-2px}}
h1 span{{background:linear-gradient(90deg,#fff,{b});-webkit-background-clip:text;color:transparent}}
.tag{{width:560px;font:400 27px/1.4 'Inter';color:#c9c6e6}}
.feats{{position:absolute;left:72px;bottom:72px;display:flex;flex-direction:column;gap:14px}}
.feat{{display:flex;align-items:center;gap:14px;font:600 25px 'Inter';color:#e9e7ff}}
.dot{{width:30px;height:30px;border-radius:9px;background:{a}44;border:1.5px solid {a};display:grid;place-items:center}}
.dot svg{{width:18px;height:18px}}
.scene{{position:absolute;right:76px;bottom:70px;width:390px;height:470px;perspective:1400px}}
.box{{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateY(-24deg) rotateX(6deg)}}
.front{{position:absolute;inset:0;border-radius:22px;background:linear-gradient(155deg,{b} 0%,{a} 38%,#24154f 72%,#120c2a 100%);border:1.5px solid #ffffff2a;box-shadow:0 40px 90px #000a,inset 0 1px 0 #ffffff40;overflow:hidden;transform:translateZ(45px)}}
.front:before{{content:"";position:absolute;inset:0;background:linear-gradient(115deg,#ffffff26 0%,transparent 35%)}}
.side{{position:absolute;top:0;right:0;width:90px;height:100%;background:linear-gradient(90deg,#1c1240,#0e0a22);transform-origin:right;transform:rotateY(90deg) translateX(45px);border-radius:0 18px 18px 0}}
.fi{{position:absolute;left:36px;top:40px;width:120px;height:120px;border-radius:30px;background:#0b0916cc;border:1.5px solid {b}aa;display:grid;place-items:center;box-shadow:0 0 50px {b}55}}
.fi svg{{width:70px;height:70px}}
.fl{{position:absolute;left:36px;top:192px;font:600 17px 'Inter';letter-spacing:3px;color:{b};text-transform:uppercase}}
.fn{{position:absolute;left:36px;right:30px;top:222px;font:800 38px/1.08 'Poppins';color:#fff}}
.fb{{position:absolute;left:36px;bottom:34px;font:700 18px 'Poppins';color:#ffffffcc;display:flex;gap:8px;align-items:center}}
.bar{{position:absolute;left:36px;right:36px;bottom:80px;height:6px;border-radius:3px;background:linear-gradient(90deg,{b},{a});opacity:.9}}
.tabs{{position:absolute;right:30px;top:88px;display:flex;flex-direction:column;gap:12px;transform:translateZ(46px)}}
.tab{{position:absolute}}
.doc{{position:absolute;width:150px;height:190px;border-radius:14px;background:#f4f2ff;box-shadow:0 20px 50px #0009;padding:18px 16px}}
.doc i{{display:block;height:9px;border-radius:5px;background:#d6d1f2;margin:10px 0}}
.doc b{{display:inline-block;padding:4px 10px;border-radius:7px;background:{a};color:#fff;font:700 15px 'Inter'}}
</style></head><body><div class="bg"></div><div class="grid"></div>
<div class="brand"><div class="mark">{svg('code' if False else ic,'#fff',2.4)}</div>AIUseFlow</div>
<div class="txt"><div class="chip">{E(lab)}</div>
<h1><span>{E(name)}</span></h1>
<div class="tag">{E(tag)}</div></div>
<div class="feats">{''.join(f'<div class="feat"><div class="dot"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></div>{E(c)}</div>' for c in chips)}</div>
<div class="scene">
 {''.join(f'<div class="doc" style="left:{-10+i*85}px;top:{-120+i*-8}px;transform:rotate({-14+i*12}deg)"><b>{t}</b><i style="width:90%"></i><i style="width:70%"></i><i style="width:82%"></i><i style="width:55%"></i></div>' for i,t in enumerate(tabs[:3]))}
 <div class="box"><div class="side"></div><div class="front"><div class="fi">{svg(ic,b,1.7)}</div><div class="fl">{E(lab)}</div><div class="fn">{E(name)}</div><div class="bar"></div><div class="fb">AIUseFlow · Digital kit</div></div></div>
</div></body></html>'''
ALT={}
chrome=os.environ.get('CHROME','google-chrome')
for p in CAT:
    s=p['slug']; ic,a,b,lab,chips,tabs=D[s]
    with tempfile.TemporaryDirectory() as td:
        h=os.path.join(td,'c.html'); open(h,'w').write(page(p)); png=os.path.join(td,'c.png')
        subprocess.run([chrome,'--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1200,900',f'--screenshot={png}','file://'+h],check=True,capture_output=True,timeout=60)
        im=Image.open(png).convert('RGB'); assert im.size==(1200,900),im.size
        im.save(os.path.join(OUT,f'{s}-1200.webp'),'WEBP',quality=84,method=6)
        im.resize((600,450),Image.LANCZOS).save(os.path.join(OUT,f'{s}-600.webp'),'WEBP',quality=82,method=6)
    ALT[s]=f'{p["name"]} cover: AIUseFlow {lab.lower()} digital-kit box mockup with {", ".join(c.lower() for c in chips)}'
    print(s,os.path.getsize(os.path.join(OUT,f'{s}-1200.webp'))//1024,'KB')
json.dump(ALT,open(os.path.join(ROOT,'data','product-covers.json'),'w'),indent=1,ensure_ascii=False)
