import json,glob,os
M=[]
for g in glob.glob(ROOT+'cities/*/map.json'):
    j=json.load(open(g,encoding='utf-8')); M.append((len(j['S']),len(j['L']),os.path.basename(os.path.dirname(g))))
M.sort(reverse=True); assert M[0][2]=='seoul' and M[1][2]=='new-york' and len(M)==290
n={a[2]:a[0] for a in M}; nm=lambda s:s.replace('-',' ').title()
ctry=dict(seoul='South Korea',shenzhen='China',beijing='China',guangzhou='China',shanghai='China',chengdu='China',paris='France',tokyo='Japan',london='United Kingdom',berlin='Germany',chongqing='China',wuhan='China',delhi='India',hangzhou='China'); ctry['new-york']='United States'
T=M[:15]
body=f'''<p>Seoul, if you count every metro and light rail station in the urban area. I count {n['seoul']} on the map, on 18 lines. New York is second with {n['new-york']}.</p>
<p>If you only want one system under one name, the answer is the New York City Subway. Its own schedule file lists 475 stations. Seoul's total is spread over several operators.</p>
{tab(['City','Country','Stations','Lines'],[[f'<a href="{S}cities/{c}/">{nm(c)}</a>',ctry[c],a,b] for a,b,c in T if c in ctry])}
<p>Five of the top seven are in China, and most of those stations opened in the last twenty years.</p>
<h2>Why do other lists give a different answer?</h2>
<p>There are three usual reasons.</p>
<ul><li>Some lists count a station once for every line that stops there. Others count it once.</li><li>Some include trams, airport trains or suburban railways.</li><li>Some stop at the city boundary. Seoul's lines run well outside it, into places like Incheon and Suwon.</li></ul>
<p>So a number on its own doesn't mean much. Check what was counted before you compare two cities.</p>
<h2>Which city in Europe has the most metro stations?</h2>
<p>Paris, with {n['paris']} on my map, then London with {n['london']} and Berlin with {n['berlin']}. The three are close, and the order can change if you leave out trams or light rail.</p>
<h2>Which city in the Middle East has the most?</h2>
<p>Tehran, with {n['tehran']}, then Cairo with {n['cairo']}. In the Gulf it is Riyadh with {n['riyadh']}, whose whole network is new, followed by Dubai with {n['dubai']} and Doha with {n['doha']}.</p>
<h2>Do more stations mean a better metro?</h2>
<p>Not by themselves. Stations close together mean a shorter walk, but the train stops more often and the trip takes longer. Paris has a station roughly every 700 metres, and its trains average 26 km/h. In the San Francisco Bay Area the stations are about 4 km apart and the trains average 56 km/h. I compared 55 systems <a href="{S}articles/fastest-and-slowest-metros/">by speed</a> and <a href="{S}articles/most-frequent-metro-lines/">by how often the trains come</a>.</p>
<h2>How these stations were counted</h2>
<p>I counted stations on OpenStreetMap on 26 December 2026, for 290 cities. A station with one name and several lines is counted once. The totals cover the whole urban area and include light rail, so they can differ from the figure an operator publishes. A new station may be missing if nobody has added it to the map yet. Map data © OpenStreetMap contributors.</p>
<p>All <a href="{S}cities/">290 cities are here</a>, with a map and the name of every station.</p>'''
post('city-with-most-metro-stations','Which city has the most metro stations?',f"Seoul has the most metro stations of any city, {n['seoul']} on the map, ahead of New York and Shenzhen. The top cities, and why other lists disagree.",str(n['seoul']),'metro and light rail stations in the Seoul area, the most of 290 cities I counted',body,['most metro stations','Seoul metro','New York subway stations','largest metro'],[(nm(c),a,str(a)) for a,b,c in M[:6]])
