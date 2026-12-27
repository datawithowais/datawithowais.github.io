# Topics for the daily article (tick with the date when published, add new ones at the end)

Pick the one with the clearest real finding. Vary city and subject from day to day. Drop a topic if the data shows nothing interesting.

## Read first: what the data files leave out
- Chicago `monthly_weekday_riders.csv` holds only the 124 routes running today. For city totals use `network_weekday_riders.csv`, which has every route. Routes withdrawn since 2001 are missing from the route file.
- Chicago changed its rider count from January 2025. It raised the 2025 bus total by 8.5%. Comparisons across that date mix two methods: say so, or avoid them. September 2025 against September 2026 is fine.
- Chicago's count includes riders recorded as not paying. New York's does not.
- Before calling a sum of routes a city total, check it against a published total.

## London (london-bus-performance/data/)
- [ ] London routes where riders wait longest beyond the plan (extra_wait_min against its standard)
- [ ] The London routes that gained riders, and why some gains are only route changes
- [ ] London's Superloop express routes compared (no 2023 figure for SL1 to SL5 and SL10)
- [ ] London night buses: which carry the most people
- [x] When London travels by bus: the day hour by hour (riders_by_hour.csv) (2026-12-27)
- [ ] London routes that most often leave late (on_time_pct, low frequency routes)
## New York (new-york-bus-performance/data/)
- [ ] New York bus routes that became faster since 2019
- [ ] The Bronx bus routes that are busier than the figures show
- [ ] New York routes where buses bunch most (even spacing)
- [ ] New York express buses: how fast are they
## Chicago (chicago-bus-performance/data/)
- [ ] Chicago bus routes gaining riders fastest
- [x] Chicago bus ridership over 25 years: what never came back (2026-12-26)
- [ ] Chicago's quietest bus routes for the service they get
## Bus rapid transit (brt-ridership-data/data/, and https://github.com/datawithowais/brt-cities-gtfs-comparison folder output/)
- [ ] Where people travel on the Sunway BRT: the busiest station pairs
- [ ] Rio's all-night BRT routes
- [ ] How far apart are BRT stations in Bogota, Rio and Brisbane
- [ ] How many buses does TransMilenio need at the peak and at midday
## Metro (https://github.com/datawithowais/world-metro-atlas folder output/, one folder per city with lines.csv and hourly files)
- [ ] Which Paris metro line comes most often
- [ ] New York subway lines ranked by trains per hour
- [ ] Madrid metro: first and last trains line by line
- [ ] Berlin U-Bahn: why midday feels like rush hour
- [ ] Vancouver SkyTrain against Toronto subway
- [ ] Metros with the longest gap between stations
- [ ] Saturday metro service compared
- [ ] Barcelona, Lisbon or Milan line by line
- [ ] Dubai Metro and the city's buses (https://github.com/datawithowais/dubai-transit-gtfs-analysis)
## Ideas added later
- [ ] Chicago route 79 and other big routes: ridership since 2001, month by month
- [ ] Chicago: which few bus routes carry more people than in 2008 (check route changes first)
