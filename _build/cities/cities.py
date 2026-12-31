import pickle,json,math,re,html,os,sys,csv,collections,datetime,unicodedata
RP=os.environ.get('SITE','D:/portfolio/datawithowais.github.io/'); ATLAS=os.environ.get('ATLAS','D:/portfolio/world-metro-atlas/output/all_cities_metrics.csv'); sys.path.insert(0,RP+'_build')
import lib; from lib import S,e,P,tab
OUT,CO=pickle.load(open('cities.pkl','rb')); TODAY=datetime.date.today().isoformat(); KM=lambda a,b:math.hypot((a[0]-b[0])*110.57,(a[1]-b[1])*111.32*math.cos(math.radians((a[0]+b[0])/2)))
NMC={'KR':'South Korea','KP':'North Korea','TW':'Taiwan','HK':'Hong Kong','US':'United States','GB':'United Kingdom','AE':'United Arab Emirates','NL':'Netherlands','PH':'Philippines','DO':'Dominican Republic','CZ':'Czechia'}
cname=lambda c:NMC.get(c,CO.get(c,c))
FIX={'New York City':'New York','San Miguelito':'Panama City','Saint Paul':'Minneapolis–Saint Paul'}
slugify=lambda s:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',s.replace('’','').replace("'",'')).encode('ascii','ignore').decode().lower()).strip('-')
A={r['slug']:r for r in csv.DictReader(open(ATLAS,encoding='utf-8-sig'))}
ALIAS={'san-francisco':'san-francisco-bay-area','washington':'washington-dc','tokyo':'tokyo-toei','jakarta':'jakarta-mrt','new-york':'new-york','brussels':'brussels','guadalajara':'guadalajara','valencia-es':'valencia','rome':'rome','sevilla':'seville','munchen':'munich','torino':'turin'}
FE=[f for f in csv.DictReader(open('feeds.csv',encoding='utf-8')) if f['data_type'] in('gtfs','gtfs_rt') and f['status'] in('active','','future')]
def bb(f):
    try: return [float(f['location.bounding_box.'+k]) for k in('minimum_latitude','maximum_latitude','minimum_longitude','maximum_longitude')]
    except ValueError: return None
def feeds(c):
    o=[]
    for f in FE:
        b=bb(f); mun=(f['location.municipality'] or '').lower()==c['name'].lower() and f['location.country_code']==c['cc']
        ok=mun or (b and b[0]<=c['lat']<=b[1] and b[2]<=c['lon']<=b[3] and (b[1]-b[0])*(b[3]-b[2])<2.5 and f['location.country_code']==c['cc'])
        if ok: o.append(f)
    return sorted(o,key=lambda f:(f['data_type']!='gtfs',f['provider']))[:14]
STUDY={'london':[('london-bus-map/','London bus map with live buses'),('london-bus-performance/','London bus routes compared')],'new-york':[('new-york-bus-map/','New York bus map, every route and stop'),('new-york-bus-performance/','New York bus routes compared')],'chicago':[('chicago-bus-performance/','Chicago bus routes compared')],'bogota':[('transmilenio-gtfs-analysis/output/ebus/','Electric bus test for TransMilenio')],'dubai':[('dubai-transit-gtfs-analysis/output/report.html','Dubai metro, bus and tram service')],'kuala-lumpur':[('brt-ridership-data/','Sunway BRT riders by station')]}
used=set();CT=[]
for o in OUT:
    c=dict(o['city']); c['name']=FIX.get(c['name'],c['name']); st=[i for i,s in enumerate(o['S']) if s['L']]
    if len(st)<8: continue
    sl=slugify(c['name'])
    if sl in used: sl+='-'+c['cc'].lower()
    used.add(sl); CT.append(dict(c=c,slug=sl,S=o['S'],L=o['L'],st=st))
lib.CSS+='''.art{max-width:none}.art>p,.art>ul,.art>h2{max-width:46em}#map{height:min(66vh,560px);background:#eef2f4;border:1px solid var(--rule);margin:18px 0 8px}.leaflet-container{font:14px Overpass,sans-serif}.mt{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:end;font:15px Overpass,sans-serif}.mt label{font-weight:700}.mt input{font:16px Overpass,sans-serif;padding:8px 10px;border:1px solid #8a979f;border-radius:4px;width:250px;max-width:100%;display:block;margin-top:4px}.mt input:focus-visible,summary:focus-visible,.lv button:focus-visible{outline:3px solid var(--link);outline-offset:1px}details{border-top:1px solid var(--rule);font:16px/1.5 Overpass,sans-serif;max-width:46em}details:last-of-type{border-bottom:1px solid var(--rule)}summary{cursor:pointer;padding:11px 4px;font-weight:700;display:flex;gap:10px;align-items:baseline}summary i{flex:none;width:22px;height:10px;border-radius:2px;align-self:center;background:#52616b}summary span{font-weight:400;color:var(--sl)}details ol{columns:2;column-gap:40px;padding:0 0 14px 30px;margin:0}details li{margin:2px 0;break-inside:avoid}details small{color:var(--sl);font-size:14px}.xs{columns:3;column-gap:32px;list-style:none;padding:0;font:16px/1.5 Overpass,sans-serif;max-width:none!important}.xs li{margin:3px 0;break-inside:avoid}.lv{border-top:4px solid var(--ink);border-bottom:1px solid var(--rule);padding:14px 0;margin:22px 0;font:16px/1.5 Overpass,sans-serif;max-width:46em}.lv h2{margin:0 0 6px!important}.lv ul{margin:6px 0;padding:0;list-style:none}@media(max-width:640px){details ol{columns:1}.xs{columns:2}}'''
JS=open('map.js',encoding='utf-8').read(); open(RP+'assets/metro-map.js','w',encoding='utf-8').write(JS)
def disp(s): return e(s['n'])+(f' <small lang="und">{e(s["o"])}</small>' if s['o'] and s['o']!=s['n'] else '')
def aslug(x):
    k=ALIAS.get(x['slug'],x['slug']); return k if k in A else None
nets=lambda x:[n for n,_ in collections.Counter(re.split(r'\s*;\s*',l['ne'])[0] for l in x['L'] if l['ne'] and len(l['ne'])<48 and not re.search(r'airport|track transit',l['ne'],re.I)).most_common(3)]
nc=lambda s:re.sub(r'[^a-z]','',s.lower())
same=collections.defaultdict(list)
for x in CT: same[x['c']['cc']].append(x)
def kind(x): 
    m=collections.Counter(l['m'] for l in x['L']); return 'metro' if m['subway'] else 'light rail' if m['light_rail'] else 'monorail'
from PIL import Image,ImageDraw,ImageFont
def fnt(z,b=1):
    f=ImageFont.truetype(os.path.join(RP,'_build','fonts','Overpass.ttf'),z); f.set_variation_by_axes([800 if b else 400]); return f
def proj(P,box):
    la=sorted(p[0] for p in P); lo=sorted(p[1] for p in P); q=lambda v,f:v[int((len(v)-1)*f)]; f=.03 if len(P)>60 else 0
    a,b,c_,d_=q(la,f),q(la,1-f),q(lo,f),q(lo,1-f); k=math.cos(math.radians((a+b)/2)); w=max((d_-c_)*k,.01);h=max(b-a,.01); s=min((box[2]-box[0])/w,(box[3]-box[1])/h); cx,cy=(box[0]+box[2])/2,(box[1]+box[3])/2; mx,my=(c_+d_)/2,(a+b)/2
    return lambda p:(cx+(p[1]-mx)*k*s,cy-(p[0]-my)*s)
def picture(path,title,sub,J):
    W,H,z=1200,675,2; im=Image.new('RGB',(W*z,H*z),'#ffffff'); d=ImageDraw.Draw(im); f=proj([(s[2],s[3]) for s in J['S']],(40*z,150*z,(W-40)*z,(H-50)*z)); xy=[f((s[2],s[3])) for s in J['S']]
    for _,col,V in J['L']:
        for v in V: d.line([xy[i] for i in v],fill=col or '#52616b',width=7*z,joint='curve')
    R=(3.2 if len(xy)>200 else 4.5)*z
    for (x,y),s in zip(xy,J['S']):
        t=R*(1.5 if len(s[4])>1 else 1); d.ellipse([x-t,y-t,x+t,y+t],fill='#fff',outline='#13232f',width=int(1.6*z))
    d.rectangle([0,0,W*z,128*z],fill='#ffffff'); n=54
    while d.textlength(title,font=fnt(n*z))>1110*z: n-=2
    d.text((40*z,24*z),title,font=fnt(n*z),fill='#13232f'); d.text((40*z,88*z),sub,font=fnt(24*z,0),fill='#52616b'); d.rectangle([0,(H-34)*z,W*z,H*z],fill='#ffffff'); d.text((40*z,(H-30)*z),'datawithowais.github.io    Map data © OpenStreetMap contributors',font=fnt(17*z,0),fill='#52616b')
    im.resize((W,H),Image.LANCZOS).quantize(64).save(path,optimize=True)
rows=[]
def build(x):
    c,S_,L,st=x['c'],x['S'],x['L'],x['st']; nm=c['name']; k=kind(x); co=cname(c['cc']); full=[set(sum(l['v'],[])) for l in L]
    order=sorted(range(len(L)),key=lambda j:(not re.match(r'Line \d',L[j]['l']),int((re.findall(r'\d+',L[j]['l']) or [0])[0]) if re.match(r'Line \d',L[j]['l']) else 0,L[j]['l']))
    X=sorted((i for i in st if len({L[j]['l'] for j in S_[i]['L']})>1),key=lambda i:-len({L[j]['l'] for j in S_[i]['L']})); gaps=[]
    for l in L:
        for v in l['v']:
            for a,b in zip(v,v[1:]):
                d=KM((S_[a]['la'],S_[a]['lo']),(S_[b]['la'],S_[b]['lo']))
                if .15<d<60: gaps.append((d,a,b))
    g=sorted(gaps); med=g[len(g)//2][0]; far=g[-1]; big=max(range(len(L)),key=lambda j:len(full[j]))
    km={i:j for j,i in enumerate(st)}
    J=dict(S=[[S_[i]['n'],S_[i]['o'] if S_[i]['o']!=S_[i]['n'] else '',S_[i]['la'],S_[i]['lo'],sorted(order.index(j) for j in S_[i]['L'])] for i in st],L=[[L[j]['l'],L[j]['c'],[[km[i] for i in v] for v in L[j]['v']]] for j in order])
    d=RP+'cities/'+x['slug']; os.makedirs(d,exist_ok=True); old=json.load(open(d+'/map.json',encoding='utf-8')) if os.path.exists(d+'/map.json') else None
    if old and len(J['S'])<.85*len(old['S']):  # a sudden loss is more likely a mapping mistake: keep the old page
        print('kept old page',x['slug'],len(old['S']),'->',len(J['S'])); rows.append(dict(slug=x['slug'],name=nm,cc=c['cc'],co=co,k=k,n=len(old['L']),N=len(old['S']),lat=c['lat'],lon=c['lon'],a=bool(aslug(x)),f=0,t=0,d=0)); return
    if old==J: J=old
    json.dump(J,open(d+'/map.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    N=len(st); n=len(L); ns=nets(x); a=aslug(x); F=feeds(c); lab=lambda j:L[j]['l']
    p1=f'This map shows {n} {k} line{"s" if n!=1 else ""} and {N} stations in {nm}, {co}'+(f', run as {" and ".join(e(z) for z in ns[:2])}' if ns else '')+'.'
    if n>1: p1+=f' {e(lab(big))} has the most stations, {len(full[big])}.'
    if X: p1+=f' {e(S_[X[0]]["n"])} connects the most lines, {len({lab(j) for j in S_[X[0]]["L"]})}.' if len({lab(j) for j in S_[X[0]]['L']})>2 else f' There are {len(X)} stations where you can change lines.' if len(X)>1 else f' You can change lines at {e(S_[X[0]]["n"])}.'
    p2=f'Neighbouring stations are typically {med:.1f} km apart in a straight line. The longest gap is {far[0]:.1f} km, between {e(S_[far[1]]["n"])} and {e(S_[far[2]]["n"])}.'
    b=f'<article class="art"><h1>{e(nm)} {k} map and stations</h1><p>{p1}</p><p>{p2}</p>'
    if x['slug'] in('london','boston'): b+=f'<section class="lv" id="live" data-city="{x["slug"]}"><h2>{"Live line status" if x["slug"]=="london" else "Trains moving now"}</h2><p id="lvt" aria-live="polite">Loading live data.</p></section>'
    b+=f'<div class="mt"><label for="fs">Find a station<input id="fs" list="sl" autocomplete="off" placeholder="{e(S_[(X or st)[0]]["n"])}"></label><datalist id="sl"></datalist><span id="fm" role="status"></span></div><div id="map" role="region" aria-label="Map of {e(nm)} {k} lines" data-src="map.json"><img src="map.png" width="1200" height="675" alt="{e(nm)} {k} map with {n} line{'s' if n!=1 else ''} and {N} stations" style="width:100%;height:100%;object-fit:contain;background:#fff"></div><p class="by">Lines join stations directly, so they do not follow every curve of the track. Choose a station to see its lines.</p>'
    b+=f'<h2>{e(nm)} {k} lines and their stations</h2>'
    for j in order:
        v=L[j]['v'][0]; more=L[j]['more']; circ=v[0]==v[-1]
        ends=f'loop through {e(S_[v[0]]["n"])}' if circ else f'{e(S_[v[0]]["n"])} to {e(S_[v[-1]]["n"])}'
        b+=f'<details><summary><i style="background:{L[j]["c"] or "#52616b"}"></i>{e(lab(j))} <span>{len(full[j])} stations, {ends}</span></summary><ol>'+''.join(f'<li>{disp(S_[i])}</li>' for i in (v[:-1] if circ else v))+'</ol>'+(f'<p>Also served on branches: {", ".join(e(S_[i]["n"]) for i in more)}.</p>' if more else '')+'</details>'
    if len(X)>1: b+=f'<h2>Where to change lines</h2>'+tab(['Station','Lines'],[[e(S_[i]['n']),e(', '.join(dict.fromkeys(lab(j) for j in sorted(S_[i]['L'],key=order.index))))] for i in X[:12]])
    if a:
        m=A[a]; ck=lambda t:f'{int(t[:2])%24:02d}:{t[3:]}'; u=f'{S}world-metro-atlas/cities/{a}.html'
        t='Trains run through the night on at least one line.' if int(m['hours_with_service'])>=24 and a!='barcelona' else '' if a=='barcelona' else f'The first weekday train leaves at {ck(m["first_departure"])} and the last at {ck(m["last_departure"])}.'
        b+=f'<h2>First train, last train and frequency</h2><p>{t} '+(f'At the busiest time a train comes about every {float(m["best_peak_headway_min"]):g} minutes on the most frequent line. ' if a!='dublin' else '')+f'<a href="{u}">See {e(nm)} {e(m["system"])} hours and frequency line by line</a>.</p>'
    elif F: b+=f'<h2>First train, last train and frequency</h2><p>I have not measured train times for the {k} in {e(nm)} yet. The feeds below may include them. The operator has the current times.</p>'
    else: b+=f'<h2>First train, last train and frequency</h2><p>I found no open schedule feed for {e(nm)} in the Mobility Database, a large public list of transport feeds. This page shows lines and stations only, and the operator has the current times.</p>'
    if F:
        b+=f'<h2>Open transport data for {e(nm)}</h2><p>These public feeds cover the city, buses included. They are in the GTFS format that journey planners use.</p>'+tab(['Publisher','What it holds','Feed'],[[e(f['provider'][:90])+(f' ({e(f["name"][:50])})' if f['name'] and f['name']!=f['provider'] else ''),'Schedules' if f['data_type']=='gtfs' else 'Live: '+e({'vp':'vehicle positions','tu':'trip updates','sa':'service alerts'}.get(f['entity_type'],f['entity_type'].replace('|',', ').replace('vp','vehicle positions').replace('tu','trip updates').replace('sa','service alerts'))),f'<a href="https://mobilitydatabase.org/feeds/{f["data_type"]}/{f["id"]}">{f["id"]}</a>'] for f in F])
    ot=[y for y in same[c['cc']] if y is not x][:14] or sorted((y for y in CT if y is not x),key=lambda y:KM((c['lat'],c['lon']),(y['c']['lat'],y['c']['lon'])))[:8]
    st_=STUDY.get(x['slug'],[])
    if st_: b+='<h2>Studies of this city</h2><ul>'+''.join(f'<li><a href="{S}{u}">{t}</a></li>' for u,t in st_)+'</ul>'
    b+=f'<h2>{"Other cities in "+e(co) if any(y is not x for y in same[c["cc"]]) else "Nearest cities"}</h2><ul class="xs">'+''.join(f'<li><a href="{S}cities/{y["slug"]}/">{e(y["c"]["name"])}</a></li>' for y in ot)+f'</ul><p><a href="{S}cities/">All cities</a></p>'
    b+=f'<h2>About this page</h2><p>Lines and stations come from <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>, which volunteers keep up to date. Data © OpenStreetMap contributors, under the Open Database License. Collected {TODAY}. A new line or a renamed station may take time to appear, and counts can differ from official ones because large interchanges are sometimes mapped as one station and sometimes as two. Do not use this page to plan a journey. <a href="map.json" download="{x["slug"]}-stations.json">Download the stations and lines</a>.</p></article><script src="/assets/metro-map.js" defer></script>'
    t=f'{nm} {k} map: {n} line{"s" if n!=1 else ""}, all {N} stations'; de=f'{nm} {k} map with all {N} stations'+(f' on {n} lines' if n>1 else '')+', station names in order, where to change'+(', first and last trains' if a else '')+' and open data feeds.'
    lib.page(f'cities/{x["slug"]}/',t,de,b,[{"@type":"Dataset","name":f'{nm} {k} lines and stations',"description":de,"image":f'{S}cities/{x["slug"]}/map.png',"url":f'{S}cities/{x["slug"]}/',"creator":{"@id":P["@id"]},"license":"https://opendatacommons.org/licenses/odbl/1-0/","isBasedOn":"https://www.openstreetmap.org/","dateModified":TODAY,"spatialCoverage":{"@type":"Place","name":f'{nm}, {co}',"geo":{"@type":"GeoCoordinates","latitude":c['lat'],"longitude":c['lon']}},"isAccessibleForFree":True,"distribution":[{"@type":"DataDownload","encodingFormat":"application/json","contentUrl":f'{S}cities/{x["slug"]}/map.json'}]}],f'{nm} {k}')
    if old!=J or not os.path.exists(d+'/map.png'): picture(d+'/map.png',f'{nm} {k} map',f'{n} line{"s" if n!=1 else ""}, {N} stations',J)
    h=open(d+'/index.html',encoding='utf-8').read(); im=f'{S}cities/{x["slug"]}/map.png'; h=h.replace(f'<meta property="og:image" content="{S}muhammad-owais.jpg">',f'<meta property="og:image" content="{im}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675"><meta name="twitter:card" content="summary_large_image">'); assert im in h; open(d+'/index.html','w',encoding='utf-8').write(h)
    rows.append(dict(slug=x['slug'],name=nm,cc=c['cc'],co=co,k=k,n=n,N=N,lat=c['lat'],lon=c['lon'],a=bool(a),f=len(F),t=len(t),d=len(de)))
def index():
    by=collections.defaultdict(list)
    for r in rows: by[r['co']].append(r)
    N=sum(r['N'] for r in rows); top=sorted((r for r in rows if r['k']=='metro'),key=lambda r:-r['N'])[:10]
    pts=[[r['name'],r['slug'],round(r['lat'],3),round(r['lon'],3),r['N'],r['n']] for r in rows]; json.dump(pts,open(RP+'cities/cities.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    b=f'<article class="art"><h1>Metro and light rail maps, city by city</h1><p>Maps of {len(rows)} cities in {len(by)} countries, with {N:,} stations by name and every line in order. Some of these systems have no open schedule feed that I could find, so they are missing from most transport datasets.</p><div class="mt"><label for="fc">Find a city<input id="fc" autocomplete="off" placeholder="Seoul"></label><span id="fn" role="status"></span></div><div id="map" role="region" aria-label="World map of cities with a metro or light rail" data-src="cities.json"></div><p class="by">Larger circles have more stations. Choose one to open the city.</p><p>Everything in one download: <a href="data/metro_cities.csv">cities</a>, <a href="data/metro_stations.csv">stations with coordinates</a>, <a href="data/metro_lines.csv">lines</a> and <a href="data/metro_line_stations.csv">the stations of each line in order</a> (CSV). Data © OpenStreetMap contributors, Open Database License.</p><h2>The ten largest by number of stations</h2>'+tab(['City','Country','Stations','Lines'],[[f'<a href="{S}cities/{r["slug"]}/">{e(r["name"])}</a>',e(r['co']),f"{r['N']:,}",r['n']] for r in top])+'<p>Counts come from the map and can differ from official ones. They cover the whole urban area where lines cross city limits.</p>'
    for c in sorted(by): b+=f'<section class="ct"><h2>{e(c)}</h2><ul class="xs">'+''.join(f'<li><a href="{S}cities/{r["slug"]}/">{e(r["name"])}</a> <small>{r["N"]}</small></li>' for r in sorted(by[c],key=lambda r:r['name']))+'</ul></section>'
    b+=f'<h2>About these maps</h2><p>Lines and stations come from <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>. Data © OpenStreetMap contributors, under the Open Database License. Collected {TODAY}. The number beside each city is its stations on the map. For train times in 55 of these cities, see the <a href="{S}world-metro-atlas/">World Metro Atlas</a>.</p></article><script src="/assets/world-map.js" defer></script>'
    lib.CSS+='.ct h2{font-size:20px;margin:26px 0 6px!important}.xs small{color:var(--sl);font-size:13px}'
    lib.page('cities/',f'Metro maps of {len(rows)} cities, with every station name',f'Metro and light rail maps of {len(rows)} cities in {len(by)} countries, from Seoul and Tokyo to London and Delhi. Every line and station by name, with open data.',b,[{"@type":"CollectionPage","name":"Metro and light rail maps, city by city","url":S+"cities/","author":{"@id":P["@id"]}}],'City maps')
    p=RP+'cities/index.html'; h=open(p,encoding='utf-8').read(); open(p,'w',encoding='utf-8').write(h.replace(f'content="{S}muhammad-owais.jpg">',f'content="{S}cities/cover.png"><meta name="twitter:card" content="summary_large_image">'))
if __name__=='__main__':
    for x in CT: build(x)
    assert len(rows)>=250 and sum(r['N'] for r in rows)>18000,'too little data, nothing published'
    index()
    m=open(RP+'sitemap.xml',encoding='utf-8').read()
    add=''.join(f'  <url><loc>{S}cities/{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in ['']+[r['slug']+'/' for r in rows] if f'<loc>{S}cities/{u}</loc>' not in m); open(RP+'sitemap.xml','w',encoding='utf-8').write(m.replace('</urlset>',add+'</urlset>'))
    json.dump(rows,open('rows.json','w',encoding='utf-8'),ensure_ascii=False)
    print(len(rows),'pages; atlas matched',sum(r['a'] for r in rows),'unmatched atlas',set(A)-{aslug(x) for x in CT}); print('long titles',[(r['name'],r['t']) for r in rows if r['t']>62][:8],'with feeds',sum(r['f']>0 for r in rows),collections.Counter(r['k'] for r in rows))
