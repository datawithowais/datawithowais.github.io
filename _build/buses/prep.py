import sys;sys.path.append('pl')
import pandas as pd,zipfile,re,json,os,math,io,collections,shutil,csv
R='D:/portfolio/datawithowais.github.io/'
def simp(P,tol):  # Douglas-Peucker, metres
    if len(P)<3: return P
    k=math.cos(math.radians(P[0][0]));X=[(p[1]*111320*k,p[0]*110570) for p in P];keep={0,len(P)-1};st=[(0,len(P)-1)]
    while st:
        a,b=st.pop();ax,ay=X[a];dx,dy=X[b][0]-ax,X[b][1]-ay;L=dx*dx+dy*dy;m=0;j=-1
        for i in range(a+1,b):
            t=max(0,min(1,((X[i][0]-ax)*dx+(X[i][1]-ay)*dy)/L)) if L else 0;d=math.hypot(X[i][0]-ax-t*dx,X[i][1]-ay-t*dy)
            if d>m:m,j=d,i
        if m>tol: keep.add(j);st+=[(a,j),(j,b)]
    return [P[i] for i in sorted(keep)]
def enc(P):
    o='';la=lo=0
    for a,b in P:
        for v,q in((round(a*1e5),la),(round(b*1e5),lo)):
            d=v-q;d=~(d<<1) if d<0 else d<<1
            while d>=32: o+=chr((32|(d&31))+63);d>>=5
            o+=chr(d+63)
        la,lo=round(a*1e5),round(b*1e5)
    return o
km=lambda P:sum(math.hypot((a[0]-b[0])*110.57,(a[1]-b[1])*111.32*math.cos(math.radians(a[0]))) for a,b in zip(P,P[1:]))
UP={'SI','NY','JFK','LGA','LIRR','II','III','IV','NYU','CUNY','VA','PS','IS','HS','LI','NJ','UN','FDR','BQE'}
def cap(s): return re.sub(r"[A-Za-z][A-Za-z']*",lambda m:m.group(0).upper() if m.group(0).upper() in UP else 'via' if m.group(0).lower()=='via' else m.group(0).capitalize(),fix(s))
fix=lambda s:re.sub(r'\s+',' ',str(s).replace('<>','').replace('#','')).strip()
def write(folder,routes,stat):
    D=R+folder+'/r/'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); ov=[];ix=collections.defaultdict(set)
    for r in routes:
        for d in r['d']:
            for s in d['s']: ix[s[0]].add(r['id'])
        js=dict(id=r['id'],n=r['n'],x=stat.get(r['id'],{}),d=[dict(t=d['t'],k=round(km(d['p']),1),p=enc(simp(d['p'],8)),s=[[s[0],round(s[1],5),round(s[2],5),s[3]] for s in d['s']]) for d in r['d']])
        json.dump(js,open(D+r['f']+'.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); ov.append([r['id'],r['f'],r['n'],enc(simp(r['d'][0]['p'],35)),r.get('c',0)])
    json.dump(ov,open(R+folder+'/routes.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); json.dump({k:sorted(v) for k,v in sorted(ix.items())},open(R+folder+'/stops.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    t=[dict(id=r['id'],f=r['f'],n=r['n'],stops=len({s[3] for d in r['d'] for s in d['s']}),k=round(km(r['d'][0]['p']),1),c=r.get('c',0),x=stat.get(r['id'],{})) for r in routes]; json.dump(t,open(folder+'.json','w',encoding='utf-8'),ensure_ascii=False)
    print(folder,len(routes),'routes',len(ix),'stop names',len({s[3] for r in routes for d in r['d'] for s in d['s']}),'stops', {f:os.path.getsize(R+folder+'/'+f)//1024 for f in('routes.json','stops.json')},'KB; route files',sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB',max(os.path.getsize(D+f) for f in os.listdir(D))//1024)
num=lambda v:None if v!=v else v
def london():
    from pyproj import Transformer
    T=Transformer.from_crs(27700,4326,always_xy=True); q=pd.read_csv('../lon/geo/seq.csv',encoding='utf-8-sig',dtype={'Route':str,'Naptan_Atco':str}); q=q[q.Run.isin([1,2])]
    q['lon'],q['lat']=T.transform(q.Location_Easting.values,q.Location_Northing.values); P=pd.read_csv(R+'london-bus-performance/data/route_performance.csv').set_index('route')
    z=zipfile.ZipFile('../lon/geo/g.zip');G={}
    for n in z.namelist():
        if n.endswith('.xml'):
            for r,k,s,lo,la in re.findall(r'aContract_Line_No="([^"]+)" aLBSL_Run_No="([12])" aSequence_No="(\d+)">.*?<Location_Longitude>([-\d.]+)</Location_Longitude>\s*<Location_Latitude>([\d.]+)<',z.read(n).decode('utf-8','ignore'),re.S): G.setdefault((r,int(k)),[]).append((int(s),float(la),float(lo)))
    tc=lambda s:re.sub(r"\bS\b(?=\W|$)",'s',fix(s)) if not fix(s).isupper() else ' '.join(w.capitalize() for w in fix(s).split())
    out=[]
    for r,g in q.groupby('Route'):
        if not(r in P.index or re.fullmatch(r'6\d\d',r)): continue
        d=[]
        for k,h in g.groupby('Run'):
            h=h.sort_values('Sequence'); p=[(a,b) for _,a,b in sorted(G.get((r,k),[]))]; s=[(tc(n),a,b,i if isinstance(i,str) else '') for n,a,b,i,v in zip(h.Stop_Name,h.lat,h.lon,h.Naptan_Atco,h.Virtual_Bus_Stop)]
            if len(s)<2: continue
            d.append(dict(t=s[-1][0],p=p if len(p)>1 else [(x[1],x[2]) for x in s],s=s))
        if d: out.append(dict(id=r,f=r,n=(P.name.get(r) if 0 else (P.loc[r,'name'] if r in P.index and isinstance(P.loc[r,'name'],str) else f"{d[0]['s'][0][0]} - {d[0]['t']}")),d=d,c=1 if r.startswith('N') else 2 if r.startswith('SL') else 3 if re.fullmatch(r'6\d\d',r) else 0))
    st={r:{k:v for k,v in dict(riders=num(x.weekday_riders_autumn_2025),mph=num(x.scheduled_speed_kmh/1.609344),gap=num(x.minutes_between_buses_midday)).items() if v is not None} for r,x in P.iterrows()}
    out.sort(key=lambda r:(re.sub(r'\d','',r['id']),int(re.sub(r'\D','',r['id'])))); write('london-bus-map',out,st)
def ny():
    P=pd.read_csv(R+'new-york-bus-performance/data/route_performance.csv').set_index('route'); A={}
    for f in('m','bx','b','q','si','busco'):
        z=zipfile.ZipFile(f'../nyc/gtfs_{f}.zip'); rd=lambda n,**k:pd.read_csv(io.BytesIO(z.read(n)),dtype=str,**k)
        ro=rd('routes.txt').set_index('route_id'); t=rd('trips.txt',usecols=['route_id','trip_id','shape_id','direction_id','trip_headsign']); c=t.groupby(['route_id','direction_id','shape_id']).agg(n=('trip_id','size'),tr=('trip_id','first'),h=('trip_headsign','first')).reset_index().sort_values('n',ascending=False).drop_duplicates(['route_id','direction_id'])
        need=set(c.tr); s=pd.concat([x[x.trip_id.isin(need)] for x in rd('stop_times.txt',usecols=['trip_id','stop_id','stop_sequence'],chunksize=400000)]); s['q']=s.stop_sequence.astype(int); so=rd('stops.txt').set_index('stop_id'); sh=rd('shapes.txt'); sh=sh[sh.shape_id.isin(set(c.shape_id))]; sh['q']=sh.shape_pt_sequence.astype(int); SH={k:list(zip(g.shape_pt_lat.astype(float),g.shape_pt_lon.astype(float))) for k,g in sh.sort_values('q').groupby('shape_id')}; ST={k:g.sort_values('q').stop_id.tolist() for k,g in s.groupby('trip_id')}
        for x in c.sort_values('direction_id').itertuples():
            y=ro.loc[x.route_id]; d=dict(t=re.sub(r'^Select Bus Service |^Limited ','',cap(x.h)),p=SH.get(x.shape_id,[]),s=[(cap(so.stop_name[i]),float(so.stop_lat[i]),float(so.stop_lon[i]),i) for i in ST[x.tr]])
            if len(d['p'])<2: d['p']=[(q[1],q[2]) for q in d['s']]
            A.setdefault(x.route_id,dict(id=y.route_short_name,rid=x.route_id,f=x.route_id.replace('+','-sbs'),n=fix(y.route_long_name),d=[],m={'m':0,'bx':1,'b':2,'q':3,'si':4,'busco':3}[f]))['d'].append(d)
    B={'M':0,'BX':1,'B':2,'Q':3,'S':4}; out=list(A.values())
    for r in out: k=re.match(r'BXM|BM|QM|SIM|X',r['rid']); r['c']=5 if k else 1 if r['rid'].startswith('BX') else 0 if r['rid'][0]=='M' else 2 if r['rid'][0]=='B' else 3 if r['rid'][0]=='Q' else 4
    st={}
    for r in out:
        if r['rid'] in P.index: x=P.loc[r['rid']]; st[r['id']]={k:v for k,v in dict(riders=num(x.paid_riders_2026_10),all=num(x.estimated_all_riders_2026_10),mph=num(x.speed_mph_2026_10),gap=num(x.headway_midday_min)).items() if v is not None}
    out.sort(key=lambda r:(r['c'],re.sub(r'\d.*','',r['rid']),int((re.findall(r'\d+',r['rid']) or [0])[0]),r['rid'])); print('dup ids',[k for k,v in collections.Counter(r['id'] for r in out).items() if v>1]); write('new-york-bus-map',out,st); print('stats matched',len(st),'of',len(P))
if sys.argv[1]=='london': london()
else: ny()
