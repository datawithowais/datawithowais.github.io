import csv,datetime
# Daily figures published by Malaysia's open data portal, data.gov.my, saved in _build/data (1 January 2019 to 30 November 2026)
R=[('bus_rkl','Rapid KL buses'),('rail_mrt_kajang','MRT Kajang Line'),('rail_lrt_kj','LRT Kelana Jaya Line'),('rail_lrt_ampang','LRT Ampang and Sri Petaling lines'),('rail_mrt_pjy','MRT Putrajaya Line'),('rail_monorail','KL Monorail'),('rail_lrt_shah_alam','LRT Shah Alam Line')]
D=[]
for x in csv.DictReader(open(ROOT+'_build/data/ridership_headline_2026-11-30.csv',encoding='utf-8')):
    d=datetime.date.fromisoformat(x['date']); D.append((d,{k:float(x[k] or 0) for k,_ in R}))
av=lambda S,k=None:sum((sum(v.values()) if k is None else v[k]) for _,v in S)/len(S)
Y=[z for z in D if z[0]>=datetime.date(2025,12,1)]; assert len(Y)==365
wk=[z for z in Y if z[0].weekday()<5]; we=[z for z in Y if z[0].weekday()>4]
N=[z for z in D if z[0].year==2026 and z[0].month==11]
JN=lambda y:[z for z in D if z[0].year==y and z[0].month<12]
rail=lambda S:av(S)-av(S,'bus_rkl')
k=lambda v:f'{round(v,-3):,.0f}'
top=max(D,key=lambda z:sum(z[1].values())); T=sum(top[1].values()); assert top[0]==datetime.date(2025,12,31)
rows=sorted([(n,av(N,c)) for c,n in R],key=lambda t:-t[1])
yr=[(str(y),av(JN(y))) for y in range(2022,2027)]
body=f'''<p>Rapid KL carried an average of {av(Y)/1e6:.2f} million passengers a day in the year to 30 November 2026. That counts its buses, the LRT, the MRT and the monorail together. On weekdays it was {av(wk)/1e6:.2f} million, and at weekends {k(av(we))}.</p>
{tab(['Service','Passengers a day, November 2026'],[[e(n),k(v)] for n,v in rows])}
<p>The MRT Kajang Line is the busiest rail line, ahead of the LRT Kelana Jaya Line. Until the pandemic it was the other way round.</p>
<h2>Is Rapid KL ridership going up?</h2>
<p>Yes, every year since 2022, but more slowly now.</p>
{bars([(a,v,k(v)) for a,v in yr],'','Average passengers a day on Rapid KL, January to November',hl=('2026',))}
<p>From 2025 to 2026 the average rose {av(JN(2026))/av(JN(2025))-1:.1%}. The growth came from the trains. Bus passengers hardly moved: {k(av(JN(2025),'bus_rkl'))} a day in 2025 and {k(av(JN(2026),'bus_rkl'))} in 2026.</p>
<h2>Is it back to where it was before the pandemic?</h2>
<p>For the trains as a whole, yes. They carried {k(rail(JN(2019)))} passengers a day in the first eleven months of 2019 and {k(rail(JN(2026)))} in the same months of 2026. Part of that is the MRT Putrajaya Line, which was not open in 2019.</p>
<p>The Kelana Jaya Line has not got there yet. It is at {k(av(JN(2026),'rail_lrt_kj'))} a day, against {k(av(JN(2019),'rail_lrt_kj'))} in 2019. The file has no Rapid KL bus figures before 2022, so I can't make the same comparison for buses.</p>
<h2>What was the busiest day?</h2>
<p>New Year's Eve 2025, with {T/1e6:.2f} million passengers. {k(T-top[1]['bus_rkl'])} of them were on the trains.</p>
<h2>How many people use the new Shah Alam Line?</h2>
<p>About {k(av(N,'rail_lrt_shah_alam'))} a day in November 2026. It opened at the end of June, and July was much higher, at {k(av([z for z in D if z[0].year==2026 and z[0].month==7],'rail_lrt_shah_alam'))} a day. Since September it has stayed close to 30,000.</p>
<h2>How these numbers are counted</h2>
<p>They come from the <a href="https://data.gov.my/data-catalogue/ridership_headline">daily ridership file</a> on Malaysia's open data portal, published under CC BY 4.0. I added the seven services together, and I use the word passengers for trips. The portal counts trips, not people, so someone who rides to work and back is counted twice. The averages include public holidays. The file ran to 30 November 2026 when I used it.</p>
<p>The Sunway BRT is in a separate file. I cleaned that one and you can <a href="{S}brt-ridership-data/">download it here</a>. There is also a <a href="{S}cities/kuala-lumpur/">map of the rail lines with every station</a>, and a page on <a href="{S}articles/what-ridership-numbers-count/">why ridership figures often disagree</a>.</p>'''
post('rapid-kl-ridership','Rapid KL ridership: how many people use it each day?',f'Rapid KL carried {av(Y)/1e6:.2f} million passengers a day in the year to November 2026. Figures by line, by year and the busiest day, from official data.',f'{av(Y)/1e6:.2f} million','passengers a day on Rapid KL buses and trains, year to 30 November 2026',body,['Rapid KL ridership','LRT','MRT','monorail','Kuala Lumpur public transport'],[(n.replace(' and Sri Petaling lines',''),v,k(v)) for n,v in rows[:6]])
