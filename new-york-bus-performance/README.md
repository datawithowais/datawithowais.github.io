# The riders missing from New York's bus numbers

New York's bus ridership data counts people who pay. The transit authority's own survey finds that nearly half of bus riders do not. This study puts the two together, route by route, and adds speed and reliability for 345 routes.

Live page: https://datawithowais.github.io/new-york-bus-performance/

## Files

| File | Contents |
|---|---|
| `data/route_performance.csv` | One row per route: paid riders, share not paying, estimated riders with a range, ranks, trips, bus hours, minutes between buses, speed, even spacing, peak buses that ran, extra wait |
| `data/monthly_weekday_speed.csv` | Average weekday speed by route and month since January 2019 |
| `source/` | Python scripts and the React page |

## Method

- Paid riders: average weekday boardings in October 2026 (21 weekdays, Columbus Day left out).
- Share not paying: average of the four quarterly surveys from October 2025 to September 2026.
- Estimated riders: paid riders divided by the share who paid. The range moves the survey five points either way.
- Service: the published GTFS schedules for Wednesday 21 October 2026. Bus hours run from the first to the last stop of each trip.
- Speed, even spacing (wait assessment), peak buses that ran (service delivered) and extra wait: published monthly results for October 2026.

## Limits

The survey is a sample, so estimates for single routes are uncertain, most of all where the share not paying is high. Three routes have no survey figure and no estimate. The data shows where people ride, not why some do not pay.

## Sources

New York State open data: bus hourly ridership (gxb3-akrn, 98u6-vmgs), fare evasion (uv5h-dfhp), speeds (cudb-vcni), service delivered (6qwi-vjde), wait assessment (v4z4-2h6n), customer journey metrics (8mkn-d32t). Schedules: the authority's GTFS bus feeds. Independent study, not affiliated with or endorsed by the Metropolitan Transportation Authority.

## Scripts

`q.sh` downloads each source, `s.py` reads one schedule feed, `calc.py` joins them, `final.py` applies the survey average, `robust.py` runs the checks and `export.py` writes the files.

To cite: Muhammad Owais (2026), *The riders missing from New York's bus numbers*, https://datawithowais.github.io/new-york-bus-performance/
