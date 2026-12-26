import pypdf,glob,re,os,pandas as pd
from concurrent.futures import ProcessPoolExecutor
def one(p):
    r=os.path.basename(p)[len('performance-route-'):-4]
    try: t=pypdf.PdfReader(p).pages[0].extract_text()
    except Exception: return dict(route=r,kind='BROKEN')
    n=lambda s:[float(x) for x in re.findall(r'-?\d+\.\d+',s)]
    b=re.split(r'Period 7 8 9 10 11 12 13 1 2 3 4 5 6',t); o=dict(route=r,kind='')
    for s in b[1:]:
        L=s.split('\n'); cur=next((n(x.split('26/27',1)[1]) for x in L if x.startswith('P07 25/26')),[]); old=next((n(x.split('P06 25/26',1)[1]) for x in L if x.startswith('P07 24/25')),[]); st=next((n(x) for x in L if x.startswith('Minimum')),[])
        k='ewt' if 'EWT (mins) figures' in s else 'ontime' if 'On Time performance figures' in s else 'mileage' if 'Mileage Performance figures' in s else None
        if k is None or k in o: continue
        o[k]=sum(cur)/len(cur) if cur else None; o[k+'_prev']=sum(old)/len(old) if old else None; o[k+'_std']=st[-1] if st else None; o[k+'_n']=len(cur); o['kind']+=k+' '
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(6) as x: R=pd.DataFrame(x.map(one,glob.glob('pdf/*.pdf'),chunksize=10))
    R.to_pickle('rel.pkl'); print(len(R),R.kind.value_counts().to_dict()); print(R.describe().round(2).to_string()); print(list(R[~R.kind.str.contains('ewt|ontime')].route)[:60])
    print(R.route.duplicated().sum(), R.sort_values('ewt',ascending=False).head(12)[['route','ewt','ewt_prev','ewt_std','mileage']].to_string())
