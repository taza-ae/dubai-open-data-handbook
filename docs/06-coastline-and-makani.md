# 6. Satellite Coastline (1984–2026) & Offline Makani Coordinates

## 42 Years of Coastal Reclamation
Processed from **1,209 public USGS Landsat (30 m) and Copernicus Sentinel-2 (10 m) scenes** (1984–2026; 1985 omitted for lack of a clear scene):

- **Net dry land added since 1984:** **+67.97 km²** on Sentinel-2 (10 m) and **+80.03 km²** on Landsat (30 m).
- **16 mapped reclaimed areas & 200 offshore pieces ≥ 1 ha:** Palm Jebel Ali (16.67 km²), Dubai Islands (15.22 km²), Palm Jumeirah (7.79 km² dry ground), The World (6.87 km², 207 islets), Jebel Ali Port (+4.41 km²), Port Rashid & Maritime City (+2.71 km²), and Naïa Island (under reclamation in 2026).

![Dubai Coastline 1984-2026](img/dubai-coastline-1984-2026-map.svg)

## Offline 10-Digit Makani Geocoding
Dubai's 10-digit Makani building entrance codes drop the MGRS zone (`40R`) and 100-km square letters (`BN`/`CN`/`DN`, `BP`/`CP`/`DP`). Nearest-meter rounding matches 1,761 registered entrances within **1.26 m** completely offline, explicitly flagging the **Hatta 100-km ambiguity** where square `DN` overlaps mainland Dubai's `CN` at the same latitude (e.g., `11054 43089`).

- **Coastline Open Data:** [https://taza.ae/open-data/dubai-coastline/](https://taza.ae/open-data/dubai-coastline/)
- **Reclaimed Islands:** [https://taza.ae/open-data/dubai-islands/](https://taza.ae/open-data/dubai-islands/)
- **Makani Library (MIT):** [https://github.com/taza-ae/makani](https://github.com/taza-ae/makani) · [https://taza.ae/open-data/](https://taza.ae/open-data/)
