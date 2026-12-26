# London bus performance

Riders, service, speed, reliability and crowding for 606 London bus routes, by Muhammad Owais.
Read it at https://datawithowais.github.io/london-bus-performance/

## Files
- `data/route_performance.csv`: one row per route
- `data/riders_by_hour.csv`: weekday riders by hour, autumn 2023 and autumn 2025
- `data/load_by_stop_busiest_hour.json`: people on board and places offered at each stop in the busiest hour
- `source/`: the Python scripts

## Main limits
- Riders are estimates: card taps scaled up with a survey to include people who do not tap.
- `places_offered_change_pct` compares the places passing each stop in a day between the two years.
- Trips, bus hours and speeds come from schedules in force in December 2026. Routes 38, 209 and 464 are blank because they changed too much since the rider data was collected. Routes 283, 349, 472, 533, N140 and N53 had no usable schedule.
- `extra_wait_min` and `on_time_pct` are the average of 13 four-week periods to September 2026.

## Source and licence
Powered by TfL Open Data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights 2019. TfL's transport data terms apply. Independent study, not endorsed by Transport for London.
