import pandas as pd,sys
def one(a):
    y,f=a; o=[]; H=[]; S=[]
    U=['QHr','ROUTE','DIRECTION','STOPCODE','STOPNAME','STOPSEQUENCE','Boardings','Alightings','Load','Capacity','Seats']
    d=pd.read_csv(f'busto/{y}_{f}.csv',usecols=U,dtype={'ROUTE':str,'STOPCODE':str,'QHr':str},encoding='utf-8-sig')
    t=d.QHr.str.split(':',expand=True).astype(int); d['q']=t[0]*4+t[1]//15; d['q']=d.q.where(d.q>=20,d.q+96)
    b=d.groupby('ROUTE').agg(boardings=('Boardings','sum'),alightings=('Alightings','sum'),stops=('STOPCODE','nunique'))
    hr=d.assign(h=d.q//4).groupby(['ROUTE','h']).Boardings.sum().unstack(fill_value=0)
    g=d.groupby(['ROUTE','DIRECTION','STOPSEQUENCE','STOPCODE','STOPNAME','q'])[['Load','Capacity','Seats','Boardings']].sum().reset_index().sort_values(['ROUTE','DIRECTION','STOPSEQUENCE','STOPCODE','q'])
    k=['ROUTE','DIRECTION','STOPSEQUENCE','STOPCODE']; w=g.copy(); w['h']=w.q//4
    hh=w.groupby(k+['STOPNAME','h'])[['Load','Capacity','Seats']].sum().reset_index(); hh=hh[hh.Capacity>0]; hh['vc']=hh.Load/hh.Capacity
    # rolling four quarter-hours, complete windows only
    full=g.set_index(k+['STOPNAME','q'])[['Load','Capacity','Seats']]
    P=full.unstack('q',fill_value=0); L=P['Load'].sort_index(axis=1); C=P['Capacity'].sort_index(axis=1); E=P['Seats'].sort_index(axis=1)
    r=lambda x:x.T.rolling(4).sum().T
    L4,C4,E4=r(L),r(C),r(E); V=(L4/C4.where(C4>0)); mx=V.max(axis=1); at=V.fillna(-1).idxmax(axis=1)
    m=pd.DataFrame({'vc':mx,'q':at,'load':[L4.at[i,c] for i,c in at.items()],'cap':[C4.at[i,c] for i,c in at.items()],'seats':[E4.at[i,c] for i,c in at.items()]}).reset_index()
    top=m.sort_values('vc',ascending=False).drop_duplicates('ROUTE').set_index('ROUTE')
    hh['seat_over']=(hh.Load>hh.Seats); s=hh.groupby('ROUTE').apply(lambda z:pd.Series({'load_sum':z.Load.sum(),'cap_sum':z.Capacity.sum(),'load_over85':z.Load[z.vc>=.85].sum(),'load_over_seats':z.Load[z.seat_over].sum()}))
    return b.join(top[['vc','q','load','cap','seats','DIRECTION','STOPNAME']]).join(s),hr
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    y=sys.argv[1]
    with ProcessPoolExecutor(2) as x: R=list(x.map(one,[(y,f) for f in 'ABCL']))
    A=pd.concat([r[0] for r in R]); H=pd.concat([r[1] for r in R]).fillna(0); A.to_pickle(f'dem{y}.pkl'); H.to_pickle(f'hr{y}.pkl')
    print(y,len(A),'boardings',round(A.boardings.sum()),'alight',round(A.alightings.sum())); print(A.sort_values('boardings',ascending=False).head(6).round(2).to_string()); print(A.sort_values('vc',ascending=False).head(8).round(2).to_string()); print(H.sum().round(0).astype(int).to_dict())
