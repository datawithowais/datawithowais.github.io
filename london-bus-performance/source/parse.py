import pymupdf as f,collections,re,glob,os,sys,pickle
from concurrent.futures import ProcessPoolExecutor
ST=re.compile(r'^(BP|R|LT|[A-Z]{1,2})?\d{1,5}[A-Z]?\d?$'); NUM=re.compile(r'^\d{3,4}$')
mins=lambda t:int(t[:-2])*60+int(t[-2:])
def one(p):
    r,_,dt=os.path.basename(p)[:-4].partition('-')
    try: d=f.open(p); t0=d[0].get_text()
    except Exception: return dict(route=r,daytype=dt,vehicles=None,operator='BROKEN',date='',trips=0,bus_hours=0,on_road=0,odd=0,times=[])
    m=re.search(r'vehicles used on schedule:\s*(\d+)',t0); veh=int(m.group(1)) if m else None
    im=re.search(r'Implementation date:\s*([\d-]+)',t0); op=re.search(r'Operator:\s*(.+)',t0); trips={}; odd=0
    for g in d:
        W=g.get_text('words'); L={}
        for w in sorted(W,key=lambda w:w[1]):
            k=next((k for k in list(L)[-2:] if abs(k-w[1])<4),None)
            L.setdefault(w[1] if k is None else k,[]).append(((w[0]+w[2])/2,w[4],w[1]))
        dep=[w for w in W if w[4] in('Dep.','Arr.')]
        if not dep: continue
        cols=sorted({round((w[0]+w[2])/2) for w in dep}); ydep=min(w[1] for w in dep)
        hd=[w for w in W if w[1]<ydep-1]; tr=[w for w in hd if w[4]=='Trip']
        if not tr: continue
        tx=min((w[0]+w[2])/2 for w in tr)
        nodes=[w for w in hd if re.match(r'^[A-Z0-9]{4,6}$',w[4]) and w[1]>min(x[1] for x in tr)+9]
        ny=min((w[1] for w in nodes),default=0)
        # stop codes sit in the row under the transit node row
        pub=[c for c in cols if any(abs((w[0]+w[2])/2-c)<9 and w[1]>ny+6 and ST.match(w[4]) for w in hd)]
        ps=set(pub); half=min((b-a for a,b in zip(cols,cols[1:])),default=30)*0.55
        for y,ws in L.items():
            if ws[0][2]<=ydep+3: continue
            no=[x for x in ws if tx-6<x[0]<tx+16 and x[1].isdigit()]
            if not no: continue
            v=[]
            for x in sorted(ws):
                if x[0]>min(cols)-half and NUM.match(x[1]):
                    c=min(cols,key=lambda c:abs(c-x[0]))
                    if abs(c-x[0])<half and c in ps: v.append(mins(x[1]))
            if len(v)>1:
                if v[-1]<v[0]: odd+=1; continue
                key=(int(no[0][1]),v[0]); trips[key]=(v[0],v[-1],pub[0]) 
    T=sorted((a,b) for a,b,_ in trips.values()); ev=sorted([(a,1) for a,b in T]+[(b,-1) for a,b in T],key=lambda z:(z[0],z[1])); c=m2=0
    for _,k in ev: c+=k;m2=max(m2,c)
    return dict(route=r,daytype=dt,vehicles=veh,operator=op.group(1).strip() if op else '',date=im.group(1) if im else '',trips=len(T),bus_hours=sum(b-a for a,b in T)/60,on_road=m2,odd=odd,times=T)
if __name__=='__main__':
    P=glob.glob('sch/*.pdf') if len(sys.argv)<2 else [f'sch/{x}.pdf' for x in sys.argv[1:]]
    with ProcessPoolExecutor(6) as x: R=list(x.map(one,P,chunksize=6))
    pickle.dump(R,open('sched.pkl','wb')); import pandas as pd; D=pd.DataFrame(R).drop(columns='times'); print(len(D)); print(D.head(12).to_string()); D['gap']=D.vehicles-D.on_road; print(D.gap.describe(),'zero trips',list(D[D.trips==0].route)[:30],'odd',D.odd.sum()); print(D[['vehicles','trips','bus_hours','on_road']].sum())
