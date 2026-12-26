import pandas as pd
d=pd.read_csv('../cta_bus_daily_by_route.csv',dtype={'route':str}); d['date']=pd.to_datetime(d.date.str[:10]); print(d.duplicated(['route','date']).sum(),'dups',d.rides.isna().sum(),'na',(d.rides<0).sum(),'neg')
dup=d[d.duplicated(['route','date'],keep=False)]; print(dup.head(4),'identical dup rows:',d.duplicated().sum())
d=d.drop_duplicates(); d['ym']=d.date.dt.strftime('%Y-%m')
w=d[d.daytype=='W'].groupby(['route','ym']).rides.agg(['mean','count']).reset_index()
print(d[d.date>='2026-08-20'].groupby('date').rides.sum().tail(12)); 
y=d.groupby(d.date.dt.year).rides.sum(); print(y.tail(12))
s=w[w.ym.isin(['2019-09','2024-09','2025-09','2026-09'])].pivot(index='route',columns='ym',values='mean').sort_values('2026-09',ascending=False); print(len(s.dropna(subset=['2026-09']))); print(s.head(12).round()); print(s.sum()); print(w[w.ym=='2026-09']['count'].value_counts())
d.to_pickle('rid.pkl')
