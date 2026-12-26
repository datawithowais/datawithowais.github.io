import pandas as pd,numpy as np,pickle
A=pd.read_pickle('dem2025.pkl');B=pd.read_pickle('dem2023.pkl');L=pd.read_pickle('rel.pkl').drop_duplicates('route').set_index('route');G=pd.read_pickle('geo.pkl')
S=pd.DataFrame(pickle.load(open('sched.pkl','rb'))); S=S[S.trips>0]; S['night']=S.daytype.str.endswith('Nt')&~S.route.str.startswith('N')
hw=lambda T,a,b:(b-a)*60/max(1,len([1 for x in T if a*60<=x[0]<b*60]))*2 if any(a*60<=x[0]<b*60 for x in T) else np.nan
day=S[~S.night].sort_values('daytype').drop_duplicates('route').set_index('route'); nt=S[S.night].drop_duplicates('route').set_index('route')
D=pd.DataFrame(index=A.index); D['riders_2025']=A.boardings; D['riders_2023']=B.boardings; D['change_pct']=(D.riders_2025/D.riders_2023-1)*100
D['trips']=day.trips.add(nt.trips,fill_value=0); D['bus_hours']=day.bus_hours.add(nt.bus_hours,fill_value=0); D['peak_vehicles']=day.vehicles; D['operator']=day.operator; D['schedule_date']=day.date
for n,a,b in(('am',7,9),('midday',10,14),('evening',19,22)): D['gap_'+n]=day.times.map(lambda T:hw(T,a,b))
km=G[G.run.isin([1,2])].groupby('route').km.mean(); D['km']=km
D['speed_kmh']=D.trips*D.km/D.bus_hours; D['riders_per_bus_hour']=D.riders_2025/D.bus_hours
D=D.join(L[['ewt','ewt_prev','ewt_std','ewt_n','ontime','ontime_prev','ontime_std','mileage','mileage_prev','mileage_n']])
D['busy_vc']=A.vc;D['busy_cap']=A['cap'];D['avg_load']=A.load_sum/A.cap_sum; D['cap_change']=(A.cap_sum/A.stops)/(B.cap_sum/B.stops)*100-100
D['night']=D.index.str.startswith('N'); D.to_pickle('M.pkl')
if __name__=='__main__':
    X=D[~D.night]; print(len(D),len(X),D.isna().sum().to_dict())
    print('tot',X.riders_2025.sum(),X.riders_2023.sum(),X.trips.sum(),X.bus_hours.sum(),X.riders_2025[X.bus_hours.notna()].sum()/X.bus_hours.sum(),'speed',(X.trips*X.km).sum()/X.bus_hours[X.km.notna()].sum(),'veh',X.peak_vehicles.sum())
    Y=X[(X.riders_2023>=1000)&X.change_pct.notna()]; print('n',len(Y),'fell',(Y.change_pct<0).sum(),Y.change_pct.describe().round(1).to_dict()); print('unmatched',X[X.riders_2023.isna()].riders_2025.round(0).to_dict()); print('gone',[ (r,round(v)) for r,v in B.boardings.items() if r not in A.index])
    c=['riders_2025','riders_2023','change_pct','cap_change','riders_per_bus_hour','speed_kmh','ewt','ewt_prev','mileage','busy_vc']
    print(Y[Y.riders_2023>10000].sort_values('change_pct')[c].head(14).round(1).to_string()); print(Y.sort_values('change_pct')[c].tail(12).round(1).to_string())
    print(X.sort_values('speed_kmh')[['speed_kmh','km','trips','riders_2025']].head(8).round(1),X.sort_values('speed_kmh')[['speed_kmh','km','trips']].tail(6).round(1)); print(X.riders_per_bus_hour.describe().round(1).to_dict())
    Q=Y[(Y.cap_change.abs()<8)]; print(len(Q),Y[['change_pct','cap_change','speed_kmh','ewt','ewt_prev','mileage','riders_2023','km','gap_midday']].corr(method='spearman').change_pct.round(2).to_dict()); print(Q[['change_pct','cap_change','speed_kmh','ewt','ewt_prev','mileage','riders_2023','km','gap_midday']].corr(method='spearman').change_pct.round(2).to_dict())
