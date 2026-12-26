import pandas as pd,json
from concurrent.futures import ProcessPoolExecutor
U=['QHr','ROUTE','DIRECTION','STOPCODE','STOPNAME','STOPSEQUENCE','Load','Capacity','Seats']
def one(f):
    d=pd.read_csv(f'busto/2025_{f}.csv',usecols=U,dtype={'ROUTE':str,'STOPCODE':str,'QHr':str},encoding='utf-8-sig')
    t=d.QHr.str.split(':',expand=True).astype(int); d['q']=t[0]*4+t[1]//15; d=d[(d.q>=24)&(d.q<92)]; out={}
    k=['STOPSEQUENCE','STOPCODE','STOPNAME']
    for (r,dr),g in d.groupby(['ROUTE','DIRECTION']):
        P=g.groupby(k+['q'])[['Load','Capacity','Seats']].sum().unstack('q',fill_value=0); L=P['Load'].reindex(columns=range(24,92),fill_value=0).T.rolling(4).sum().T; C=P['Capacity'].reindex(columns=range(24,92),fill_value=0).T.rolling(4).sum().T; E=P['Seats'].reindex(columns=range(24,92),fill_value=0).T.rolling(4).sum().T
        day=P['Load'].sum(axis=1); full=C.max(axis=1).max()
        V=(L/C.where(C>=max(100,0))); 
        if V.notna().sum().sum()==0: continue
        *i,q=V.stack().idxmax(); q=int(q); ln=[[n.title().replace("'S","'s"),round(float(L.at[(s,c,n),q])),round(float(C.at[(s,c,n),q]))] for s,c,n in L.index if C.at[(s,c,n),q]>0]
        out.setdefault(r,[]).append([int(dr),f'{(q-3)//4:02d}:{(q-3)%4*15:02d}',round(float(V.stack().max())*100),i[2].title().replace("'S","'s"),ln])
    return out
if __name__=='__main__':
    with ProcessPoolExecutor(3) as x: R={k:v for o in x.map(one,'ABCL') for k,v in o.items()}
    json.dump(R,open('profiles.json','w'),separators=(',',':')); b={r:max(v,key=lambda z:z[2]) for r,v in R.items()}
    pd.Series({r:z[2] for r,z in b.items()}).to_pickle('busy.pkl'); s=pd.Series({r:z[2] for r,z in b.items() if not r.startswith('N')}); print(len(R),s.describe().round(0).to_dict(),(s>=80).sum(),(s>=69).sum()); print(sorted(((z[2],r,z[1],z[3]) for r,z in b.items() if not r.startswith('N')),reverse=True)[:14]); import os;print(os.path.getsize('profiles.json')/1e6)
