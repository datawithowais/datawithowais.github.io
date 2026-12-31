#!/bin/bash
# Rebuilds every city page from OpenStreetMap. Run from an empty work folder: bash refresh.sh <site folder>
set -e
export SITE="$1/"; H="$1/_build/cities"; cp $H/*.py $H/map.js .
curl -sfL -m 120 -o feeds.csv https://files.mobilitydatabase.org/feeds_v2.csv
curl -sfL -m 120 -o c.zip https://download.geonames.org/export/dump/cities15000.zip && unzip -oq c.zip
curl -sfL -m 60 -o country.txt https://download.geonames.org/export/dump/countryInfo.txt
curl -sfL -m 60 -o atlas.csv https://raw.githubusercontent.com/datawithowais/world-metro-atlas/main/output/all_cities_metrics.csv; export ATLAS=atlas.csv
python3 fetch.py subway; sleep 20; python3 fetch.py light_rail; sleep 20; python3 fetch.py monorail
python3 group.py > /dev/null; python3 -W ignore lines.py | tail -5 | cut -c1-300; python3 -W ignore cities.py
node "$H/data.js"
