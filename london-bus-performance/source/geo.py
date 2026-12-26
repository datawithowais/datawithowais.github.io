import pandas as pd,zipfile,re,math,io
q=pd.read_csv('geo/seq.csv',encoding='utf-8-sig',dtype={'Route':str}); z=zipfile.ZipFile('geo/g.zip'); o=[]
for n in z.namelist():
    if not n.endswith('.xml'): continue
    s=z.read(n).decode('utf-8','ignore')
    X=re.findall(r'aContract_Line_No="([^"]+)" aLBSL_Run_No="(\d+)" aSequence_No="(\d+)">.*?<Location_Easting>(\d+)</Location_Easting>\s*<Location_Northing>(\d+)<',s,re.S)
    d=pd.DataFrame(X,columns=['route','run','seq','e','n']).astype({'run':int,'seq':int,'e':float,'n':float}).sort_values(['route','run','seq'])
    for (r,k),g in d.groupby(['route','run']): o.append((r,k,(((g.e.diff()**2+g.n.diff()**2)**.5).sum())/1000,len(g)))
G=pd.DataFrame(o,columns=['route','run','km','pts']); G.to_pickle('geo.pkl'); print(len(G),G.route.nunique(),G.run.value_counts().head(6).to_dict()); print(G[G.route.isin(['1','14','100','SL8'])])
print(q[q.Route=='1'].groupby('Run').Sequence.count())
