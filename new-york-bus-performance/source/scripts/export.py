# Writes the published CSV files and the JSON used by the page. Run in the folder that holds R.pkl.
import pandas as pd,json,sys,os,numpy as np
O=sys.argv[1]; R=pd.read_pickle('R.pkl'); T=pd.concat([pd.read_pickle(f+'.pkl') for f in('gtfs_b','gtfs_bx','gtfs_m','gtfs_q','gtfs_si','gtfs_busco')])
fx=lambda s:s.replace({'Q6':'Q06','Q7':'Q07','Q8':'Q08','Q9':'Q09'})
R['rank_paid']=R.paid.rank(ascending=False,method='min').astype(int); R['rank_all']=R.est.rank(ascending=False,method='min')
R['chg_paid']=(R.paid/R.paid25-1)*100; R['paid_h']=R.paid/R.bus_hours; R['all_h']=R.est/R.bus_hours; R['evade_pct']=R.evade*100
ev=sorted([(s,1) for s in T.s]+[(e,-1) for e in T.e]); c=m=0
for _,k in ev: c+=k; m=max(m,c)
s=pd.DataFrame(json.load(open('sph.json'))); s['route_id']=fx(s.route_id); s['m']=s.month.str[:7]; s['h']=s.h.astype(float); s['mi']=s.mi.astype(float); g=s.groupby(['route_id','m'])[['h','mi']].sum(); g=g[g.h>20]; SP=(g.mi/g.h).unstack(1).sort_index(axis=1); SP=SP[[c for c in SP if c<='2026-10']]
o=R.reset_index()[['route','short','name','paid','paid25','chg_paid','evade_pct','est','est_lo','est_hi','rank_paid','rank_all','paid19','rank19','weekday_trips','bus_hours','peak_buses','headway_am_min','headway_midday_min','headway_evening_min','paid_h','all_h','speed','speed25','speed19','even','delivered','addwait','ontime']].copy()
dec={k:1 for k in('chg_paid','evade_pct','bus_hours','headway_am_min','headway_midday_min','headway_evening_min','paid_h','all_h','even','delivered','addwait','ontime')}|{k:0 for k in('paid','paid25','est','est_lo','est_hi','paid19')}|{k:2 for k in('speed','speed25','speed19')}
o=o.round(dec); pub=o.rename(columns={'short':'public_route_name','paid':'paid_riders_2026_10','paid25':'paid_riders_2025_10','chg_paid':'paid_change_1y_pct','evade_pct':'riders_not_paying_pct','est':'estimated_all_riders_2026_10','est_lo':'estimate_low','est_hi':'estimate_high','paid19':'paid_riders_2019_10','rank19':'rank_paid_2019','paid_h':'paid_riders_per_bus_hour','all_h':'estimated_riders_per_bus_hour','speed':'speed_mph_2026_10','speed25':'speed_mph_2025_10','speed19':'speed_mph_2019_10','even':'evenly_spaced_trips_pct','delivered':'peak_buses_delivered_pct','addwait':'extra_wait_min','ontime':'journeys_within_5_min_pct'})
os.makedirs(O+'/data',exist_ok=True); pub.to_csv(O+'/data/route_performance.csv',index=False)
q=SP.stack().dropna().round(2).rename('weekday_speed_mph').reset_index(); q.columns=['route','month','weekday_speed_mph']; q[q.route.isin(R.index)].to_csv(O+'/data/monthly_weekday_speed.csv',index=False)
sm=s.groupby('m')[['h','mi']].sum(); allsp=(sm.mi/sm.h)
mon=[c for c in SP]; v=R.dropna(subset=['est']); big=R[R.est>=10000]
J={'months':mon,'net':[round(allsp[x],2) for x in mon],'peak':m,'trips':len(T),'hours':round(R.bus_hours.sum()),'paid':round(R.paid.sum()),'paid25':round(R.paid25.sum()),'all':round(v.est.sum()),'routes':[]}
for r in json.loads(o.to_json(orient='records')):
    r['sp']=[None if (r['route'] not in SP.index or pd.isna(x:=SP.loc[r['route'],c])) else round(x,2) for c in mon]; J['routes'].append(r)
json.dump(J,open(O+'/src/data.json','w'),separators=(',',':')); print({k:v for k,v in J.items() if k not in('months','net','routes')}, 'big',len(big),'hidden',((R.rank_paid-R.rank_all>=25)&(R.est>=8000)).sum())
print('median midday headway NY',R.headway_midday_min.median()); print(big.sort_values('speed')[['speed','est','even']].head(4)); print('speed net',allsp['2019-10'],allsp['2025-10'],allsp['2026-10'],mon[0],mon[-1]); print('Bronx in hidden',R[(R.rank_paid-R.rank_all>=25)&(R.est>=8000)].index.str.startswith('BX').sum()); print(R[(R.rank_paid-R.rank_all>=25)&(R.est>=8000)].index.tolist()); print(o[o.duplicated('short')][['route','short']].head())
