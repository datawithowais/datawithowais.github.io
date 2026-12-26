"""Gate for one article, run after build.py draft. Usage: python3 _build/check.py <post.py> <words-file>
The words file lists words that must never appear, one per line. It stays outside this repository. Exit 0 = may publish."""
import sys,re,os,json,html,difflib,glob,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
S='https://datawithowais.github.io/';L=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),''); PV=os.path.join(tempfile.gettempdir(),'preview','');src=open(sys.argv[1],encoding='utf-8').read(); slug=re.search(r"post\(\s*'([a-z0-9-]+)'",src).group(1)
h=open(PV+f'articles/{slug}/index.html',encoding='utf-8').read(); bad=[]
body=re.search(r'<article.*?</article>',h,re.S).group(0); txt=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',body)))
title=html.unescape(re.search(r'<h1>(.*?)</h1>',body).group(1)); desc=html.unescape(re.search(r'name="description" content="([^"]*)"',h).group(1)); n=len(txt.split())
if not 300<=n<=1100: bad.append(f'{n} words, want 300 to 1100')
if len(title)>70: bad.append(f'title {len(title)} characters, max 70')
if not 70<=len(desc)<=165: bad.append(f'description {len(desc)} characters, want 70 to 165')
words=[w.strip().lower() for w in open(sys.argv[2],encoding='utf-8') if w.strip()] if len(sys.argv)>2 else []
if len(words)<5: bad.append('private words file missing')
for w in words+['\u2014','timetable','{e(','{s}','nan','delve','game-changer','unlock','seamless','leverage','landscape','crucial','revolutioni','shocking','you won’t believe']:
    if re.search(r'(?<![a-z])'+re.escape(w)+(r'(?![a-z])' if len(w)<5 else ''),(title+' '+desc+' '+txt).lower()): bad.append('contains: '+w)
if len(re.findall(r'\d',txt))<25: bad.append('too few figures')
if not re.search(r'<h2>How (this|these|the figures)',body): bad.append('no "How this was measured/counted" section')
if len(set(re.findall(r'href="'+S+r'([^"#]+)"',body)))<3: bad.append('fewer than 3 links to his own pages')
for m in re.findall(r'application/ld\+json">(.*?)</script>',h,re.S): json.loads(m)
if os.path.exists(L+f'articles/{slug}'): bad.append('slug already published')
for f in glob.glob(L+'articles/*/index.html'):
    t=html.unescape(re.search(r'<h1>(.*?)</h1>',open(f,encoding='utf-8').read()).group(1)); r=difflib.SequenceMatcher(None,t.lower(),title.lower()).ratio()
    if r>.72: bad.append(f'title too close to "{t}"')
U=[u for u in set(re.findall(r'href="(https?://[^"]+)"',body)) if f'/articles/{slug}/' not in u]
def ck(u):
    if u.startswith(S+'articles/') and os.path.exists(L+u[len(S):]+'index.html'): return u,'200'
    return u,subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0','-o',os.devnull,'-w','%{http_code}',u],capture_output=True,text=True).stdout
for u,c in ThreadPoolExecutor(8).map(ck,U):
    if c!='200' and u.startswith(S): bad.append(f'dead link {c} {u}')
    elif c!='200': print('check by hand',c,u)
if not os.path.exists(PV+f'articles/{slug}/cover.png'): bad.append('no cover')
print(title,'|',n,'words'); print('BLOCKED' if bad else 'PASS',*bad,sep='\n - '); sys.exit(bool(bad))
