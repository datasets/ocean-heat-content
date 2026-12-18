"""Download NOAA NCEI ocean heat content basin time series into archive/.
    python3 scripts/fetch.py        (standard library only)

Yearly and pentadal (overlapping five-year analyses) heat content anomalies, 0-700 m and 0-2000 m, for the
World Ocean and the Atlantic, Indian and Pacific basins, from
https://www.ncei.noaa.gov/data/oceans/woa/DATA_ANALYSIS/3M_HEAT_CONTENT/DATA/basin/ (16 small
whitespace-delimited .dat files). Also archives the NCEI product page. Writes archive/sources.json
(URL, bytes, sha256, date). Requests carry an identified User-Agent with a project contact.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://www.ncei.noaa.gov/data/oceans/woa/DATA_ANALYSIS/3M_HEAT_CONTENT/DATA/basin"
PAGE = "https://www.ncei.noaa.gov/access/global-ocean-heat-content/"


def get(url):
    for attempt in range(1, 6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


files = []
targets = [(f"h22-{b}0-{d}m.dat", f"{BASE}/yearly/h22-{b}0-{d}m.dat") for b in "waip" for d in (700, 2000)]
targets += [(f"pent_h22-{b}0-{d}m.dat", f"{BASE}/pentad/pent_h22-{b}0-{d}m.dat") for b in "waip" for d in (700, 2000)]
targets += [("product-page.html", PAGE)]
for name, url in targets:
    body = get(url)
    if name.endswith(".dat") and not body.lstrip().startswith(b"YEAR"):
        raise SystemExit(f"fetch: {url} does not look like a heat content table")
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    time.sleep(1)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(files)} files")
