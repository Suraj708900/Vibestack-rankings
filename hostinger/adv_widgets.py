"""Builds the 'Our inventory at a glance' widgets for the Advertise page from REAL site data.
Usage: python3 adv_widgets.py <datadir>  -> writes adv_widgets_data.json (snapshot used by gen.py).
<datadir> holds copies of the live public files: data/directory-index.json, sitemap.xml, sitemap-tools.xml,
blogdates.txt (blog/<file> "datePublished": "YYYY-MM-DD" per post), counts.json ({"compare":n,"alternatives":n,"newsletter":n})."""
import json,collections,datetime as D,sys,html,os
H=html.escape
NAMES={'automation-agents':'Automation & agents','coding-agents':'Coding agents','productivity':'Productivity','developer-tools':'Developer tools','audio-voice':'Voice & audio','ai-apis-models':'AI APIs & models','image':'Image','video':'Video','databases-backend':'Databases & backend','marketing-seo':'Marketing & SEO','app-builders':'App builders','research':'Research','chatbots':'Chatbots','data-analytics':'Data & analytics','design':'Design','writing':'Writing','hosting':'Hosting','education':'Education','ides':'IDEs'}
LAUNCH='2026-10-16'
def compute(dd):
    d=json.load(open(os.path.join(dd,'directory-index.json')))
    cats=collections.Counter(r[2] for r in d).most_common()
    added=collections.Counter(r[11] for r in d if r[11]>LAUNCH)
    days=[(D.date(2026,10,17)+D.timedelta(i)).isoformat() for i in range(15)]
    b=[l.split('"datePublished": "')[1].strip()[:10] for l in open(os.path.join(dd,'blogdates.txt')) if 'datePublished' in l]
    wk=collections.Counter((D.date.fromisoformat(x)-D.timedelta(days=D.date.fromisoformat(x).weekday())).isoformat() for x in b)
    c=json.load(open(os.path.join(dd,'counts.json')))
    return {'asof':'31 Oct 2026','tools':len(d),'cats':cats,'posts':len(b),'weeks':sorted(wk.items()),
            'added_days':[(x,added.get(x,0)) for x in days],'added_total':sum(added.values()),'launch_count':sum(1 for r in d if r[11]<=LAUNCH),
            'sitemap_urls':open(os.path.join(dd,'sitemap.xml')).read().count('<loc>')+open(os.path.join(dd,'sitemap-tools.xml')).read().count('<loc>'),**c}
IC={'tools':'<path d="M4 6h16M4 12h16M4 18h10"/>','cats':'<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    'posts':'<path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h7M9 8h4"/>','cmp':'<path d="M7 4v16M17 4v16M3 8h8M13 16h8"/>','nl':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>','new':'<path d="M12 5v14M5 12h14"/>','map':'<path d="M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2z"/><path d="M9 4v14M15 6v14"/>'}
def ic(k): return f'<svg class="wi" viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'
def table(cap,h1,h2,rows): return f'<table class="vh"><caption>{H(cap)}</caption><thead><tr><th scope="col">{h1}</th><th scope="col">{h2}</th></tr></thead><tbody>'+''.join(f'<tr><td>{H(a)}</td><td>{b}</td></tr>' for a,b in rows)+'</tbody></table>'
def fmtd(x): t=D.date.fromisoformat(x); return f'{t.day} {t.strftime("%b")}'
def render(w):
    A=w['asof']
    cards=[('tools',f"{w['tools']:,}",'AI tools listed','Directory data'),('cats',str(len(w['cats'])),'directory categories','Directory data'),
           ('posts',str(w['posts']),'blog guides and news posts','Dates on /blog/ posts'),('cmp',str(w['compare']+w['alternatives']),f"comparison pages ({w['compare']} head-to-head, {w['alternatives']} alternatives)",'/compare/ and /alternatives/'),
           ('nl',str(w['newsletter']),'newsletter issues sent','/newsletter/ archive'),('new',str(w['added_total']),f"tools added since the {w['launch_count']}-tool launch catalogue (16 Oct)",'Directory “added” dates')]
    st=''.join(f'<div class="box wcard">{ic(k)}<b>{v}</b><span>{H(l)}</span><small>Source: {H(s)} · as of {A}</small></div>' for k,v,l,s in cards)
    st+=f'<div class="box wcard wnote">{ic("map")}<b>On request</b><span>traffic, visitors and clicks for the pages you care about</span><small>We share real figures privately. {w["sitemap_urls"]:,} URLs in our sitemaps as of {A}.</small></div>'
    mx=w['cats'][0][1]
    cat=''.join(f'<li><span class="bl">{H(NAMES.get(k,k))}</span><span class="bt"><span class="bf" style="width:{v/mx*100:.1f}%"></span></span><span class="bv">{v}</span></li>' for k,v in w['cats'])
    def cols(rows,lab):
        m=max(v for _,v in rows) or 1
        return '<div class="cols" aria-hidden="true">'+''.join(f'<div class="col"><span class="cv">{v}</span><span class="cb" style="height:{max(v/m*100,1.5 if v else 0):.1f}%"></span><span class="cl">{H(lab(x))}</span></div>' for x,v in rows)+'</div>'
    wk=[('Week of '+fmtd(a)+(' (to 31 Oct)' if a=='2026-10-26' else ''),v) for a,v in w['weeks']]
    posts=cols(w['weeks'],lambda a:fmtd(a))
    add=cols(w['added_days'],lambda a:str(D.date.fromisoformat(a).day))
    cat_label='Bar chart of AI tools per directory category: '+', '.join(f"{NAMES.get(k,k)} {v}" for k,v in w['cats'])
    return f'''<section id="facts" aria-labelledby="facts-h"><h2 id="facts-h">Our inventory at a glance</h2>
<p class="lead">Counted from this site’s own pages and data files on {A}. Nothing estimated. Traffic and audience figures are shared on request.</p>
<div class="wgrid">{st}</div>
<div class="charts">
<figure class="box chart wide"><figcaption><b>AI tools per category</b><small>Source: directory data · as of {A}</small></figcaption><ol class="bars" role="img" aria-label="{H(cat_label)}">{cat}</ol>{table('AI tools per category','Category','Tools',[(NAMES.get(k,k),v) for k,v in w['cats']])}</figure>
<figure class="box chart"><figcaption><b>Posts published per week</b><small>Source: publish dates on {w['posts']} blog posts · weeks start Monday · as of {A}</small></figcaption><div role="img" aria-label="{H('Column chart of blog posts per week: '+', '.join(f'{a} {v}' for a,v in wk))}">{posts}</div>{table('Blog posts per week','Week','Posts',wk)}</figure>
<figure class="box chart"><figcaption><b>Tools added per day since launch</b><small>Source: directory “added” dates, 17–31 Oct (the {w['launch_count']} launch-day tools of 16 Oct are not shown) · as of {A}</small></figcaption><div role="img" aria-label="{H('Column chart of tools added per day, 17 to 31 October: '+', '.join(f'{fmtd(a)} {v}' for a,v in w['added_days']))}">{add}</div>{table('Tools added per day','Date','Tools added',[(fmtd(a),v) for a,v in w['added_days']])}</figure>
</div>
<p class="hint">We share traffic figures privately on request and will not quote numbers we cannot show you.</p></section>'''
CSS='''.adv .wgrid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr))}
.adv .wcard{display:flex;flex-direction:column;gap:4px;min-width:0}.adv .wcard b{font-size:1.8rem;line-height:1.1;color:var(--tx)}.adv .wcard span{color:var(--tx2);font-size:.92rem}.adv .wcard small,.adv .chart figcaption small{color:var(--tx3);font-size:.75rem}
.adv .wi{width:26px;height:26px;fill:none;stroke:var(--ac);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.adv .wnote{border-style:dashed;grid-column:1/-1}.adv .wnote b{font-size:1.4rem}
.adv .charts{display:grid;gap:12px;margin-top:12px;grid-template-columns:1fr}@media (min-width:900px){.adv .charts{grid-template-columns:1fr 1fr}.adv .chart.wide{grid-column:1/-1}}
.adv .chart{margin:0;min-width:0;position:relative;overflow:hidden}.adv .chart figcaption{display:flex;flex-direction:column;gap:2px;margin-bottom:12px}
.adv .bars{list-style:none;margin:0;padding:0;display:grid;gap:6px}@media (min-width:900px){.adv .bars{grid-template-columns:1fr 1fr;column-gap:28px}}
.adv .bars li{display:grid;grid-template-columns:minmax(0,11.5em) 1fr 2.4em;align-items:center;gap:8px;font-size:.85rem}.adv .bl{color:var(--tx2);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.adv .bt{height:12px;border-radius:6px;background:var(--card2);overflow:hidden}.adv .bf{display:block;height:100%;border-radius:6px;background:var(--ac);transform-origin:left;animation:advgrow .7s ease-out}.adv .bv{text-align:right;font-variant-numeric:tabular-nums;color:var(--tx)}
.adv .cols{display:flex;align-items:stretch;gap:4px;height:170px}.adv .col{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:3px}
.adv .cb{display:block;width:100%;max-width:46px;border-radius:5px 5px 0 0;background:var(--ac);transform-origin:bottom;animation:advup .7s ease-out}.adv .cv{font-size:.75rem;color:var(--tx);font-variant-numeric:tabular-nums}.adv .cl{font-size:.7rem;color:var(--tx3);white-space:nowrap}
.adv table.vh,.adv table.vh *{position:absolute!important;width:1px!important;height:1px!important;max-width:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;clip-path:inset(50%)!important;white-space:nowrap!important;border:0!important}
@keyframes advgrow{from{transform:scaleX(0)}}@keyframes advup{from{transform:scaleY(0)}}@media (prefers-reduced-motion:reduce){.adv .bf,.adv .cb{animation:none}}'''
if __name__=='__main__':
    w=compute(sys.argv[1]); json.dump(w,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'adv_widgets_data.json'),'w'),indent=1); print(json.dumps({k:v for k,v in w.items() if k!='cats'}),'cats',len(w['cats']))
