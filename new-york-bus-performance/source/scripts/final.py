# Uses the average of the last four quarterly surveys, adds a range and the October 2019 rank.
import pandas as pd,json
L=lambda f:pd.DataFrame(json.load(open(f))); R=pd.read_pickle('R.pkl')
e=L('evall.json');e['route_id']=e.route_id.replace({'Q6':'Q06','Q7':'Q07','Q8':'Q08','Q9':'Q09'});e['v']=e.fare_evasion.astype(float)
E=e[e.quarter>='2025-Q4'].groupby(['route_id','quarter']).v.mean().unstack();assert list(E.columns)==['2025-Q4','2026-Q1','2026-Q2','2026-Q3']
R['evade']=E.mean(axis=1).where(E.notna().sum(axis=1)>=3).reindex(R.index);R['est']=R.paid/(1-R.evade);R['est_lo']=R.paid/(1-(R.evade-.05).clip(lower=0));R['est_hi']=R.paid/(1-(R.evade+.05).clip(upper=.95))
o=L('o19.json');o['v']=o.r.astype(float)/o.d.astype(float);o=o.set_index('bus_route').v;R['paid19']=o.reindex(R.index);R['rank19']=o.rank(ascending=False,method='min').reindex(R.index).where(R.paid19>0)
R.to_pickle('R.pkl')
