import sys;sys.path.insert(0,'.')
from ls import ls
import subprocess,concurrent.futures as cf,os,re,collections,urllib.parse as u,json
a=[k[0][len('schedules/Schedule_'):-4] for k in ls('bus.data.tfl.gov.uk','schedules/') if k[0].endswith('.pdf')]
D=collections.defaultdict(set)
for x in a: r,_,t=x.partition('-'); D[r].add(t)
json.dump({k:sorted(v) for k,v in D.items()},open('schtypes.json','w'))
print(len(D),collections.Counter(t for v in D.values() for t in v).most_common(45))
# ordinary Monday-Thursday first, then Monday-Friday
P=['MT','MF','MTSc','MFSc','MTNt','MFNt']; pick={}
for r,v in D.items():
    for p in P:
        if p in v: pick[r]=p;break
print(len(pick),'none:',[ (r,sorted(v)) for r,v in D.items() if r not in pick][:12])
def g(j):
    r,p=j;o=f'sch/{r}-{p}.pdf'
    return os.path.exists(o) or subprocess.run(['curl','-s','-f','-m','40','-o',o,'https://s3-eu-west-1.amazonaws.com/bus.data.tfl.gov.uk/schedules/'+u.quote(f'Schedule_{r}-{p}.pdf')]).returncode==0
with cf.ThreadPoolExecutor(6) as x: print(sum(x.map(g,pick.items())))
