import subprocess,sys,json,time
H=['https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter']
def q(name,body):
    for k in range(4):
        r=subprocess.run(['curl','-s','-m','280','-A','TransitStudy/1.0 (public transport research)','-o',name,'-w','%{http_code}',H[k%2],'--data-urlencode','data='+body],capture_output=True,text=True).stdout
        try: n=len(json.load(open(name,encoding='utf-8'))['elements']); print(name,r,n,'elements'); return n
        except Exception as x: print(name,r,'retry'); time.sleep(12)
for m in sys.argv[1:]:
    q(f'osm_{m}.json',f'[out:json][timeout:250];relation["type"="route"]["route"="{m}"]->.r;.r out body;node(r.r);out body;')
