The top 2,000 m of the world's oceans set a new heat record every year from 2017 to 2025, nine years running. How much heat the oceans hold, every year since 1955, in the top 700 m and top 2,000 m: yearly and five-year (pentadal) figures for the World Ocean, both hemispheres and the Atlantic, Indian and Pacific, from NOAA's National Centers for Environmental Information (NCEI).

Updated quarterly from NCEI (see Upkeep).

## What stands out

- **Records every year.** Heat in the top 2,000 m of the ocean reached a new high in each year from 2017 to 2025, and in 18 of the 20 years from 2006 to 2025 (the yearly series starts in 2005).
- **An enormous amount of energy.** Between 2005 and 2025 the top 2,000 m gained about 22 × 10²² joules, roughly 1.1 × 10²² joules a year: about 19 times the energy humanity uses in a year (about 600 exajoules).
- **The long view.** The top 700 m, measured since 1955, went from 3 × 10²² joules below the long-term average in 1955 to 23 × 10²² joules above it in 2025.

## Data

Both files are long tables: one row per period, depth layer and region, with the anomaly and its standard error in 10²² joules.

### data/ocean-heat-content-annual.csv

- `year`
- `depth`: `0-700 m` (1955-2025) or `0-2000 m` (2005-2025).
- `region`: World Ocean, Northern Hemisphere, Southern Hemisphere, Atlantic Ocean, North Atlantic, South Atlantic, Indian Ocean, North Indian, South Indian, Pacific Ocean, North Pacific, South Pacific.
- `heat_content_anomaly`: heat stored in the layer compared with NCEI's long-term average, in 10²² joules.
- `standard_error`: the standard error NCEI gives for the anomaly.

### data/ocean-heat-content-pentadal.csv

The same, as NCEI's overlapping five-year (pentadal) estimates (`period_start` to `period_end`, from 1955-1959 to 2021-2025), which pool sparse early measurements. NCEI's maintained yearly 0-2000 m series starts in 2005; the pentads are its maintained long series for that layer (an older yearly 1955-2010 series is no longer updated).

Values are copied unchanged from NCEI's basin time-series files.

## Caveats

- **Anomalies, not totals.** The figures are differences from a long-term average, so compare years with each other; the zero line has no physical meaning.
- **Early years are uncertain.** Before Argo floats covered the oceans in the mid-2000s, measurements were sparse, especially in the Southern Hemisphere and below 700 m; the standard errors show this.

## Source and licence

Source: NOAA National Centers for Environmental Information, Global Ocean Heat and Salt Content, basin time series of heat content, https://www.ncei.noaa.gov/data/oceans/woa/DATA_ANALYSIS/3M_HEAT_CONTENT/DATA/basin/ (yearly and pentad folders), retrieved 18 December 2026. Product page: https://www.ncei.noaa.gov/access/global-ocean-heat-content/. Method: Levitus et al. (2012), "World ocean heat content and thermosteric sea level change (0-2000 m), 1955-2010", Geophysical Research Letters 39, L10603. `archive/` holds the 16 source files as downloaded, the product page and `sources.json` (URLs, sizes, sha256).

Licence: public domain. The data are a work of the US federal government (NOAA) and are not subject to copyright in the United States. Please credit NOAA NCEI.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the 16 files four times a year (20 February, May, August and November) and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if a file's header or layout changes. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
