# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/ocean-heat-content-annual.csv')))
g=lambda d:[(int(x['year']),float(x['heat_content_anomaly'])) for x in r if x['region']=='World Ocean' and x['depth']==d]
w2=g('0-2000 m'); w7=g('0-700 m')
print('records', [y for i,(y,v) in enumerate(w2) if i and v>max(u for _,u in w2[:i])])
print('gain', w2[0], w2[-1], w2[-1][1]-w2[0][1], (w2[-1][1]-w2[0][1])/20)
print('jumps', sorted(((round(b[1]-a[1],2),b[0]) for a,b in zip(w2,w2[1:])), reverse=True)[:4])
print('700', w7[0], w7[-1])
PY
```

Expected: records 2017-2025 every year; 18 of the 20 years 2006-2025 are records (2007 and 2016 are not). Gain 2005 10.171 -> 2025 32.533 = 22.36 (x10^22 J), 1.118 a year. Biggest jumps 2017 2.79, 2006 2.47, 2013 2.46, 2015 2.29, 2025 2.22 (no claim about 2025's jump is made). 700 m: 1955 -3.201, 2025 22.845. Energy: world primary energy about 600 EJ = 6 x 10^20 J a year (Energy Institute Statistical Review 2025: 592 EJ in 2024); 1.118e22 / 6e20 = 18.6.
