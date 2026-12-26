"""Build one article.
  python3 _build/build.py draft   _build/posts/YYYY-MM-DD-slug.py   -> preview in /tmp-like folder, site untouched
  python3 _build/build.py publish _build/posts/YYYY-MM-DD-slug.py   -> writes the page and updates every list
A post file holds one call:
  post(slug, title, description, big_number, big_number_text, body_html, [keywords], [(label, value, 'shown'), ...])
Helpers inside a post file: S (site address), NY, CH, LN, AT, bars(), tab(), e(), ROOT (repo folder).
"""
import sys,os,json,datetime,tempfile,re
from email.utils import format_datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import *
mode,src=sys.argv[1],sys.argv[2]; ROOT=lib.R; NEWP=[]
def post(slug,title,desc,num,numt,body,kw,img): NEWP.append(dict(slug=slug,title=title,desc=desc,num=num,numt=numt,body=body,kw=kw,img=img))
exec(compile(open(src,encoding='utf-8').read(),src,'exec')); assert len(NEWP)==1,'one post() call per file'
a=NEWP[0]; now=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0); iso=now.strftime('%Y-%m-%dT%H:%M:%SZ')
M=json.load(open(ROOT+'_build/articles.json',encoding='utf-8')); old=[m for m in M if m['slug']!=a['slug']]
if mode=='publish' and len(old)!=len(M): sys.exit('slug already published')
mod=iso
if mode=='update':  # correct a published article: keeps its date and place in the lists
    was=next(m for m in M if m['slug']==a['slug']); iso=was['t']; now=datetime.datetime.strptime(iso,'%Y-%m-%dT%H:%M:%SZ')
OUTD=ROOT if mode in('publish','update') else os.path.join(tempfile.gettempdir(),'preview','')
lib.R=lib.OUT=OUTD; u='articles/'+a['slug']+'/'; im=S+u+'cover.png'; nx=old[:2]
b=f'''<article class="art"><h1>{e(a['title'])}</h1><p class="by">By <a href="{S}about/">Muhammad Owais</a>, <time datetime="{iso}">{now.day} {now:%B %Y}</time></p>
<div class="key"><b>{e(a['num'])}</b><span>{e(a['numt'])}</span></div>
{a['body']}
<div class="about"><p><b>Muhammad Owais</b> is a data scientist who studies public transport. He has worked in bus rapid transit and bus operations since 2015.</p><p>Read next: <a href="{S}articles/{nx[0]['slug']}/">{e(nx[0]['title'])}</a>, or <a href="{S}articles/{nx[1]['slug']}/">{e(nx[1]['title'])}</a>.</p></div></article>'''
lib.page(u,a['title']+(' | Muhammad Owais' if len(a['title'])<=45 else ''),a['desc'],b,[{"@type":"NewsArticle","headline":a['title'],"description":a['desc'],"url":S+u,"mainEntityOfPage":S+u,"datePublished":iso,"dateModified":mod,"author":P,"publisher":{"@id":P["@id"]},"image":[im],"keywords":a['kw'],"isAccessibleForFree":True,"inLanguage":"en"}],a['title'])
f=OUTD+u+'index.html'; h=open(f,encoding='utf-8').read()
h=h.replace(f'<meta property="og:image" content="{S}muhammad-owais.jpg">',f'<meta property="og:image" content="{im}"><meta property="og:image:width" content="1600"><meta property="og:image:height" content="900"><meta property="article:published_time" content="{iso}"><meta name="twitter:card" content="summary_large_image">').replace('og:type" content="website"','og:type" content="article"')
open(f,'w',encoding='utf-8').write(h); lib.pic(a); print(f)
if mode not in('publish','update'): sys.exit()
me=dict(slug=a['slug'],title=a['title'],desc=a['desc'],t=iso); ALL=[me]+old if mode=='publish' else [me if m['slug']==a['slug'] else m for m in M]
json.dump(ALL,open(ROOT+'_build/articles.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
lib.page('articles/','Public transport data articles | Muhammad Owais','Short, sourced articles on bus ridership, speed, crowding, reliability and electric buses, each built on open data.',f'''<h1>Articles</h1><p class="lead">One question at a time about how public transport works, answered with open data. <a href="{S}feed.xml">Follow by RSS</a>.</p><ul class="list">{"".join(f'<li><h2><a href="{S}articles/{x["slug"]}/">{e(x["title"])}</a></h2><p>{e(x["desc"])}</p></li>' for x in ALL)}</ul>''',[{"@type":"CollectionPage","name":"Articles on public transport data","url":S+"articles/","author":{"@id":P["@id"]},"hasPart":[{"@type":"Article","headline":x['title'],"url":S+'articles/'+x['slug']+'/'} for x in ALL]}],'Articles')
rd=lambda n:open(ROOT+n,encoding='utf-8',newline='').read()
def wr(n,t): open(ROOT+n,'w',encoding='utf-8',newline='').write(t)
dt=lambda x:format_datetime(datetime.datetime.strptime(x['t'],'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc))
it=''.join(f'<item><title>{e(x["title"])}</title><link>{S}articles/{x["slug"]}/</link><guid>{S}articles/{x["slug"]}/</guid><pubDate>{dt(x)}</pubDate><description>{e(x["desc"])}</description><enclosure url="{S}articles/{x["slug"]}/cover.png" type="image/png" length="{os.path.getsize(ROOT+"articles/"+x["slug"]+"/cover.png")}"/></item>' for x in ALL[:40])
wr('feed.xml',f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Muhammad Owais: public transport data</title><link>{S}</link><description>Articles on bus ridership, speed, crowding and electric buses, built on open data.</description><language>en</language><atom:link href="{S}feed.xml" rel="self" type="application/rss+xml"/><lastBuildDate>{dt(ALL[0])}</lastBuildDate>{it}</channel></rss>')
h=rd('index.html'); i=h.index('<div class="arts">',h.index('id="articles"')); j=h.index('</section>',i)
wr('index.html',h[:i]+'<div class="arts">\n'+''.join(f'      <a href="articles/{x["slug"]}/"><h3>{e(x["title"])}</h3><p>{e(x["desc"])}</p></a>\n' for x in ALL[:6])+f'    </div>\n    <p style="margin-top:22px"><a href="articles/">All {len(ALL)} articles</a></p>\n  </div>\n'+h[j:])
m=rd('sitemap.xml'); wr('sitemap.xml',m.replace('</urlset>',f'  <url><loc>{S}{u}</loc><lastmod>{iso[:10]}</lastmod></url>\n</urlset>') if S+u not in m else m)
l=re.sub(r'- \[[^\n]*?\]\('+re.escape(S+u)+r'\)[^\n]*\n','',rd('llms.txt').replace('\r\n','\n')); assert '## Articles\n' in l; wr('llms.txt',l.replace('## Articles\n',f'## Articles\n- [{a["title"]}]({S}{u}): {a["desc"]}\n',1)); print('published locally:',a['title'])
