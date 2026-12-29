# Speeds, gaps and station counts: brt-cities-gtfs-comparison, output/city_summary.csv (schedules read December 2026)
body=f'''<p>BRT stands for bus rapid transit. It is a bus line built to work like a metro. The buses have their own road or lanes, people wait at proper stations and pay before they board, and a bus comes every few minutes.</p>
<p>The first full system opened in Curitiba, Brazil, in 1974. Bogotá's TransMilenio, which opened in 2000, is one of the best known today.</p>
<h2>What makes a bus line a BRT?</h2>
<p>Most people look for these five things.</p>
<ul><li>Lanes that other traffic can't use.</li><li>Stations with a platform at the height of the bus floor, so nobody has to climb steps.</li><li>Tickets checked at the station, not by the driver.</li><li>Buses with several wide doors that all open at once.</li><li>Buses that come often enough that you don't need to look at a schedule.</li></ul>
<p>Many lines that are called BRT have only some of them. The lanes matter most. Without them the bus sits in the same traffic as everyone else.</p>
<h2>How fast is BRT?</h2>
{bars([('Brisbane, Metro bus',29.0,'29 km/h'),('Rio de Janeiro',27.6,'28 km/h'),('Bogotá',20.0,'20 km/h'),('New York, ordinary buses',13.0,'13 km/h')],'','Average speed on a weekday, stops included',note='The three BRT speeds come from schedules. New York is measured.',hl=('New York, ordinary buses',))}
<p>In all three cities the BRT is clearly faster than an ordinary New York bus. It is not as fast as most metros, which average about 32 km/h.</p>
<h2>How often do the buses come?</h2>
<p>On the busiest routes in the morning rush, every 4 minutes in Bogotá and every 5 in Brisbane. The stations are busier than that sounds, because many routes share them. At Ricaurte station in Bogotá, 376 buses leave in the busiest hour. That is about one every ten seconds.</p>
<h2>BRT, light rail or metro: what is the difference?</h2>
{tab(['','BRT','Light rail','Metro'],[['Runs on','Its own road or lanes','Rails, in the street or on its own track','Rails, fully separate'],['Typical average speed','20 to 29 km/h in the three cities above','20 to 42 km/h','About 32 km/h'],['Can it leave its track?','Yes, a bus can carry on along a normal road','No','No'],['Building it','Quickest and cheapest','In between','Slowest and most expensive']])}
<p>A metro can carry the most people. A BRT can be opened sooner, and one bus can serve several suburbs before it joins the main road. The weak point is the lane. If a city lets cars back in, the BRT becomes an ordinary bus.</p>
<h2>Is BRT the same as an express bus?</h2>
<p>No. An express bus just skips stops, and it can still get stuck in traffic. A BRT has its own space on the road.</p>
<h2>How the figures were worked out</h2>
<p>The BRT speeds and bus counts come from the schedules that Bogotá, Rio de Janeiro and Brisbane publish as open data. I read them in December 2026 and used the same method for each city. New York's speed is the transit authority's own figure for October 2026. The full comparison is in <a href="{S}brt-cities-gtfs-comparison/output/report.html">this report</a>.</p>
<p>You can also <a href="{S}brt-ridership-data/">download BRT ridership data</a>, or read <a href="{S}articles/what-is-light-rail/">what light rail is</a> and <a href="{S}articles/how-fast-do-city-buses-go/">how fast city buses go</a>.</p>'''
post('what-is-brt','What is BRT? Bus rapid transit explained with real figures','BRT means bus rapid transit: a bus line built to work like a metro. What makes one, how fast it is, and how it compares with light rail and metro.','Every 10 seconds','a bus leaves Ricaurte station in Bogotá in the busiest hour, 376 in all',body,['BRT','bus rapid transit','what is BRT','BRT vs light rail','BRT vs metro'],[('Brisbane BRT',29.0,'29 km/h'),('Rio de Janeiro BRT',27.6,'28 km/h'),('Bogotá BRT',20.0,'20 km/h'),('New York bus',13.0,'13 km/h')])
