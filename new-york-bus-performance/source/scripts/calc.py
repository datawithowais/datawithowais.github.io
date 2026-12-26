import pandas as pd,json,numpy as np
L=lambda f:pd.DataFrame(json.load(open(f)))
T=pd.concat([pd.read_pickle(f+'.pkl') for f in('gtfs_b','gtfs_bx','gtfs_m','gtfs_q','gtfs_si','gtfs_busco')])
fx=lambda s:s.replace({'Q6':'Q06','Q7':'Q07','Q8':'Q08','Q9':'Q09'})
A=L('oct26.json');B=L('oct25.json')
for x in(A,B): x['v']=x.r.astype(float)/x.d.astype(float)
A=A.set_index('bus_route').v;B=B.set_index('bus_route').v
ev=L('ev.json'); ev['route_id']=fx(ev.route_id); ev['fare_evasion']=ev.fare_evasion.astype(float); print(ev.groupby('quarter').route_id.nunique(), ev.duplicated(['quarter','route_id']).sum(), ev.columns.tolist())
E=ev.groupby(['route_id','quarter']).fare_evasion.mean().unstack(); print(E.describe()); print('missing 26Q3',[r for r in T.route_id.unique() if r not in E.index or pd.isna(E.loc[r,'2026-Q3'])][:40])
def fleet(g):
    x=sorted([(s,1) for s in g.s]+[(e,-1) for e in g.e]);c=m=0
    for _,k in x:c+=k;m=max(m,c)
    return m
hw=lambda g,a,b:np.nan if (x:=g[(g.s>=a*3600)&(g.s<b*3600)]).empty else (b-a)*60/x.groupby('direction_id').size().max()
R=pd.DataFrame([dict(route=r,short=g.route.iloc[0],name=g.name.iloc[0],feed=g.feed.iloc[0],weekday_trips=len(g),bus_hours=(g.e-g.s).sum()/3600,peak_buses=fleet(g),headway_am_min=hw(g,7,9),headway_midday_min=hw(g,10,14),headway_evening_min=hw(g,19,22)) for r,g in T.rename(columns={'name':'nm'}).assign(name=T['name']).groupby('route_id')]).set_index('route')
R['paid']=A.reindex(R.index);R['paid25']=B.reindex(R.index);R['evade']=E['2026-Q3'].reindex(R.index);R['evade25']=E['2025-Q3'].reindex(R.index)
R['est']=R.paid/(1-R.evade);R['est25']=R.paid25/(1-R.evade25)
s=L('speed.json');s['route_id']=fx(s.route_id);s['h']=s.total_operating_time.astype(float);s['mi']=s.total_mileage.astype(float);g=s.groupby([s.month.str[:4],'route_id'])[['h','mi']].sum();sp=(g.mi/g.h).unstack(0);R['speed']=sp['2026'];R['speed25']=sp['2025'];R['speed19']=sp['2019']
w=L('wait.json');w['route_id']=fx(w.route_id);w['p']=w.number_of_trips_passing_wait.astype(float);w['n']=w.number_of_scheduled_trips.astype(float);w=w[w.month.str[:4]=='2026'].groupby('route_id')[['p','n']].sum();R['even']=100*w.p/w.n
d=L('deliv.json');d['route_id']=fx(d.route_id);d['p']=d.actual_number_of_buses.astype(float);d['n']=d.scheduled_number_of_buses.astype(float);d=d[d.month.str[:4]=='2026'].groupby('route_id')[['p','n']].sum();R['delivered']=100*d.p/d.n
c=L('cj.json');c['route_id']=fx(c.route_id);c=c[c.month.str[:4]=='2026'];c['n']=c.number_of_customers.astype(float)
for k in('additional_bus_stop_time','customer_journey_time'): c[k]=c[k].astype(float)*c.n
c=c.groupby('route_id')[['n','additional_bus_stop_time','customer_journey_time']].sum();R['addwait']=c.additional_bus_stop_time/c.n;R['ontime']=100*c.customer_journey_time/c.n
R.to_pickle('R.pkl');print(R.describe().round(2).T.to_string());v=R.dropna(subset=['est'])
print('sum paid',R.paid.sum(),'est',v.est.sum(),'implied evasion',1-v.paid.sum()/v.est.sum(),'| paid yoy',R.paid.sum()/R.paid25.sum()-1,'est yoy',(q:=R.dropna(subset=['est','est25'])).est.sum()/q.est25.sum()-1,'| hrs',R.bus_hours.sum(),'per hr paid',R.paid.sum()/R.bus_hours.sum(),'est',v.est.sum()/v.bus_hours.sum(),'speed',s[s.month.str[:4]=='2026'].mi.sum()/s[s.month.str[:4]=='2026'].h.sum(),s[s.month.str[:4]=='2019'].mi.sum()/s[s.month.str[:4]=='2019'].h.sum())
v=v.assign(rp=v.paid.rank(ascending=False),re=v.est.rank(ascending=False));v['jump']=v.rp-v.re;print(v.sort_values('est',ascending=False)[['paid','rp','est','re','evade','speed','even']].round(2).head(15).to_string());print(v[v.est>8000].sort_values('jump')[['paid','rp','est','re','evade']].round(2).iloc[list(range(6))+list(range(-8,0))].to_string())
print([ (x['quarter'],x['fare_evasion']) for x in json.load(open('evs.json'))][-9:])
