import json,math,re,collections,unicodedata,csv,pickle
KM=lambda a,b:math.hypot((a[0]-b[0])*110.57,(a[1]-b[1])*111.32*math.cos(math.radians((a[0]+b[0])/2)))
CO={l.split('\t')[0]:l.split('\t')[4] for l in open('country.txt',encoding='utf-8') if l[0]!='#'}
G=collections.defaultdict(list)
for l in open('cities15000.txt',encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if f[7] in('PPLX','PPLH','PPLQ'): continue
    c=dict(name=f[1],ascii=f[2],lat=float(f[4]),lon=float(f[5]),cc=f[8],pop=int(f[14]),code=f[7]); G[int(c['lat']),int(c['lon'])].append(c)
def city(p):
    b=None;s=0
    for i in(-1,0,1):
        for j in(-1,0,1):
            for c in G[int(p[0])+i,int(p[1])+j]:
                d=KM(p,(c['lat'],c['lon']))
                if d<45:
                    v=c['pop']**.9/(1+(d/9)**2.6)*(1.6 if c['code'] in('PPLC','PPLA') else 1)
                    if v>s: b,s=c,v
    return b
lat=lambda s:all(ord(ch)<0x250 or 0x1E00<=ord(ch)<0x1F00 or not ch.isalpha() for ch in s)
def nm(t):
    n=t.get('name','').strip(); en=(t.get('name:en') or t.get('int_name') or t.get('name:latin') or t.get('name:zh_pinyin') or t.get('name:zh-Latn-pinyin') or t.get('name:ja-Latn') or t.get('name:ja_rm') or t.get('name:ko-Latn') or t.get('name:ko_rm') or '').strip()
    if lat(n): return n,''
    if not en:
        m=re.findall(r"[A-Za-z][A-Za-z0-9 .'’&()/-]{2,}",n); en=m[-1].strip() if m else ''
    return (en,n) if en else (n,'')
C={};skip=collections.Counter()
BAD=re.compile(r'disney|zoo|theme|funicular|scala mobile|test|closed|proposed|planned|construction|airport.*(shuttle|people)|people mover|skylink|air ?train|planetrain|tram(?!way)\b.*terminal|legoland|museum|heritage|park railway|детск',re.I)
for mode in('subway','light_rail','monorail'):
    E=json.load(open(f'osm_{mode}.json',encoding='utf-8'))['elements'];N={x['id']:x for x in E if x['type']=='node'}
    for r in E:
        if r['type']!='relation': continue
        t=r['tags']; full=' '.join(t.get(k,'') for k in('name','name:en','network','operator'))
        if BAD.search(full): skip['named out']+=1; continue
        st=[]
        for m in r['members']:
            n=N.get(m['ref']) if m['type']=='node' else None
            if n and m['role'].startswith('stop') and 'inactive' not in m['role']:
                a,o=nm(n.get('tags',{}))
                if a and not(st and st[-1][0]==a): st.append((a,o,n['lat'],n['lon']))
        if len(st)<3: skip['under 3 stops']+=1; continue
        la=sorted(s[2] for s in st)[len(st)//2];lo=sorted(s[3] for s in st)[len(st)//2]; c=city((la,lo))
        if not c: skip['no city']+=1; continue
        k=(c['name'],c['cc']); C.setdefault(k,dict(city=c,rel=[]))['rel'].append(dict(mode=mode,t=t,st=st))
print(len(C),'places',dict(skip)); pickle.dump((C,CO),open('grouped.pkl','wb'))
rows=sorted(((sum(1 for _ in {s[0] for r in v['rel'] for s in r['st']}),k,len(v['rel']),collections.Counter(r['t'].get('network','?') for r in v['rel']).most_common(3)) for k,v in C.items()),reverse=True)
for x in rows[:45]: print(x)
print([ (k[0],k[1],n) for n,k,_,_ in rows if n<12]); print(sum(1 for x in rows if x[0]>=8))
