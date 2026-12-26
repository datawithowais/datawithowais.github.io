# Chicago Bus Route Performance

A dashboard and open dataset comparing 124 Chicago bus routes: how many riders each carries for every hour a bus is in service, and how that has changed.

Live page: https://datawithowais.github.io/chicago-bus-performance/

## Files

| File | Contents |
|---|---|
| `data/route_performance.csv` | One row per route: weekday trips, bus hours, bus miles, speed, buses at peak, minutes between buses, riders in September 2019, 2025 and 2026, riders per bus hour, group |
| `data/monthly_weekday_riders.csv` | Average weekday riders by route and month, January 2001 to September 2026 |
| `data/buses_by_hour.csv` | Buses in service at half past each hour, by route |
| `source/` | Python scripts and the React page |

## Method

- Riders: average weekday boardings from the daily totals by route on the Chicago Data Portal. Months with fewer than 15 weekdays of data are left out.
- Service: the published GTFS schedule of 14 December 2026, for Wednesday 13 January 2027. Bus hours run from the first to the last stop of each trip and leave out layovers and garage trips.
- Minutes between buses: from trips starting in the busier direction, 7 to 9 am, 10 am to 2 pm and 7 to 10 pm.
- Groups: *Losing riders* is down 5% or more in a year. *Busy and growing* is in the top quarter for riders per bus hour (44.4 or more) and up 5% or more. *Quiet for its service* is in the bottom quarter (31.1 or fewer). The rest are *Steady*.

## Limits

Riders are for September 2026 and the schedule is for January 2027, so a route changed in between can look busier or quieter than it is. The schedule shows planned service, not punctuality or cancelled trips.

## Rebuild

Put the two public files in `source/`. In `source/scripts` run `sched2.py`, `rid.py` and `build_ds.py`. Then, in `source`, create a `data` folder and run `scripts/export.py`, `npm install` and `npm run build`.

## Credit

Data provided by Chicago Transit Authority. This is an independent study, not affiliated with or endorsed by the authority. Use of the source data is subject to its developer terms.

To cite: Muhammad Owais (2026), *Chicago Bus Route Performance*, https://datawithowais.github.io/chicago-bus-performance/
