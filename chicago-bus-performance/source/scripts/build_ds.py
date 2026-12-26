import pandas as pd,numpy as np,json,os
T=pd.read_pickle('trips_wed.pkl'); bus=pd.read_pickle('bus.pkl').set_index('route_id'); d=pd.read_pickle('rid.pkl')
rows=[]
def fleet(g):
    ev=sorted([(s,1) for s in g.s]+[(e,-1) for e in g.e],key=lambda x:(x[0],x[1])); c=m=0
    for _,k in ev: c+=k; m=max(m,c)
    return m
def hw(g,a,b):
    x=g[(g.s>=a*3600)&(g.s<b*3600)]
    if x.empty: return np.nan
    return (b-a)*60/x.groupby('direction_id').size().max()
for r,g in T.groupby('route_id'):
    h=(g.e-g.s).sum()/3600; mi=g.mi.sum()
    rows.append(dict(route=r,name=bus.route_long_name[r],weekday_trips=len(g),bus_hours=h,bus_miles=mi,avg_speed_mph=mi/h,peak_buses=fleet(g),headway_am_min=hw(g,7,9),headway_midday_min=hw(g,10,14),headway_evening_min=hw(g,19,22),first_trip_h=g.s.min()/3600,last_trip_h=g.s.max()/3600))
R=pd.DataFrame(rows).set_index('route')
w=d[d.daytype=='W'].groupby(['route','ym']).rides.agg(['mean','count']).reset_index()
P=w[w['count']>=15].pivot(index='route',columns='ym',values='mean')
for c in ('2019-09','2025-09','2026-09'): R['riders_'+c.replace('-','_')]=P[c].reindex(R.index)
R['change_1y_pct']=(R.riders_2026_09/R.riders_2025_09-1)*100; R['change_since_2019_pct']=(R.riders_2026_09/R.riders_2019_09-1)*100
R['riders_per_bus_hour']=R.riders_2026_09/R.bus_hours; R['riders_per_trip']=R.riders_2026_09/R.weekday_trips
print('in schedule not in riders:',R[R.riders_2026_09.isna()].index.tolist()); print('riders not schedule:',[ (r,round(P['2026-09'][r])) for r in P.index if P['2026-09'].notna()[r] and r not in R.index])
print(R[['weekday_trips','bus_hours','peak_buses','avg_speed_mph','headway_am_min','headway_midday_min','riders_2026_09','change_1y_pct','riders_per_bus_hour','riders_per_trip']].describe().round(1).to_string())
print(R.sort_values('riders_per_bus_hour',ascending=False)[['name','riders_2026_09','change_1y_pct','riders_per_bus_hour','bus_hours','headway_am_min']].round(1).iloc[list(range(12))+list(range(-14,0))].to_string())
print('extremes 1y'); print(R.change_1y_pct.sort_values().round(1).dropna().iloc[list(range(8))+list(range(-10,0))].to_dict())
v=R.dropna(subset=['riders_2026_09']); print('system riders/hr',v.riders_2026_09.sum()/v.bus_hours.sum(), v.riders_2026_09.sum(), v.bus_hours.sum(), R.peak_buses.sum(), fleet(T))
R.to_pickle('R.pkl'); P.to_pickle('P.pkl')
