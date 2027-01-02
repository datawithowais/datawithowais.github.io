# Trains moving at midday against the busiest hour: World Metro Atlas, output/cities/*/trains_in_service.csv and lines.csv.
# The atlas folder is looked for next to this repository.
import csv,statistics
W=os.path.join(os.path.dirname(os.path.dirname(ROOT)),'world-metro-atlas','output','')
rd=lambda p:list(csv.DictReader(open(W+p,encoding='utf-8')))
ALL=rd('all_cities_metrics.csv')
XMAS=['los-angeles','prague','toronto','toulouse','turin']   # weekday sample in Christmas week
SKIP=XMAS+['rome',     # weekday sample looks abnormal
           'dublin',   # weekday trips appear twice in the feed
           'dubai']    # weekday sample is 2 December 2025, a UAE public holiday
NAME={'san-francisco-bay-area':'San Francisco (BART)','tokyo-toei':'Tokyo (Toei lines)','jakarta-mrt':'Jakarta MRT','jakarta-lrt-jabodebek':'Jakarta LRT'}
D={}
for m in ALL:
    s=m['slug']
    if s in SKIP: continue
    t=rd(f'cities/{s}/trains_in_service.csv'); v=[int(r['weekday']) for r in t]
    assert len(v)==288 and t[132]['time']=='11:00' and t[168]['time']=='14:00'
    pk=max(sum(v[i:i+12])/12 for i in range(277)); mid=sum(v[132:168])/36
    wide=sum(v[120:180])/60   # 10am to 3pm, as a check
    D[s]=dict(name=NAME.get(s,m['city']),pk=pk,mid=mid,r=mid/pk,wide=wide/pk)
R=sorted(D.values(),key=lambda x:x['r']); N=len(R); med=statistics.median(x['r'] for x in R); medw=statistics.median(x['wide'] for x in R)
low=sum(x['r']<0.6 for x in R); high=sum(x['r']>0.9 for x in R)
pc=lambda x:f'{x*100:.0f}%'; g=lambda s:D[s]
def line(s,l):
    x=next(r for r in rd(f'cities/{s}/lines.csv') if r['line']==l)
    return int(x['peak_trains_per_hour']),float(x['midday_trains_per_hour'])
MG,MO,J,P14,U2=line('montreal','1'),line('montreal','2'),line('jakarta-mrt','M1'),line('paris','14'),line('berlin','U2')
BY=line('san-francisco-bay-area','Yellow')
gap=lambda n:f'{60/n:.1f}'.removesuffix('.0')
# The wording below depends on these
assert N==47 and len(ALL)==55 and 0.68<med<0.72 and abs(medw-med)<0.03 and R[-1]['name']=='San Francisco (BART)' and R[0]['name']=='Jakarta MRT'
assert MG==MO==(21,10.0) and J==(12,6.0) and BY==(6,6.0) and g('san-francisco-bay-area')['r']>0.98 and all(x['r']<=1 for x in R)
pick=['san-francisco-bay-area','berlin','new-york',None,'paris','montreal','jakarta-mrt']
rows=[('Typical of 47',med*100,pc(med)) if s is None else (g(s)['name'],g(s)['r']*100,pc(g(s)['r'])) for s in pick]
chart=bars(rows,'','Trains moving at midday as a share of the busiest hour, weekday',mx=100,note='Selected systems. Midday is 11am to 2pm.',hl=('Typical of 47',))
table=tab(['City','Busiest hour','Midday','Midday share'],[[x['name'],f"{x['pk']:.0f}",f"{x['mid']:.0f}",pc(x['r'])] for x in R])
body=f"""<p>Yes, in most cases. The typical system has {pc(med)} as many trains moving between 11am and 2pm as it has in its busiest hour of a weekday. That is the middle value of {N} metro and urban rail systems: half keep more than this, and half keep less.</p>
<p>The range is wide. The {g('jakarta-mrt')['name']} line and Canberra's light rail drop to half. BART in the San Francisco Bay Area runs almost the same number of trains at midday as at its busiest.</p>
{chart}
<h2>Where service drops most</h2>
<p>{low} systems keep less than 60% of their trains at midday. Montreal has {g('montreal')['pk']:.0f} trains moving in its busiest hour and {g('montreal')['mid']:.0f} at midday. Paris goes from {g('paris')['pk']:.0f} to {g('paris')['mid']:.0f}.</p>
<p>A passenger sees this as a longer wait. On Montreal's Green and Orange lines, {MO[0]} trains an hour in one direction become {MO[1]:.0f}, so the gap grows from about {gap(MO[0])} minutes to {gap(MO[1])}. On Jakarta's MRT, {J[0]} an hour become {J[1]:.0f}, or a train every {gap(J[1])} minutes where there was one every {gap(J[0])}.</p>
<p>A large drop can still leave good service. Paris Line 14 falls from {P14[0]} trains an hour to {P14[1]:.0f}, which is still one about every {gap(P14[1])} minutes. It is among the <a href="{S}articles/most-frequent-metro-lines/">most frequent metro lines</a> in this comparison at its peak.</p>
<h2>Where midday looks like rush hour</h2>
<p>{high} systems keep more than 90%. Berlin's U-Bahn has {g('berlin')['mid']:.0f} trains moving at midday against {g('berlin')['pk']:.0f} in its busiest hour. Its U2 line goes from {U2[0]} trains an hour to {U2[1]:.0f}. BART's Yellow line runs {BY[0]} an hour at both times.</p>
<p>A high share can come from a strong midday service or from a modest peak. BART's Yellow line has a train every {gap(BY[0])} minutes in both periods. The share says how level the day is, and says little about how often trains come.</p>
<h2>What this means for planning</h2>
<p>A metro needs enough trains and staff for its busiest hour. A low midday share means some of that capacity is not in use for part of the day. Whether adding midday trains is worth the cost depends on how full the trains are, which schedules do not show. Riders also travel at different hours in different cities. In London, for example, <a href="{S}articles/london-bus-busiest-time-of-day/">bus boardings peak in mid-afternoon as high as in the morning</a>.</p>
<h2>All {N} systems</h2>
<p>The figures are average numbers of trains moving. Shares are worked out before rounding.</p>
{table}
<h2>How this was counted</h2>
<p>I used the schedules that operators publish as open data, read with one method for my <a href="{AT}">World Metro Atlas</a>. For one sample weekday, the number of trains between their first departure and their final arrival was counted every five minutes. Trains waiting at a terminal or in a depot are not counted. The busiest hour is the 60 minutes with the highest average, at whatever time of day it falls. Midday is the average from 11am to 2pm. Using 10am to 3pm instead gives a typical share of {pc(medw)}.</p>
<p>These are planned trains. The data shows nothing about train length, crowding or what ran on the day. Most sample days are between December 2026 and January 2027; Cairo's is from September 2025 and Madrid's from April 2026. January dates in Australia and New Zealand fall in the summer holiday season. Cairo's feed covers Lines 1 and 2 only.</p>
<p>Of the {len(ALL)} systems in the atlas, {len(ALL)-N} are left out. The samples for Los Angeles, Prague, Toronto, Toulouse and Turin fall in Christmas week. Dubai's falls on 2 December 2025, which was a <a href="https://mohre.gov.ae/en/media-center/news/17/11/2025/54th-eid-al-etihad-1-and-2-december-2025-declared-as-official-holiday-for-the-private-sector">public holiday in the UAE</a>. Rome's weekday sample looks unusual, and Dublin's trips appear twice in its feed.</p>
<p>For other days and hours, see <a href="{S}articles/sunday-metro-service/">which metros cut the most trains on Sunday</a> and <a href="{S}articles/metro-first-last-train-times/">first and last train times</a>.</p>"""
post('metro-trains-at-midday','Do metros run fewer trains at midday? Figures for 47 systems',
 f'The typical metro has {pc(med)} of its busiest-hour trains running at midday. Figures for {N} systems, from half on Jakarta’s MRT and in Canberra to nearly all on BART.',
 pc(med),f'of the busiest-hour trains are still running at midday in the typical system of {N}',body,
 ['metro off peak frequency','midday metro service','rush hour trains','metro frequency by time of day'],rows)
