import json,subprocess,os,concurrent.futures as cf
D=json.load(open('schtypes.json')); J=[]
for r,v in D.items():
    if r.startswith('N'): continue
    n=[t for t in v if t.endswith('Nt')]
    p=next((p for p in('MTNt','MFNt','TWThNt','TuNt','SMTNt','SMNt') if p in n),None)
    if p: J.append((r,p))
    elif n: print('night only on',r,n)
def g(j): 
    r,p=j;o=f'sch/{r}-{p}.pdf'; return os.path.exists(o) or subprocess.run(['curl','-s','-f','-m','25','-o',o,f'https://s3-eu-west-1.amazonaws.com/bus.data.tfl.gov.uk/schedules/Schedule_{r}-{p}.pdf']).returncode==0
with cf.ThreadPoolExecutor(8) as x: print(sum(x.map(g,J)),len(J))
