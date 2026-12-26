import zipfile,sys,pandas as pd,datetime as dt
f=sys.argv[1]; D='20261021'; z=zipfile.ZipFile(f+'.zip'); R=lambda n,**k: pd.read_csv(z.open(n),dtype=str,**k)
cal=R('calendar.txt'); s=set(cal[(cal.start_date<=D)&(cal.end_date>=D)&(cal.wednesday=='1')].service_id)
if 'calendar_dates.txt' in z.namelist():
    x=R('calendar_dates.txt'); x=x[x.date==D]; s|=set(x[x.exception_type=='1'].service_id); s-=set(x[x.exception_type=='2'].service_id)
r=R('routes.txt').set_index('route_id'); t=R('trips.txt'); t=t[t.service_id.isin(s)].set_index('trip_id')
o=[c[c.trip_id.isin(t.index)] for c in pd.read_csv(z.open('stop_times.txt'),dtype=str,usecols=['trip_id','arrival_time','departure_time','stop_sequence'],chunksize=1_000_000)]
st=pd.concat(o); st['q']=st.stop_sequence.astype(int); st=st.sort_values(['trip_id','q'])
sec=lambda v:v.str.split(':').map(lambda a:int(a[0])*3600+int(a[1])*60+int(a[2]))
a=st.groupby('trip_id').first(); b=st.groupby('trip_id').last(); T=t[['route_id','direction_id']].copy(); T['s']=sec(a.departure_time); T['e']=sec(b.arrival_time); T['feed']=f
T['route']=T.route_id.map(r.route_short_name.fillna(pd.Series(r.index,index=r.index))); T['name']=T.route_id.map(r.route_long_name); T.to_pickle(f+'.pkl'); print(f,len(s),'services',len(T),'trips',T.route.nunique(),'routes',sorted(s)[:4],round((T.e-T.s).sum()/3600))
