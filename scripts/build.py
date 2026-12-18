"""Build data/*.csv from the NCEI basin files in archive/.
    python3 scripts/build.py        (standard library only)

  data/ocean-heat-content-annual.csv   yearly files (h22-*.dat)
  data/ocean-heat-content-pentadal.csv pentadal files (pent_h22-*.dat), overlapping five-year estimates
Long format: one row per period, depth layer and region. Values copied unchanged (10^22 joules).
The build stops if a header changes, a year repeats or is not mid-year (YYYY.5), or a value is not a number.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASINS = {
    "w": [("WO", "World Ocean"), ("NH", "Northern Hemisphere"), ("SH", "Southern Hemisphere")],
    "a": [("AO", "Atlantic Ocean"), ("NA", "North Atlantic"), ("SA", "South Atlantic")],
    "i": [("IO", "Indian Ocean"), ("NI", "North Indian"), ("SI", "South Indian")],
    "p": [("PO", "Pacific Ocean"), ("NP", "North Pacific"), ("SP", "South Pacific")],
}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def read(prefix, period_field):
    rows = []
    for b, regions in BASINS.items():
        for depth in (700, 2000):
            name = f"{prefix}h22-{b}0-{depth}m.dat"
            lines = (ROOT / "archive" / name).read_text().split("\n")
            header = lines[0].split()
            expect = ["YEAR"] + [c for code, _ in regions for c in (code, code + "se")]
            if header != expect:
                fail(f"{name}: header {header}, expected {expect}")
            seen = set()
            for line in lines[1:]:
                if not line.strip():
                    continue
                parts = line.split()
                if len(parts) != len(header):
                    fail(f"{name}: bad line {line!r}")
                y = parts[0]
                if float(y) % 1 != 0.5 or y in seen:
                    fail(f"{name}: unexpected or repeated year {y}")
                seen.add(y)
                year = int(float(y))
                for i, (code, label) in enumerate(regions):
                    v, se = float(parts[1 + 2 * i]), float(parts[2 + 2 * i])
                    row = {period_field: year} if period_field == "year" else {"period_start": year - 2, "period_end": year + 2}
                    row.update({"depth": f"0-{depth} m", "region": label, "heat_content_anomaly": parts[1 + 2 * i], "standard_error": parts[2 + 2 * i]})
                    if se < 0:
                        fail(f"{name}: negative standard error")
                    rows.append(row)
    key = (lambda r: (r["depth"] != "0-700 m", list(x[1] for v in BASINS.values() for x in v).index(r["region"]), r.get("year", r.get("period_start"))))
    return sorted(rows, key=key)


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


annual = read("", "year")
world = {r["year"]: r for r in annual if r["region"] == "World Ocean" and r["depth"] == "0-700 m"}
if min(world) != 1955:
    fail("world 0-700 m series no longer starts in 1955")
write("ocean-heat-content-annual.csv", annual)
write("ocean-heat-content-pentadal.csv", read("pent_", "period"))
