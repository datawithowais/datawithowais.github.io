import csv
rd=lambda p:list(csv.DictReader(open(ROOT+p,encoding='utf-8')))
f=lambda v:float(v or 0); k=lambda v:f'{round(v,-2):,.0f}'
L=sorted([x for x in rd('london-bus-performance/data/route_performance.csv') if x['night_route']!='True'],key=lambda x:-f(x['weekday_riders_autumn_2025']))
N=sorted(rd('new-york-bus-performance/data/route_performance.csv'),key=lambda x:-f(x['paid_riders_2026_10']))
import collections
G=collections.defaultdict(dict)
for x in rd('chicago-bus-performance/data/monthly_weekday_riders.csv'): G[x['route']][x['month']]=f(x['average_weekday_riders'])
names={x['route']:x['name'].strip() for x in rd('chicago-bus-performance/data/route_performance.csv')}
C=sorted(((r,m['2026-09']) for r,m in G.items() if '2026-09' in m),key=lambda t:-t[1]); cd=dict(C)
nd={x['public_route_name']:f(x['paid_riders_2026_10']) for x in N}; est={x['public_route_name']:f(x['estimated_all_riders_2026_10']) for x in N}
assert L[0]['route']=='18' and N[0]['public_route_name']=='M15-SBS' and C[0][0]=='53'
ln={'18':'Euston to Sudbury','149':'London Bridge to Edmonton Green','29':'Trafalgar Square to Lordship Lane','5':'Romford to Canning Town','86':'Romford to Stratford'}
body=f'''<p>In London it is route 18, with about {k(f(L[0]['weekday_riders_autumn_2025']))} passengers on a weekday. In New York it is the M15 Select, with about {k(nd['M15-SBS'])} who pay. In Chicago it is route 53, Pulaski, with about {k(cd['53'])}.</p>
<p>Each of those answers can change with the way you count, so here is the detail.</p>
<h2>What is the busiest bus route in London?</h2>
{tab(['Route','Between','Passengers a weekday'],[[x['route'],ln[x['route']],k(f(x['weekday_riders_autumn_2025']))] for x in L[:5]])}
<p>Route 18 runs along the Harrow Road, from Euston to Sudbury. A bus comes about every five minutes in the middle of the day. These are figures for a typical weekday in autumn 2025, the latest that Transport for London has published for every route.</p>
<p>Busiest is not the same as fullest. The most crowded hour in London is on the 117, which carries far fewer people. I wrote about that <a href="{S}articles/fullest-london-buses-rush-hour/">here</a>.</p>
<h2>What is the busiest bus route in New York?</h2>
{tab(['Route','Between','Paying passengers a weekday'],[[e(x['public_route_name']),e(x['name']),k(f(x['paid_riders_2026_10']))] for x in N[:5]])}
<p>The M15 Select runs along First and Second Avenues in Manhattan. The local M15 follows it and carries another {k(nd['M15'])}, so the two together are at about {k(nd['M15']+nd['M15-SBS'])}.</p>
<p>These numbers only include people who pay. The transit authority's survey finds that nearly half of bus riders don't. If you add them, the Bx12 Select in the Bronx comes out level with the M15 Select, at about {k(est['Bx12-SBS'])} each. The <a href="{S}new-york-bus-performance/">New York page</a> has both figures for all 345 routes.</p>
<h2>What is the busiest bus route in Chicago?</h2>
{tab(['Route','Name','Passengers a weekday'],[[r,e(names[r]),k(v)] for r,v in C[:5]])}
<p>It is very close. The 53 was only about {k(cd['53']-cd['9'])} ahead of the 9, Ashland, in September 2026. If you take the first nine months of the year instead, the 9 comes out slightly ahead. Ashland also has an express, the X9. Put the 9 and the X9 together and that street carries about {k(cd['9']+cd['X9'])} people a day, more than Pulaski.</p>
<p>For most years up to 2021 the answer was the 79, on 79th Street. It has lost a lot of riders since then. The <a href="{S}chicago-bus-performance/">Chicago page</a> shows every route month by month.</p>
<h2>Which of the three cities has the busiest route?</h2>
<p>London's 18, on the published figures. Be careful with this one, because the three cities count differently. London and Chicago include people who don't pay, and New York doesn't.</p>
<h2>How these numbers were counted</h2>
<p>All of them are boardings on an average weekday. Someone who changes from one bus to another is counted twice. London is Transport for London's BUSTO data for autumn 2025. New York is the Metropolitan Transportation Authority's hourly ridership for October 2026. Chicago is the Chicago Transit Authority's daily boardings for September 2026. Powered by TfL Open Data.</p>
<p>You can look up any other route on the <a href="{S}london-bus-performance/">London page</a>, or get the raw files from <a href="{S}bus-ridership-by-route/">this list of open ridership data</a>.</p>'''
post('busiest-bus-routes','What is the busiest bus route in London, New York and Chicago?',"Route 18 in London, the M15 Select in New York and route 53 in Chicago. Weekday passengers for the top five in each city, from open data.",'Route 18','is the busiest bus route in London, with about 36,400 passengers on a weekday',body,['busiest bus route','London bus route 18','M15 Select','Chicago bus 53'],[('London, route 18',f(L[0]['weekday_riders_autumn_2025']),k(f(L[0]['weekday_riders_autumn_2025']))),('New York, M15 Select',nd['M15-SBS'],k(nd['M15-SBS'])),('Chicago, route 53',cd['53'],k(cd['53']))])
