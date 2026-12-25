# 5. The coast and Makani numbers

## Land added to the coast since 1984

Taza traced Dubai's shoreline for every year from 1984 to 2026 (no clear picture exists for 1985) from 1,209 public
satellite scenes: Landsat at 30 m for all years and Sentinel-2 at 10 m from 2017.

- **The whole coast** gained 67.97 km² of dry land between 1984 and 2026 on Sentinel-2 and 80.03 km² on Landsat. The
  coarser picture reads narrow canals, marinas and breakwaters as land, hence the larger figure.
- **By place**, dry ground in 2026 on Sentinel-2: Palm Jebel Ali 16.67 km², Dubai Islands 15.35 km², Palm Jumeirah
  7.79 km², The World 6.87 km² in 207 pieces, Jebel Ali Port 4.41 km² added since 1984, Port Rashid and Dubai Maritime
  City 2.71 km². Naïa Island first shows as land in 2026.
- **Pieces of land in the sea**: 200 of at least 1 hectare in 2026, 181 of them in The World.
- These areas count every dry pixel, beaches and breakwaters included, so they are larger than developers' land
  figures: Nakheel gives Palm Jumeirah as 560 hectares.

[![Dubai's coast in 1984 and the land added by 2026](img/dubai-coastline-1984-2026-map.svg)](img/dubai-coastline-1984-2026-map.svg)

Do not compare the length of the line between years: the 2026 line is 914 km and the 2025 line 824 km, mostly
because new sandbars and breakwaters add length much faster than area.

## Makani numbers

The ten digits on the plate by a building's door are a coordinate. A Makani number is a reference of the military
grid (MGRS) in zone 40R with the two letters of its 100 km square left out: the first five digits are metres east,
the last five metres north. Because the letters are dropped, the same ten digits repeat every 100 km, so a decoder
tries each square around Dubai and keeps the reading that falls inside the emirate.

- For almost every number there is one such reading. The exception is Hatta, whose square lines up with the inland
  desert 100 km to the west: a number like 11054 43089 fits both, and the makani library returns both.
- Dubai Municipality rounds to the nearest metre and does not cut off the decimals. Checked against 1,761 official
  building entrances, every decoded point landed within 1.3 m of the published one.
- The library works offline, for JavaScript and Python, and there is a plugin for QGIS.

## Tables and sources

- [dubai-coastline](https://github.com/taza-ae/dubai-coastline) and
  [dubai-islands](https://github.com/taza-ae/dubai-islands); pages: [coastline](https://taza.ae/open-data/dubai-coastline/),
  [islands](https://taza.ae/open-data/dubai-islands/); study: [how Dubai built its coast](https://taza.ae/research/how-dubai-built-its-coast/).
- [makani](https://github.com/taza-ae/makani) and [makani-qgis](https://github.com/taza-ae/makani-qgis).
- Pictures: Landsat imagery courtesy of the U.S. Geological Survey; contains modified Copernicus Sentinel data.
  Makani is Dubai Municipality's addressing system.
