import csv
# Network totals for each quarter hour from 00:00, typical weekday, added up from TfL's BUSTO files (autumn 2025 and 2023).
# B = boardings. L = people on board as buses leave each stop, added across all stops.
B25=[13973,11244,8971,7218,6092,5025,4105,3673,3535,3375,3134,3015,3295,3577,3876,4131,4897,5112,6367,8652,13383,16904,21196,25566,33552,40868,49755,58363,74433,88664,105779,113373,113996,104595,93963,87732,88727,77583,72375,67444,66245,66529,66607,65493,66931,68047,69002,68843,72068,73812,75448,75299,77066,77830,78229,77226,80718,83500,86823,89024,98541,111017,116332,110330,109942,107075,106495,103151,107632,104075,100544,95704,96546,91001,84059,76932,72743,65368,57958,52100,51220,46979,42359,38533,37602,34703,31912,29897,31229,29524,26964,24540,24719,22219,18883,15938]
B23=[16195,13213,10659,8718,7303,5977,4868,4319,4242,3926,3533,3323,3422,3625,3947,4207,5112,5291,7819,9866,13902,18216,22739,27388,36446,43959,53345,62254,78427,93710,112688,124742,128313,116073,101493,93227,94332,82092,76600,71834,70402,70816,71490,70574,72312,73388,74119,73611,76460,79377,80904,80912,83283,83651,83873,81983,85105,87978,91560,94536,107496,124646,130190,122399,120667,116866,114884,109712,113193,108609,104939,99569,100201,94703,87425,79859,75666,68172,60426,54136,53230,48913,44030,40168,39341,36844,33966,31828,34106,32313,29678,27162,27571,25032,21582,18485]
L25=[192909,166217,139102,116509,102082,92842,83936,77530,73711,71683,68229,65683,66399,72027,76997,82794,91770,106015,111517,134875,183306,236802,281612,319966,385802,477420,570720,659353,781712,934232,1072589,1158494,1171702,1122721,1055588,971246,953995,895006,812707,734674,686326,683021,682907,670433,665396,681220,691600,691016,699050,727493,752767,760879,767486,787460,799761,794360,799120,837517,865474,880816,897350,977581,1067984,1121809,1129037,1129660,1115700,1098316,1091966,1112715,1101067,1072271,1041768,1027600,972829,897015,824052,767060,690201,615312,567805,551266,510133,464549,429802,414552,385068,357547,350099,356181,339170,312595,297005,290385,260442,222936]
L23=[208924,181593,152128,128939,114739,103618,93306,85420,81770,78736,74063,68811,67384,69108,72612,75979,84027,91434,112523,143453,188399,238045,287132,327590,401646,496937,587000,672665,797134,939748,1076610,1171759,1190609,1116015,1014915,922455,909486,857294,782612,714473,673084,669063,671040,662558,661955,678890,686686,683975,686059,718301,746756,751504,760132,782131,788476,779042,779554,818084,845265,861060,896918,1000643,1097587,1135733,1119664,1108983,1085178,1060365,1042550,1058806,1044987,1007246,973704,963751,909458,836868,772208,723016,658346,590469,550685,536357,494407,453168,423718,413128,387075,359319,355587,366080,349922,325006,311634,304261,276200,240712]
# Route counts from the same files: day routes with 1,000 or more daily boardings, busiest 60 minutes before noon
# (starting 04:00 to 11:00) against busiest 60 minutes starting 12:00 to 18:00, autumn 2025.
ROUTES,PM_MORE,PM_10,AM_10=521,292,141,80
# The clock hours must agree with the hourly file in this repository
_H={}
for x in csv.DictReader(open(ROOT+'london-bus-performance/data/riders_by_hour.csv',encoding='utf-8')):
    for h in range(24): _H[x['year'],h]=_H.get((x['year'],h),0)+float(x[f'h{h:02d}'])
for y,v in (('2025',B25),('2023',B23)):
    assert len(v)==96 and all(abs(sum(v[h*4:h*4+4])-_H[y,h])<100 for h in range(24))
def best(v,a,b,n=4):
    s=max(range(a*4,b*4+1),key=lambda i:sum(v[i:i+n])); return s,sum(v[s:s+n])
def clock(i):
    h,m=divmod(i*15,60); return f'{(h-1)%12+1}.{m:02d}{"am" if h<12 else "pm"}'
span=lambda s,n=4:f'{clock(s)} to {clock(s+n)}'
k=lambda v:f'{round(v,-3):,.0f}'
hr=lambda v,h:sum(v[h*4:h*4+4])
am,AMV=best(B25,4,11); pm,PMV=best(B25,12,18); am0,A0=best(B23,4,11); pm0,P0=best(B23,12,18)
_,LA=best(L25,4,11); _,LP=best(L25,12,18); _,LA0=best(L23,4,11); _,LP0=best(L23,12,18)
am3,A3=best(B25,4,9,12); pm3,P3=best(B25,12,16,12)
h8,h15=hr(B25,8),hr(B25,15); g_clock=h15/h8-1; g=PMV/AMV-1; g0=P0/A0-1; g_clock0=hr(B23,15)/hr(B23,8)-1; g3=P3/A3-1; gl=LP/LA-1; gl0=LP0/LA0-1
# The wording below depends on these
assert 0<g<0.05 and 0<g0<0.05 and g_clock>0.08 and g3>0.1 and abs(gl)<0.03 and abs(gl0)<0.03 and gl<0 and gl0<0
assert max(range(24),key=lambda h:hr(B25,h))==15
lab=lambda h:"11am to 12pm" if h==11 else f'{(h-1)%12+1} to {h%12+1}{"am" if h<11 else "pm"}'
chart=bars([(lab(h),hr(B25,h),k(hr(B25,h))) for h in range(6,20)],'','London bus boardings by clock hour, typical weekday, autumn 2025',note='The highlighted hours are 8 to 9am and 3 to 4pm.',hl=(lab(8),lab(15)))
table=tab(['Busiest 60 minutes','Autumn 2023','Autumn 2025'],[
 [f'Morning, boardings',f'{k(A0)} from {clock(am0)}',f'{k(AMV)} from {clock(am)}'],
 [f'Afternoon, boardings',f'{k(P0)} from {clock(pm0)}',f'{k(PMV)} from {clock(pm)}'],
 ['Afternoon against morning',f'{g0:+.1%}',f'{g:+.1%}'],
 ['The same, comparing 8 to 9am with 3 to 4pm',f'{g_clock0:+.1%}',f'{g_clock:+.1%}']])
TFL='https://crowding.data.tfl.gov.uk/'
body=f"""<p>Count London's bus boardings hour by hour and the busiest hour of a typical weekday starts at 3pm. In autumn 2025 it had {k(h15)} boardings. The hour from 8am had {k(h8)}. On that reading the afternoon is {g_clock:.0%} busier than the morning rush.</p>
<p>Most of that gap comes from where the hours are cut. The morning peak sits across 8am, so clock hours split it in two. Let the hour start on any quarter and the busiest morning hour is {span(am)}, with {k(AMV)} boardings. The busiest afternoon hour is {span(pm)}, with {k(PMV)}. The lead shrinks to {g:.1%}.</p>
{chart}
<h2>Two peaks of nearly the same height</h2>
<p>The same pattern held two years earlier. Both peaks were higher in 2023, and the afternoon led by a little.</p>
{table}
<p>Boardings count people getting on. A second measure is how many are on board as buses leave their stops, added up across the network. Here the morning comes out very slightly ahead: the busiest afternoon hour was {-gl:.1%} below the busiest morning hour in 2025, and {-gl0:.1%} below it in 2023.</p>
<p>So neither peak clearly wins. A fair summary is that London's buses have a second rush in mid-afternoon that is as large as the first.</p>
<h2>The afternoon stays busy for longer</h2>
<p>Widen the window to three hours and the difference is clear. The busiest three hours of the morning, {span(am3,12)}, had {k(A3)} boardings. The busiest three in the afternoon, {span(pm3,12)}, had {k(P3)}, which is {g3:.0%} more.</p>
<h2>It differs by route</h2>
<p>Of {ROUTES} day routes with at least 1,000 weekday boardings, {PM_MORE} had a larger afternoon hour than morning hour. On {PM_10} of them it was more than 10% larger. On {AM_10} routes the morning hour was more than 10% larger. A route's schedule has to follow its own pattern, and the network total can hide it. The <a href="{S}articles/fullest-london-buses-rush-hour/">fullest London routes at their busiest hour</a> are listed separately.</p>
<p>The data does not record age or the purpose of a trip, so it cannot show who makes up the afternoon peak. It also leaves out the routes numbered 600 to 699, which run only on school days. The afternoon figures here do not include anyone on them.</p>
<h2>How this was counted</h2>
<p>The source is <a href="{TFL}">Transport for London's BUSTO data</a>, which gives boardings and people on board at each stop for every quarter hour. It describes a typical weekday, Monday to Friday, in autumn, usually from November to December. The 2025 files were published in March 2026. Powered by TfL Open Data. The figures are estimates: card taps are scaled up with surveys to include people who do not tap, and the stop where each person gets off is inferred, so the on board figures are less certain than the boardings.</p>
<p>I added up every route in the files, night routes included. A boarding is one person getting on one bus, so a trip with a change counts twice. These are averages, and a particular day, such as a Friday, may look different. Some routes changed between 2023 and 2025, and a few are in only one of the two years.</p>
<p>Ridership for each route is in the {LN}. You can see where routes run on the <a href="{S}london-bus-map/">London bus map</a>, and compare years across cities in <a href="{S}articles/bus-ridership-2026/">bus ridership in 2026</a>.</p>"""
post('london-bus-busiest-time-of-day','When are London buses busiest? The afternoon matches the morning rush',
 f'London weekday bus boardings peak from {span(pm)}, only {g:.0%} above the morning high. Counting by clock hour makes the gap look much larger.',
 f'{g:.0%}',f'more boardings in the busiest afternoon hour ({span(pm)}) than in the busiest morning hour ({span(am)}) on London buses',body,
 ['London bus busiest time','London bus rush hour','bus demand by time of day'],
 [('8 to 9am',h8,k(h8)),('3 to 4pm',h15,k(h15)),(span(am),AMV,k(AMV)),(span(pm),PMV,k(PMV))])
