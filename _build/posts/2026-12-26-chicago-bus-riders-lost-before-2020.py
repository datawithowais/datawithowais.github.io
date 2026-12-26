import csv
from collections import defaultdict
# Average weekday bus boardings, all routes, averaged over January to September
_m=defaultdict(float); _r=defaultdict(dict)
for x in csv.DictReader(open(ROOT+'chicago-bus-performance/data/monthly_weekday_riders.csv',encoding='utf-8')):
    y,mo=x['month'].split('-'); v=float(x['average_weekday_riders'])
    if mo<='09': _r[x['route']].setdefault(int(y),[]).append(v)
for x in csv.DictReader(open(ROOT+'chicago-bus-performance/data/network_weekday_riders.csv',encoding='utf-8')):  # every route, including those since withdrawn
    y,mo=x['month'].split('-')
    if mo<='09': _m[int(y),mo]=float(x['average_weekday_riders'])
W={y:sum(v for (a,_),v in _m.items() if a==y)/9 for y in range(2001,2027)}
# Published annual bus rides, millions: 2008 (RTAMS), 2019 and 2025 (CTA annual reports). 2025 under new and old counting.
A08,A19,A25,A25old=328.2,237.3,199.6,184.0
F=A25/A25old
lost=W[2008]-W[2019]; gap=W[2019]-W[2026]; gapold=W[2019]-W[2026]/F
assert lost>gapold>gap>0 and A08-A19>A19-A25old
k=lambda v:f'{round(v,-3):,.0f}'
def _n(a,b):
    p=[(sum(d[a])/9,sum(d[b])/9) for d in _r.values() if len(d.get(a,[]))==9 and len(d.get(b,[]))==9]
    return len(p),sum(q<p0 for p0,q in p)
n1,f1=_n(2008,2019); n2,f2=_n(2019,2026)
names={x['route']:x['name'] for x in csv.DictReader(open(ROOT+'chicago-bus-performance/data/route_performance.csv',encoding='utf-8'))}
av=lambda r,y:sum(_r[r][y])/9
both=[r for r in _r if len(_r[r].get(2008,[]))==9 and len(_r[r].get(2019,[]))==9]
top=sorted(both,key=lambda r:av(r,2008)-av(r,2019),reverse=True)[:5]
table=tab(['Route','Name','2008','2019','2026'],[[r,e(names[r].strip()),k(av(r,2008)),k(av(r,2019)),k(av(r,2026))] for r in top])
chart=bars([(str(y),W[y],k(W[y])) for y in (2001,2008,2012,2019,2021,2024,2026)],'','Average weekday bus boardings in Chicago, January to September',note='2026 is counted with a newer method that gives higher figures than the old one.',hl=('2026',))
body=f'''<p>Chicago's buses carried an average of {k(W[2019])} boardings on a weekday in the first nine months of 2019. In the same months of 2008 the figure was {k(W[2008])}. That is a fall of {k(lost)}, or {lost/W[2008]:.0%}, before the pandemic began.</p>
<p>In the same months of 2026 it was {k(W[2026])}. Compared with 2019, {k(gap)} weekday boardings are still missing. The earlier loss is the larger of the two.</p>
{chart}
<h2>Most of the fall came after 2012</h2>
<p>Ridership held up for several years after 2008. In 2012 it was still {k(W[2012])}. From there to 2019 it fell by {k(W[2012]-W[2019])}.</p>
<p>The loss was spread widely. Of {n1} routes that still run and have figures for all nine months of both 2008 and 2019, {f1} had fewer boardings in 2019. Comparing 2019 with 2026, the count is {f2} of {n2}.</p>
<p>Some routes were withdrawn in those years, and part of their riders moved to others. Among the routes that still run, these five lost the most weekday boardings from 2008 to 2019.</p>
{table}
<p>A route can lose riders because its path or its schedule changed, or because people moved to another route or to the train. These figures do not separate those reasons.</p>
<h2>A change in counting makes the gap look smaller</h2>
<p>The Chicago Transit Authority changed how it estimates ridership in 2026 and restated its figures from January 2025. For the whole of 2025, its bus total rose from {A25old} million under the old method to {A25} million under the new one, a difference of {F-1:.1%}.</p>
<p>The figures used here include the restatement. The years up to 2019 were not restated. If the same difference is removed from the weekday figure for 2026, the gap to 2019 is about {k(gapold)} instead of {k(gap)}. It is still smaller than the {k(lost)} lost from 2008 to 2019. This adjustment is a rough one, because it applies an annual, system-wide ratio to weekdays.</p>
<p>Published annual totals point the same way. Bus rides fell from <a href="https://rtams.org/media/resources/annual-system-ridership-figures">{A08} million in 2008</a> to <a href="https://www.transitchicago.com/assets/1/6/2019_Annual_Ridership_Report.pdf">{A19} million in 2019</a>, a loss of {A08-A19:.0f} million. The <a href="https://www.transitchicago.com/assets/1/6/2025_Annual_Ridership_Report.pdf">2025 total</a> was {A19-A25:.0f} million below 2019 on the new method, or {A19-A25old:.0f} million below on the old one.</p>
<h2>Why the starting year matters</h2>
<p>Recovery is usually measured against 2019. That is a fair test of what changed with the pandemic. It says less about how many people a bus network once carried, because 2019 was already the lowest year this series had seen since it began in 2001. Chicago's buses have been <a href="{S}articles/bus-ridership-2026/">gaining riders in 2026</a>, and a return to the 2019 level would still leave them well short of 2008.</p>
<h2>How this was counted</h2>
<p>The source is the daily bus boardings by route on the Chicago Data Portal, up to September 2026. The totals add up every route on each weekday, holidays left out, then average the days in each month and the nine months from January to September. They include routes that have since been withdrawn. Counting methods may also have changed in smaller ways over 25 years. A boarding is one person getting on one bus, so a trip with a transfer counts more than once.</p>
<p>Route figures and current schedule are in the {CH}. See also <a href="{S}articles/what-ridership-numbers-count/">why ridership numbers do not agree</a> and <a href="{S}articles/frequent-bus-routes/">how much of bus ridership is on frequent routes</a>.</p>'''
post('chicago-bus-riders-lost-before-2020','Chicago lost more bus riders before 2020 than it is still missing',
 f'Weekday bus boardings in Chicago fell by {k(lost)} from 2008 to 2019. The gap between 2019 and 2026 is smaller, even allowing for a new way of counting.',
 k(lost),'weekday bus boardings lost in Chicago between 2008 and 2019, before the pandemic',body,
 ['Chicago bus ridership','CTA ridership history','bus ridership recovery'],
 [('Lost, 2008 to 2019',lost,k(lost)),('Missing in 2026',gap,k(gap)),('Missing, old count',gapold,k(gapold))])
