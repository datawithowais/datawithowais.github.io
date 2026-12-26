import zipfile,datetime as dt,time,json
import pandas as pd, numpy as np
t0=time.time(); z=zipfile.ZipFile('../google_transit.zip'); R=lambda n,**k: pd.read_csv(z.open(n),dtype=str,**k)
routes=R('routes.txt'); cal=R('calendar.txt'); cd=R('calendar_dates.txt'); trips=R('trips.txt'); D='20270113'; wd='wednesday'
s=set(cal[(cal.start_date<=D)&(cal.end_date>=D)&(cal[wd]=='1')].service_id); x=cd[cd.date==D]; s|=set(x[x.exception_type=='1'].service_id); s-=set(x[x.exception_type=='2'].service_id)
bus=routes[routes.route_type=='3']; b=trips[trips.route_id.isin(bus.route_id)&trips.service_id.isin(s)].set_index('trip_id'); ids=set(b.index)
hdr=pd.read_csv(z.open('stop_times.txt'),nrows=2,dtype=str).columns.tolist(); print(hdr)
out=[]
for c in pd.read_csv(z.open('stop_times.txt'),dtype=str,usecols=['trip_id','arrival_time','departure_time','stop_sequence','shape_dist_traveled'],chunksize=2_000_000):
    c=c[c.trip_id.isin(ids)]
    if len(c): out.append(c)
st=pd.concat(out); st['seq']=st.stop_sequence.astype(int)
sec=lambda v: v.str.split(':').map(lambda a:int(a[0])*3600+int(a[1])*60+int(a[2]))
st=st.sort_values(['trip_id','seq']); f=st.groupby('trip_id').first(); l=st.groupby('trip_id').last()
T=b[['route_id','direction_id','direction','block_id']].copy(); T['s']=sec(f.departure_time); T['e']=sec(l.arrival_time); T['mi']=(l.shape_dist_traveled.astype(float)-f.shape_dist_traveled.astype(float))/5280
T.to_pickle('trips_wed.pkl'); print(len(T),T.isna().sum().sum(),T.describe(),round(time.time()-t0)); bus.to_pickle('bus.pkl')
