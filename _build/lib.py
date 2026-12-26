"""Shared layout for the article pages of datawithowais.github.io."""
import re,html,json,csv,os,datetime
S='https://datawithowais.github.io/'; R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),''); e=html.escape; TODAY=datetime.date.today().isoformat()
P={"@type":"Person","@id":S+"#muhammad-owais","name":"Muhammad Owais","alternateName":["datawithowais","Awais A. Khan"],"url":S+"about/","image":S+"muhammad-owais.jpg","jobTitle":"Public transport data scientist","description":"Data scientist who studies public transport: bus route performance, bus rapid transit, metro service, electric buses and open transit data.","alumniOf":{"@type":"CollegeOrUniversity","name":"Riphah International University"},"sameAs":["https://www.linkedin.com/in/muhammad-owais-962071292/","https://github.com/datawithowais","https://www.kaggle.com/awaisakhan"],"knowsAbout":["Public transport","Bus rapid transit","Bus route performance","Transit ridership data","GTFS","Metro systems","Electric buses","Ridership forecasting"]}
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
CSS=''':root{--ink:#13232f;--sl:#52616b;--rule:#dce2e6;--tint:#f3f6f7;--link:#1f4e79}*{box-sizing:border-box;margin:0}body{font:18px/1.65 "Source Serif 4",Georgia,serif;color:var(--ink);background:#fff}.wrap{max-width:1040px;margin:0 auto;padding:0 28px}a{color:var(--link)}a:focus-visible{outline:3px solid var(--link);outline-offset:2px}header{border-bottom:1px solid var(--rule)}header .wrap{display:flex;justify-content:space-between;align-items:center;height:64px;font-family:Overpass,sans-serif}.me{font-weight:800;color:var(--ink);text-decoration:none}nav a{margin-left:22px;font-size:15px;font-weight:600}h1,h2,h3,table,.who{font-family:Overpass,system-ui,sans-serif}h1{font-size:clamp(32px,5vw,48px);line-height:1.08;letter-spacing:-.025em;margin:44px 0 16px;max-width:18em}h2{font-size:25px;letter-spacing:-.01em;margin:44px 0 10px;line-height:1.25}h3{font-size:18px;margin:24px 0 4px}p,ul{max-width:42em;margin:10px 0}.lead{font-size:20px}ul{padding-left:22px}li{margin:5px 0}.scroll{overflow-x:auto;margin:18px 0}@media(max-width:760px){.scroll table{min-width:740px}}table{border-collapse:collapse;width:100%;font-size:15.5px;line-height:1.45}th,td{text-align:left;padding:11px 14px 10px 0;border-bottom:1px solid var(--rule);vertical-align:top}thead th{font-size:14px;color:var(--sl);white-space:nowrap}tbody th{font-weight:700}.who{display:flex;gap:24px;align-items:center;margin-top:44px}.who img{width:148px;height:148px;border-radius:50%}.who h1{margin:0 0 6px}.who p{margin:0;font-size:18px;color:var(--sl)}footer{background:var(--tint);margin-top:64px;padding:26px 0;font:15px Overpass,sans-serif}@media(max-width:640px){body{font-size:17px}.wrap{padding:0 20px}.who{align-items:flex-start;flex-direction:column}nav a{margin-left:14px}}'''
def page(path,title,desc,body,graph,crumb):
    u=S+path; g=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Muhammad Owais","item":S},{"@type":"ListItem","position":2,"name":crumb,"item":u}]}]+graph
    h=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{u}"><meta name="author" content="Muhammad Owais"><meta name="robots" content="max-image-preview:large"><link rel="alternate" type="application/rss+xml" title="Muhammad Owais: public transport data" href="{S}feed.xml"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{u}"><meta property="og:image" content="{S}muhammad-owais.jpg">
{ld({"@context":"https://schema.org","@graph":g})}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600;700;800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet"><style>{CSS}</style></head>
<body><header><div class="wrap"><a class="me" href="{S}">Muhammad Owais</a><nav><a href="{S}#studies">Studies</a><a href="{S}#datasets">Datasets</a><a href="{S}articles/">Articles</a><a href="{S}tools/">Tools</a><a href="{S}about/">About</a></nav></div></header><main class="wrap">
{body}
</main><footer><div class="wrap">Muhammad Owais, public transport data scientist. <a href="{S}">All studies and datasets</a></div></footer></body></html>'''
    os.makedirs(R+path,exist_ok=True); open(R+path+'index.html','w',encoding='utf-8').write(h)

HERE=os.path.dirname(os.path.abspath(__file__)); OUT=R
CSS+='''.art{max-width:44em}.art p,.art ul{max-width:none}.by{font:15px Overpass,sans-serif;color:var(--sl);margin:0 0 26px}.key{border-top:4px solid var(--ink);border-bottom:1px solid var(--rule);padding:16px 0 14px;margin:26px 0;display:grid;grid-template-columns:auto 1fr;gap:22px;align-items:center}.key b{font:800 46px/1 Overpass,sans-serif;letter-spacing:-.03em;white-space:nowrap}.key span{font:17px/1.4 Overpass,sans-serif}figure{margin:26px 0}figure svg{width:100%;height:auto}.bars{list-style:none;margin:0;padding:0}.bars li{display:grid;grid-template-columns:230px 1fr;gap:12px;align-items:center;margin:0 0 9px;font:16px/1.3 Overpass,sans-serif}.bars .n{text-align:right}.bars .t{display:flex;align-items:center;gap:8px}.bars i{height:21px;background:#1f6fb5;border-radius:0 3px 3px 0;flex:none}.bars i.h{background:#c8571b}.bars b{white-space:nowrap}figcaption{font:14.5px/1.45 Overpass,sans-serif;color:var(--sl);margin-top:6px}svg text{font-family:Overpass,sans-serif}.list{list-style:none;padding:0;max-width:44em}.list li{border-top:1px solid var(--rule);padding:18px 0;margin:0}.list h2{margin:0 0 4px;font-size:22px}.list h2 a{text-decoration:none}.list h2 a:hover{text-decoration:underline}.list p{margin:0}.about{border-top:1px solid var(--rule);margin-top:44px;padding-top:16px;font:16px/1.5 Overpass,sans-serif}@media(max-width:600px){header .wrap{flex-wrap:wrap;row-gap:4px}nav{flex-wrap:wrap}.bars li{grid-template-columns:1fr;gap:3px;margin-bottom:12px}.bars .n{text-align:left}.key{grid-template-columns:1fr;gap:8px}.key b{white-space:normal}}'''
def bars(rows,unit,title,mx=None,note='',hl=()):
    mx=mx or max(v for _,v,*_ in rows)
    g=''.join(f'<li><span class="n">{e(n)}</span><span class="t"><i style="width:{78*v/mx:.1f}%"{" class=h" if n in hl else ""}></i><b>{e(t[0] if t else f"{v:g}{unit}")}</b></span></li>' for n,v,*t in rows)
    return f'<figure><ul class="bars">{g}</ul><figcaption><b>{e(title)}.</b> {note}</figcaption></figure>'
def tab(h,rows): return '<div class="scroll"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join((f'<th scope="row">{c}</th>' if i==0 else f'<td>{c}</td>') for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'

from PIL import Image,ImageDraw,ImageFont
import textwrap
NY=f'<a href="{S}new-york-bus-performance/">New York study</a>'; CH=f'<a href="{S}chicago-bus-performance/">Chicago study</a>'; LN=f'<a href="{S}london-bus-performance/">London study</a>'; AT=S+'world-metro-atlas/'
def ft(z,b=1):
    f=ImageFont.truetype(os.path.join(HERE,'fonts','Overpass.ttf'),z); f.set_variation_by_axes([800 if b else 400]); return f
def pic(a):
    im=Image.new('RGB',(1600,900),'#ffffff');d=ImageDraw.Draw(im);z=74 if len(a['title'])<62 else 64;L=textwrap.wrap(a['title'],int(1480/(z*.53)));y=62
    for l in L: d.text((80,y),l,font=ft(z),fill='#13232f');y+=int(z*1.18)
    y+=34;rows=a.get('img')
    if rows:
        h=min(100,(820-y)//len(rows));mx=max(abs(v) for _,v,_ in rows);neg=any(v<0 for _,v,_ in rows);lab=max(d.textlength(n,font=ft(40,0)) for n,_,_ in rows);x0=80+lab+34+(150 if neg else 0);wid=1520-x0-230
        for n,v,t in rows:
            d.text((80,y+4),n,font=ft(40,0),fill='#13232f');w=abs(v)/mx*wid
            if v<0: w=min(w,150);d.rectangle([x0-w,y+4,x0,y+h-26],fill='#c8571b');d.text((x0+16,y+4),t,font=ft(42),fill='#13232f')
            else: d.rectangle([x0,y+4,x0+w,y+h-26],fill='#1f6fb5');d.text((x0+w+18,y+4),t,font=ft(42),fill='#13232f')
            y+=h
    else:
        d.text((80,y+30),a['num'],font=ft(190),fill='#1f6fb5')
        for i,l in enumerate(textwrap.wrap(a['numt'],62)): d.text((84,y+290+i*56),l,font=ft(42,0),fill='#52616b')
    d.text((80,838),'datawithowais.github.io',font=ft(28,0),fill='#52616b');q=OUT+'articles/'+a['slug']+'/cover.png';im.save(q,optimize=True)
