import pandas as pd,json,numpy as np
L=lambda f:pd.DataFrame(json.load(open(f))); R=pd.read_pickle('R.pkl')
e=L('evall.json');e['route_id']=e.route_id.replace({'Q6':'Q06','Q7':'Q07','Q8':'Q08','Q9':'Q09'});e['v']=e.fare_evasion.astype(float);E=e.groupby(['route_id','quarter']).v.mean().unstack();print(E.columns.tolist())
d=E.sub(E.mean(axis=1),axis=0);print('sd across quarters, busy routes',d.loc[R.index[R.est>=8000].intersection(d.index)].stack().std())
rk={q:(R.paid/(1-E[q].reindex(R.index))).rank(ascending=False) for q in E}; print(pd.DataFrame(rk).loc[['BX19','BX36','BX9','BX2','BX15','BX39','BX41','M15+']]); print(E.loc[['BX19','BX36','BX9','BX2','BX15','BX39','BX41','M15+']])
m=E.mean(axis=1);R['est4']=R.paid/(1-m.reindex(R.index));R['r4']=R.est4.rank(ascending=False,method='min');R['rp']=R.paid.rank(ascending=False,method='min')
lo=R.paid/(1-(m-.05).reindex(R.index));hi=R.paid/(1-(m+.05).reindex(R.index).clip(upper=.95))
print(R.assign(lo=lo,hi=hi).sort_values('est4',ascending=False)[['paid','rp','est4','r4','lo','hi']].round().head(12))
H=R[(R.est4>=8000)&(R.rp-R.r4>=25)];print('hidden with yearly mean',len(H),H.index.str.startswith('BX').sum(),'total',R.est4.sum(),1-R[R.est4.notna()].paid.sum()/R.est4.sum(),'missing',R.est4.isna().sum())
try:
    o=L('o19.json');o['v']=o.r.astype(float)/o.d.astype(float);o=o.set_index('bus_route').v;x=pd.DataFrame({'p19':o,'est4':R.est4,'paid':R.paid}).loc[['BX19','BX36','BX9','BX2','BX15','BX39','BX41','M15+','B6','BX12+']];x['r19']=o.rank(ascending=False);print(x.round());print('2019 total',o.sum())
except Exception as ex: print('o19',ex)
