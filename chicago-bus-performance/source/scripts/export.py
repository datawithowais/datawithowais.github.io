# Writes the published CSV files and the JSON used by the page.
import pandas as pd,json
W=next((p for p in ('scripts/','./') if __import__('os').path.exists(p+'R.pkl')),'./')
R=pd.read_pickle(W+'R.pkl'); P=pd.read_pickle(W+'P.pkl'); T=pd.read_pickle(W+'trips_wed.pkl')
hi,lo=R.riders_per_bus_hour.quantile([.75,.25]).round(1)
def grp(r):
    c=r.change_1y_pct
    if pd.notna(c) and c<=-5: return 'Losing riders'
    if pd.notna(c) and c>=5 and r.riders_per_bus_hour>=hi: return 'Busy and growing'
    if r.riders_per_bus_hour<=lo: return 'Quiet for its service'
    return 'Steady'
R['group']=R.apply(grp,axis=1)
o=R.reset_index(); dec={'bus_hours':1,'bus_miles':1,'avg_speed_mph':1,'headway_am_min':1,'headway_midday_min':1,'headway_evening_min':1,'first_trip_h':2,'last_trip_h':2,'riders_2019_09':0,'riders_2025_09':0,'riders_2026_09':0,'change_1y_pct':1,'change_since_2019_pct':1,'riders_per_bus_hour':1,'riders_per_trip':1}
o=o.round(dec); o.to_csv('data/route_performance.csv',index=False)
M=P.loc[[r for r in R.index],[c for c in P.columns if c>='2001-01']].stack().dropna().round(0).astype(int).rename('average_weekday_riders').reset_index().rename(columns={'ym':'month'}); M.to_csv('data/monthly_weekday_riders.csv',index=False)
h=[]
for r,g in T.groupby('route_id'):
    for x in range(28):
        n=((g.s<x*3600+1800)&(g.e>x*3600+1800)).sum()
        if n: h.append((r,x,int(n)))
H=pd.DataFrame(h,columns=['route','hour','buses_in_service']); H.to_csv('data/buses_by_hour.csv',index=False)
mon=[c for c in P.columns if c>='2019-01']
js={'hi':float(hi),'lo':float(lo),'months':mon,'routes':[]}
for r in json.loads(o.to_json(orient='records')):
    r['m']=[None if pd.isna(v) else int(round(v)) for v in P.loc[r['route'],mon]]
    q=H[H.route==r['route']].set_index('hour').buses_in_service; r['h']=[int(q.get(i,0)) for i in range(28)]; js['routes'].append(r)
json.dump(js,open('src/data.json','w'),separators=(',',':'))
print(hi,lo,R.group.value_counts().to_dict(),len(M),len(H)); print(R.isna().sum()[lambda s:s>0])
for g in R.group.unique(): print(g, R[R.group==g].index.tolist()[:40])
