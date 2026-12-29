# Updated 29 December 2026 to answer the range question directly. Example figures follow the formula of tools/electric-bus-range-calculator.
def km(kwh,use,health=1,share=.8): return kwh*share*health/use
new,old=km(350,1.3),km(350,1.3,.8); assert round(new)==215 and round(old)==172
cell=lambda b,u:f'{km(b,u):.0f} km'
body=f'''<p>Take a bus with a 350 kWh battery. When it is new it can go about {new:.0f} km on one charge. When the battery has aged to 80% of its first capacity, the same bus manages about {old:.0f} km. A bigger or smaller battery moves those numbers up or down.</p>
<p>That is less than many brochures say, because it leaves a reserve in the battery and allows for normal city driving.</p>
<h2>How do you work out the range of an electric bus?</h2>
<p>Multiply the battery size by the share you can really use, then divide by the energy the bus needs for each kilometre. This table uses 80% of a new battery.</p>
{tab(['Battery','1.0 kWh per km (easy route)','1.3 kWh per km','1.6 kWh per km (hills, heat or heavy load)'],[[f'{b} kWh',cell(b,1.0),cell(b,1.3),cell(b,1.6)] for b in (250,350,450)])}
<p>These are worked examples, not test results. You can put in your own figures with the <a href="{S}tools/electric-bus-range-calculator/">range calculator</a>.</p>
<h2>What makes the range shorter?</h2>
<ul><li>Air conditioning in summer and heating in winter.</li><li>An older battery.</li><li>Hills and a full load of passengers.</li><li>Slow traffic, because the air conditioning keeps running while the bus hardly moves.</li></ul>
<h2>Is that enough for a full day of service?</h2>
<p>Sometimes. I tested it on a real schedule: 2,306 daily bus duties of TransMilenio, the bus rapid transit system in Bogotá. The typical bus there covers 198 km a day, including the empty trips to and from the depot.</p>
{bars([('300 km of real range',100,'100%'),('250 km of real range',94,'94%'),('200 km of real range',53,'53%')],'','Duties that can be done on one overnight charge',note='2,306 weekday duties, schedule of October 2026.',hl=('200 km of real range',))}
<p>With 250 km almost every bus gets through the day. With 200 km only about half do. The others need to charge during the day.</p>
<h2>What should you ask for when buying electric buses?</h2>
<ul><li>The range on a hot day, with the air conditioning on and a full load.</li><li>The range at the end of the battery's life, not only on delivery.</li><li>A test on your own longest routes. In Bogotá, 146 duties are longer than 250 km, and an average would hide them.</li></ul>
<h2>Don't forget the power supply</h2>
<p>If every bus in that fleet plugged in when it came back, 919 would be charging at once and drawing 138 megawatts. Charging them in turn through the night cuts that a lot. A bigger grid connection can take a long time to arrange, so ask about it early.</p>
<h2>How this was measured</h2>
<p>The duties are rebuilt from the public schedule, so the operator's own plans will differ. I didn't model hills or weather directly. I tested several ranges instead. The full test is in the <a href="{S}transmilenio-gtfs-analysis/output/ebus/">electric bus study</a>. There is also a page on <a href="{S}articles/what-is-brt/">what BRT is</a>.</p>'''
post('electric-bus-range','How far can an electric bus go on one charge?','A bus with a 350 kWh battery goes about 215 km on one charge when new and 172 km when the battery has aged. How to work it out, with a real test.','172 to 215 km','on one charge for a bus with a 350 kWh battery, old and new',body,['electric bus range','electric bus battery','how far can an electric bus go','electric bus charging'],[('New battery',215,'215 km'),('Battery at 80% health',172,'172 km')])
