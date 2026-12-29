# Contract prices read in the linked articles on 29 December 2026. Per-bus figures are total divided by number of buses.
la,kc,so,it=337.7/220,111/89,8.75/7,223.6/190
assert round(la,2)==1.53 and round(kc,2)==1.25 and round(so,2)==1.25 and round(it,2)==1.18
day=198*1.3
LA='https://www.sustainable-bus.com/news/la-metro-enc-order-220-electric-buses/'; KC='https://www.metro-magazine.com/news/king-county-metro-adding-89-gillig-battery-electric-buses'
SO='https://patch.com/california/petaluma/sonoma-county-approves-purchase-7-more-zero-emission-buses'; IT='https://www.electrive.com/2025/07/04/italy-launches-e650-million-tender-for-600-electric-buses'
body=f'''<p>In recent American contracts a new electric city bus costs between {kc:.2f} and {la:.2f} million dollars. In a national tender in Italy the budget works out at about {it:.2f} million euros for a 12-metre bus. Those prices are for the bus. Chargers and the power connection usually come on top.</p>
<h2>What have cities actually paid?</h2>
{tab(['Who','What','Price for each bus'],[[f'<a href="{LA}">Los Angeles Metro</a>, 2026','220 buses of 40 feet (12 metres), $337.7 million with taxes and delivery',f'${la:.2f} million'],[f'<a href="{KC}">King County Metro</a>, Seattle area, 2024','First order of 89 buses, $111 million',f'${kc:.2f} million'],[f'<a href="{SO}">Sonoma County</a>, California, 2024','7 buses, $8.75 million',f'${so:.2f} million'],[f'<a href="{IT}">Consip</a>, Italy, 2025','Budget for 190 city buses of 12 metres, €223.6 million',f'€{it:.2f} million']])}
<p>I divided the total by the number of buses. The Italian figure is the most the buyer was ready to pay when the tender opened, so the final price may be lower.</p>
<h2>Is that the price everywhere?</h2>
<p>No. These are all from the United States and Italy, because those are the contracts I could open and check. Prices can be very different elsewhere. A large order, a smaller battery or a different maker changes the figure a lot, so use these as a starting point and not as a quote.</p>
<h2>What else do you have to pay for?</h2>
<ul><li>Chargers at the depot, and sometimes at the end of the route.</li><li>A bigger connection to the electricity grid. This can also take a long time to arrange.</li><li>A replacement battery, if the bus will be used longer than the battery lasts.</li><li>Training and tools for the workshop.</li><li>Extra buses, if the range is too short for your longest days.</li></ul>
<p>The last one is easy to miss. In Bogotá I found that about half of the daily bus duties could not be done on one charge if the real range was 200 km. I explain that in <a href="{S}articles/electric-bus-range/">how far an electric bus can go on one charge</a>.</p>
<h2>How much does it cost to charge an electric bus?</h2>
<p>You can work it out from three numbers: how far the bus goes, how much energy it needs for each kilometre, and what you pay for electricity.</p>
<p>A bus that covers 198 km in a day and uses 1.3 kWh for each kilometre needs about {day:.0f} kWh. If electricity costs 10 cents for each kWh, that is about ${day*.10:.0f} a day. At 20 cents it is about ${day*.20:.0f}. A little more is lost during charging.</p>
<h2>Is an electric bus cheaper than a diesel bus?</h2>
<p>It costs more to buy. It usually costs less to run, because electricity tends to be cheaper than diesel for the same distance and there are fewer parts to service. Whether that pays back the difference depends on your fuel price, your electricity price and how many kilometres each bus does. A bus that sits in the depot half the day will take much longer to pay back.</p>
<h2>What should you check before comparing two prices?</h2>
<ul><li>Does the price include taxes and delivery?</li><li>Does it include chargers?</li><li>How big is the battery, and how long is it under warranty?</li><li>Is maintenance part of the deal?</li></ul>
<p>Two offers can look far apart only because one of them includes these things.</p>
<h2>How the figures were worked out</h2>
<p>The prices come from the articles linked in the table, which I read on 29 December 2026. The charging example uses the typical daily distance from my <a href="{S}transmilenio-gtfs-analysis/output/ebus/">study of 2,306 bus duties in Bogotá</a>. You can try your own numbers in the <a href="{S}tools/electric-bus-range-calculator/">range calculator</a> and the <a href="{S}tools/bus-fleet-size-calculator/">fleet size calculator</a>.</p>'''
post('electric-bus-cost','How much does an electric bus cost?','Recent contracts put a new electric city bus at 1.25 to 1.53 million dollars in the United States. What the price leaves out, and the cost of charging.','$1.25 to $1.53 million','for one new electric city bus in three recent American contracts',body,['electric bus cost','electric bus price','electric bus charging cost','electric bus vs diesel'],[('Los Angeles, 2026',la,f'${la:.2f} million'),('King County',kc,f'${kc:.2f} million'),('Sonoma County',so,f'${so:.2f} million')])
