#!/usr/bin/env python3
"""Independent sensitivity checks for the entity-identity critique."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import linregress

RAW = Path("../data/GlobalLandTemperaturesByCity.csv")
OUT = Path("independent_results.json")
TARGETS = {
    ("Yichun", "China"): ["28.13N,113.64E", "47.42N,129.08E"],
    ("Haicheng", "China"): ["40.99N,123.55E", "23.31N,114.47E"],
}


def prep(g):
    g = g.groupby("dt", as_index=False).agg(temp=("AverageTemperature", "mean"))
    g["anom"] = g.temp - g.groupby(g.dt.dt.month).temp.transform("mean")
    return g


def slope(g):
    x = (g.dt.dt.year + (g.dt.dt.month - .5) / 12).to_numpy()
    return linregress(x, g.anom).slope * 10


def boot(label, coord, block_years, reps=10000, seed=20260711):
    z = label[["dt", "anom"]].merge(coord[["dt", "anom"]], on="dt", suffixes=("_l", "_c"))
    d = (z.anom_l - z.anom_c).to_numpy()
    x = np.arange(len(d), dtype=float) / 12
    xc = x - x.mean()
    X = np.column_stack([np.ones(len(x)), xc])
    beta = np.linalg.lstsq(X, d, rcond=None)[0]
    fitted, resid = X @ beta, d - X @ beta
    rng = np.random.default_rng(seed)
    months = block_years * 12
    nblocks = int(np.ceil(len(d) / months))
    vals = np.empty(reps)
    denom = xc @ xc
    for i in range(reps):
        starts = rng.integers(0, len(d) - months + 1, nblocks)
        rb = np.concatenate([resid[s:s + months] for s in starts])[:len(d)]
        y = fitted + rb
        vals[i] = (xc @ (y - y.mean())) / denom * 10
    return [float(x) for x in np.quantile(vals, [.0006579, .025, .975, .9993421])]


use = [c for c, _ in TARGETS]
df = pd.read_csv(RAW, parse_dates=["dt"])
df = df[(df.dt >= "1950-01-01") & (df.dt <= "2012-12-01") & df.AverageTemperature.notna()]
rows = []
for (city, country), coords in TARGETS.items():
    z = df[(df.City == city) & (df.Country == country)].copy()
    z["coord"] = z.Latitude + "," + z.Longitude
    pooled = prep(z)
    for coord in coords:
        cg = prep(z[z.coord == coord])
        rows.append({
            "label": f"{city} | {country}", "coord": coord,
            "pooled_slope": slope(pooled), "coord_slope": slope(cg),
            "difference": slope(pooled) - slope(cg),
            "bootstrap_quantiles_3y": boot(pooled, cg, 3),
            "bootstrap_quantiles_5y": boot(pooled, cg, 5),
            "bootstrap_quantiles_10y": boot(pooled, cg, 10),
        })
OUT.write_text(json.dumps({"reps": 10000, "quantiles": [0.0006579, .025, .975, .9993421], "rows": rows}, indent=2) + "\n")
print(OUT.read_text())
