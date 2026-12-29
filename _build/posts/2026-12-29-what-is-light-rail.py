# Speeds, spacing and train gaps: World Metro Atlas, output/all_cities_metrics.csv (schedules read December 2026)
A=S+'world-metro-atlas/'
body=f'''<p>Light rail is an electric railway with trains that are smaller than a metro's and can run almost anywhere: along a street, on its own track beside a road, on a bridge or in a tunnel. A tram that is kept apart from traffic for most of its route is usually called light rail.</p>
<p>The name is about how many people it carries, not how much the trains weigh.</p>
<h2>How fast is light rail?</h2>
<p>It depends on where the track is. These are the average speeds in three cities, with every stop included.</p>
{bars([('Seattle, Link',42.0,'42 km/h'),('Canberra',29.3,'29 km/h'),('Dublin, Luas',20.4,'20 km/h')],'','Average scheduled speed on a weekday, stops included')}
<p>In Dublin the Luas shares city streets for part of its route and has a stop about every 700 metres. In Seattle most of the line is in tunnels, on bridges or on its own track, and the stations are nearly 2 km apart. Both are called light rail, and one is twice as fast as the other.</p>
<h2>What is the difference between light rail and a tram?</h2>
<p>Often very little. A traditional tram shares the road with cars and stops every few hundred metres. Light rail has its own track for more of the way, stops less often and may use longer trains. There is no exact line between them, and some cities use both words for the same thing.</p>
<h2>What is the difference between light rail and a metro?</h2>
{tab(['','Light rail','Metro'],[['Track','May run in the street and cross roads','Fully separate, nothing crosses it'],['Trains','Shorter','Longer, with room for far more people'],['How often they come','Every 5 to 10 minutes is common in the rush hour. Dublin manages about every 2','About every 3 minutes on the best line of a typical system'],['Average speed','20 km/h in Dublin, 42 km/h in Seattle','About 32 km/h in the typical system']])}
<p>The metro figures are the middle values of 42 metro systems whose schedules I have read. What sets a metro apart is that nothing can get in its way. That lets it run long trains close together all day.</p>
<h2>Is a subway the same as a metro?</h2>
<p>Yes. New York says subway, Paris says metro, London says Underground. They all mean a city railway on fully separate track. It doesn't have to be underground. Much of Dubai's metro runs on bridges.</p>
<h2>And heavy rail?</h2>
<p>Heavy rail is the American term for metros and mainline trains, to set them apart from light rail. In most other countries people just say metro or train.</p>
<h2>When does a city choose light rail?</h2>
<p>Usually when a route has more people than buses can carry comfortably, but not enough for a metro. It costs less than a metro because most of it doesn't need tunnels. A bus rapid transit line can do a similar job. I explain that one in <a href="{S}articles/what-is-brt/">what is BRT</a>.</p>
<h2>How the figures were worked out</h2>
<p>The speeds and gaps between trains come from the schedules that operators publish as open data. I read them in December 2026 for my <a href="{A}">comparison of 55 systems</a>. Speed is distance divided by time from the first stop to the last. There are <a href="{S}cities/">maps of 290 cities</a> on this site if you want to see the lines, and a list of <a href="{S}articles/fastest-and-slowest-metros/">all 55 systems by speed</a>.</p>'''
post('what-is-light-rail','What is light rail, and how is it different from a metro?','Light rail is an electric city railway that can run in the street or on its own track. How it differs from a tram and a metro, with real speeds.','20 to 42 km/h','average speed of light rail in Dublin and in Seattle, with every stop included',body,['light rail','tram','metro','subway','light rail vs metro'],[('Seattle light rail',42.0,'42 km/h'),('Typical metro',31.6,'32 km/h'),('Canberra light rail',29.3,'29 km/h'),('Dublin light rail',20.4,'20 km/h')])
