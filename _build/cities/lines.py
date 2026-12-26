import pickle,re,collections,json,math,sys
sys.path.append('pl')
from pypinyin import lazy_pinyin
from korean_romanizer.romanizer import Romanizer
CY=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюяіїєґўқғүұһәөң',['a','b','v','g','d','e','yo','zh','z','i','y','k','l','m','n','o','p','r','s','t','u','f','kh','ts','ch','sh','shch','','y','','e','yu','ya','i','yi','ye','g','u','q','gh','u','u','h','a','o','ng']))
def rom(n):
    if re.search('[а-яА-ЯіїєґІЇЄҐ]',n):
        o=''.join(CY.get(c.lower(),c).capitalize() if c.isupper() else CY.get(c,c) for c in n); return re.sub(r'\biy\b','y',o)
    if re.search('[가-힣]',n):
        try: return Romanizer(n).romanize().capitalize()
        except Exception: return n
    if re.search('[一-鿿]',n) and not re.search('[぀-ヿ]',n): return ''.join(lazy_pinyin(n)).capitalize()
    return n
exec(open('group.py',encoding='utf-8').read().split('C={};skip')[0].replace('if __name__!="__main__": raise SystemExit',''))
C,_=pickle.load(open('grouped.pkl','rb')); C={k:v for k,v in C.items() if k[1]!='PK'}
cl0=lambda s:re.sub(r'(?i)\s*[-,(–]?\s*(platforms? ?\d.*|plat\.? ?\d.*|gleis \d.*|quai \d.*|and[eé]n \d.*|track \d.*|o-train.*|(north|south|east|west|in|out)bound.*)$','',s) or s
cl=lambda s:cl1(cl0(s))
cl1=lambda s:re.sub(r'\s+',' ',re.sub(r'(?i)\s*(\(.*?\)|underground station|metro station|subway station|railway station|\bstation\b|\bstn\b\.?|地铁站|地鐵站|站$|駅$|역$)','',s)).strip(' -,') or s
# English names known anywhere for the same local name
en=collections.defaultdict(collections.Counter)
for v in C.values():
    for r in v['rel']:
        for a,o,_,_ in r['st']:
            if o: en[cl(o)][cl(a)]+=1
def stops(v): return [(s[2],s[3]) for r in v['rel'] for s in r['st']]
net=lambda r:r['t'].get('network') or r['t'].get('operator') or ''
def near(a,b):
    g=collections.defaultdict(list)
    for p in set(b): g[round(p[0]*100),round(p[1]*100)].append(p)
    return sum(any(KM(p,q)<.25 for i in(-1,0,1) for j in(-1,0,1) for q in g.get((round(p[0]*100)+i,round(p[1]*100)+j),())) for p in set(a))
KEEP={'Yokohama'}
ch=1
while ch:
    ch=0; K=sorted(C,key=lambda k:len(stops(C[k])))
    for a in K:
        A=C[a];pa=(A['city']['lat'],A['city']['lon'])
        for b in reversed(K):
            if a==b or b not in C or len(stops(C[b]))<len(stops(A)): continue
            if a[1]!=b[1] or a[0] in KEEP or b[0] in KEEP: continue
            d=KM(pa,(C[b]['city']['lat'],C[b]['city']['lon']))
            if d>75: continue
            sh=near(stops(A),stops(C[b])); same={net(r) for r in A['rel']}&{net(r) for r in C[b]['rel']}-{''}
            if (sh>=2 and (same or len({s[0] for r in A['rel'] for s in r['st']})<25) and d<60) or (sh>=1 and same and d<75):
                w=max((C[b],A),key=lambda x:x['city']['pop']); C[b]=dict(city=C[b]['city'],rel=C[b]['rel']+A['rel']); 
                C[b]['city']=w['city'] if d<40 else C[b]['city']
                print('m',a,'->',b,sh); del C[a]; ch=1; break
        if ch: break
def label(t,mode):
    if 'Docklands' in (t.get('network') or ''): return 'Docklands Light Railway'
    x=label0(t,mode)
    if ';' in x: x=x.split(';')[0].replace(' line','').strip(); x='Line '+x if re.fullmatch(r'[A-Z]?\d+',x) else x
    if re.fullmatch('(?i)red|blue|green|orange|yellow|purple|pink|brown|silver|gold|violet|teal|aqua|magenta|grey|gray|black|white|lime|expo|copper|turquoise',x): x+=' Line'
    if (x in (t.get('network',''),t.get('network:en',''),t.get('operator','')) or re.fullmatch(r'[\w. ]{0,20}(Metro|Subway|Metropolitan)',x)) and t.get('ref') and lat(t['ref']): x='Line '+t['ref'][:12]
    if not lat(x):
        m=re.search(r'(\d+)',x); x='Line '+m.group(1) if m else rom(re.sub('^(地铁|轻轨|地鐵|輕軌)\s*','',x))
    x=re.sub(r'^<(\w)>$',r'Line \1 express',x); x=re.sub(r'(?i)^(subway line|metro line|line|subway|metro) (?=[A-Z]\d+$)','',x); x=re.sub(r'^(Osaka Metro|Osaka Municipal Subway|Incheon Subway) (?=.*[Ll]ine)','',x)
    return x
def label0(t,mode):
    ref=(t.get('ref') or '').strip(); n=(t.get('name:en') or t.get('name') or '').strip(); n=re.split(r'\s*[:：(（]|\s[-–—=]+>?\s|→|⇒|=>',n)[0].strip()
    if re.fullmatch(r'\d{1,3}[A-Za-z]?',ref): return 'Line '+ref
    e=t.get('name:en') or (t.get('name') if lat(t.get('name') or 'я') else '') or ''
    m=re.search(r"((?:(?:& )?[A-ZŌŪ][\w'’.&]*[ -]){1,5}[Ll]ine)\b",re.sub(r'\s*-\s+',' ',e))
    if m and not re.search(r'\d',m.group(1)) and not re.fullmatch(r'(?i)(\w+ )?(subway|metro|metropolitana|underground|light rail|tram|south|north|east|west) line',m.group(1)):
        x=m.group(1); x=re.sub(r'^(MTR|MRT|LRT|Tokyo Metro|Toei Subway|Toei|Rail|Subway|Metro) (?=\w+.* ?[Ll]ine)','',x); return x
    if re.fullmatch(r'[A-Z]',ref): return 'Line '+ref
    if t.get('name:en') and lat(n) and 3<len(n)<45: return n
    if ref and lat(ref) and len(ref)<40: return ref if len(ref)<=5 or 'ine' in ref else ref+' line'
    if lat(n) and n: return n[:45]
    m=re.search(r'(\d+)\s*[号號]',t.get('name','')); 
    return 'Line '+m.group(1) if m else (n[:45] or 'Line')
OUT=[];miss=tot=0
for k,v in C.items():
    S=[];geo=collections.defaultdict(list);g=collections.defaultdict(list)   # stations: same name within 700 m
    def sid(a,o,la,lo):
        a,o=cl(a),cl(o) if o else ''
        if not lat(a):
            e=en.get(a); 
            if e: o,a=a,e.most_common(1)[0][0]
            else:
                x=rom(a)
                if x!=a: o,a=a,x
        key=re.sub(r'[^a-z0-9一-鿿぀-ヿ가-힣؀-ۿЀ-ӿ]','',a.lower())
        for i in g[key]:
            if KM((S[i]['la'],S[i]['lo']),(la,lo))<.7: 
                if o and not S[i]['o']: S[i]['o']=o
                return i
        cell=(round(la*500),round(lo*500))
        if len(key)>3:
            for ci in(-1,0,1):
                for cj in(-1,0,1):
                    for i,k2 in geo[cell[0]+ci,cell[1]+cj]:
                        if (key.startswith(k2) or k2.startswith(key)) and KM((S[i]['la'],S[i]['lo']),(la,lo))<.15: g[key].append(i); return i
            geo[cell].append((len(S),key))
        S.append(dict(n=a,o=o,la=round(la,5),lo=round(lo,5),L=set())); g[key].append(len(S)-1); return len(S)-1
    P=collections.OrderedDict()
    for r in v['rel']:
        if k[1]=='JP' and (';' in r['t'].get('ref','')+r['t'].get('network','') or re.search('Bypass|直通|急行|特急|S-TRAIN|ライナー|[Ee]xpress',r['t'].get('name','')+r['t'].get('name:en',''))) and 'モノレール' not in r['t'].get('network',''): continue
        lb=label(r['t'],r['mode']); q=[]
        for s in r['st']:
            i=sid(*s)
            if not q or q[-1]!=i: q.append(i)
        if len(set(q))<3: continue
        nk=re.sub('[^a-z0-9 ]','',__import__('unicodedata').normalize('NFKD',lb.lower())); P.setdefault((r['mode'],'' if 'ine' in lb and not re.search(r'\d',lb) and len(lb)>7 else net(r),nk),[]).append((q,r['t'],lb))
    L=[]
    for (mode,nt,_),V in P.items():
        V.sort(key=lambda x:-len(set(x[0]))); main,t,lb=V[0]; seen=set(main); var=[main]; more=[]
        for q,_,_ in V[1:]:
            if set(q)-seen: var.append(q); more+=[i for i in q if i not in seen]; seen|=set(q)
        col=next((x[1].get('colour','') for x in V if re.fullmatch(r'#[0-9A-Fa-f]{6}',x[1].get('colour',''))),''); 
        L.append(dict(l=lb,c=col,m=mode,net=net(dict(t=t)),ne=t.get('network:en') or (net(dict(t=t)) if lat(net(dict(t=t))) else ''),v=var,more=list(dict.fromkeys(more)),wd=t.get('network:wikidata','')))
    # a line that only repeats part of another with the same label
    keep=[]
    for x in sorted(L,key=lambda x:-len(set(sum(x['v'],[])))):
        s=set(sum(x['v'],[]))
        if any(y['l'].lower()==x['l'].lower() and len(s-set(sum(y['v'],[])))<=1 for y in keep): continue
        keep.append(x)
    full=[set(sum(x['v'],[])) for x in keep]; rep=[j for j,s in enumerate(full) if len(s)<=4 and any(j!=q and s<full[q] for q in range(len(keep)))]
    keep=[x for j,x in enumerate(keep) if j not in rep]
    for j,x in enumerate(keep):
        for i in set(sum(x['v'],[])): S[i]['L'].add(j)
    use=[i for i,s in enumerate(S) if s['L']]
    if len(use)<6: continue
    tot+=len(use);miss+=sum(not lat(S[i]['n']) for i in use)
    OUT.append(dict(key=k,city=v['city'],S=S,L=keep))
OUT.sort(key=lambda o:-sum(1 for s in o['S'] if s['L'])); pickle.dump((OUT,CO),open('cities.pkl','wb'))
print(len(OUT),'cities',tot,'stations, no Latin name',miss,'lines',sum(len(o['L']) for o in OUT)); print([(o['city']['name'],sum(1 for s in o['S'] if s['L']),len(o['L']),sum(not lat(s['n']) for s in o['S'] if s['L'])) for o in OUT][:60])
for c in('London','Hong Kong','Moscow','Tokyo','Panama City'): 
    o=next(o for o in OUT if o['city']['name']==c); print(c,[(l['l'],l['ne'] or l['net'],len(l['v'][0]),len(l['more']),l['c']) for l in o['L']])
