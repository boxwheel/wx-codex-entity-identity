#!/usr/bin/env python3
"""Frozen entity-identity test on Berkeley Earth city temperatures."""
from __future__ import annotations

import hashlib, json, platform, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import linregress
import matplotlib.pyplot as plt
import duckdb

RAW = Path(sys.argv[1] if len(sys.argv) > 1 else "../data/GlobalLandTemperaturesByCity.csv")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "artifacts")
OUT.mkdir(parents=True, exist_ok=True)
START, END = "1950-01-01", "2012-12-01"
N_EXPECT = 63 * 12
SEED = 2859

def slope(frame, weighted=False):
    x = (frame.dt.dt.year + (frame.dt.dt.month - 0.5) / 12).to_numpy()
    y = frame.anom.to_numpy()
    if weighted:
        w = 1 / np.square(frame.unc.to_numpy())
        X = np.column_stack([np.ones(len(x)), x - x.mean()])
        return np.linalg.solve(X.T @ (w[:, None] * X), X.T @ (w * y))[1] * 10
    return linregress(x, y).slope * 10

def prep(g, start=START):
    g = g[(g.dt >= start) & (g.dt <= END) & g.temp.notna() & g.unc.notna()].copy()
    # One observation per month/entity is expected; aggregate defensively.
    g = g.groupby("dt", as_index=False).agg(temp=("temp", "mean"), unc=("unc", lambda x: np.sqrt(np.mean(np.square(x)))))
    g["month"] = g.dt.dt.month
    g["anom"] = g.temp - g.groupby("month").temp.transform("mean")
    return g

def block_boot_diff(label, coord, reps=200, block=5):
    merged = label[["dt","anom"]].merge(coord[["dt","anom"]], on="dt", suffixes=("_l","_c"))
    merged=merged.sort_values("dt")
    x=np.arange(len(merged),dtype=float)/12
    d=(merged.anom_l-merged.anom_c).to_numpy()
    X=np.column_stack([np.ones(len(x)),x-x.mean()]); beta=np.linalg.lstsq(X,d,rcond=None)[0]
    fitted=X@beta; resid=d-fitted
    rng = np.random.default_rng(SEED)
    vals=[]
    block_months=block*12; nblocks=int(np.ceil(len(x)/block_months))
    for _ in range(reps):
        starts=rng.integers(0,len(x)-block_months+1,nblocks)
        rb=np.concatenate([resid[s:s+block_months] for s in starts])[:len(x)]
        y=fitted+rb
        vals.append((np.dot(x-x.mean(),y-y.mean())/np.dot(x-x.mean(),x-x.mean()))*10)
    return np.quantile(vals,[.025,.975]).tolist()

con=duckdb.connect()
collision_sql="""
WITH collisions AS (
 SELECT City,Country FROM read_csv_auto(?)
 WHERE dt BETWEEN ? AND ? GROUP BY 1,2
 HAVING count(DISTINCT (Latitude,Longitude)) > 1
)
SELECT b.dt,b.AverageTemperature,b.AverageTemperatureUncertainty,
       b.City,b.Country,b.Latitude,b.Longitude
FROM read_csv_auto(?) b JOIN collisions c USING (City,Country)
WHERE b.dt BETWEEN ? AND ?
"""
df=con.execute(collision_sql,[str(RAW),START,END,str(RAW),START,END]).fetchdf()
df.dt=pd.to_datetime(df.dt)
df=df.rename(columns={"AverageTemperature":"temp","AverageTemperatureUncertainty":"unc"})
df["label"] = df.City + " | " + df.Country
df["coord"] = df.Latitude + "," + df.Longitude

all_labels=con.execute("SELECT count(*) FROM (SELECT City,Country FROM read_csv_auto(?) WHERE dt BETWEEN ? AND ? GROUP BY 1,2)",[str(RAW),START,END]).fetchone()[0]
coord_counts=df.groupby("label").coord.nunique().sort_values(ascending=False)
collisions=coord_counts
rows=[]
for label,ncoords in collisions.items():
    z=df[df.label==label]
    pooled=prep(z)
    if pooled.dt.nunique()/N_EXPECT < .8: continue
    ps=slope(pooled)
    pws=slope(pooled,True)
    for coord,c in z.groupby("coord"):
        cg=prep(c)
        cov=cg.dt.nunique()/N_EXPECT
        if cov < .8: continue
        cs=slope(cg); cws=slope(cg,True)
        # endpoint sensitivity recomputes anomalies within 1960--2012.
        p60=prep(z,"1960-01-01"); c60=prep(c,"1960-01-01")
        d60=slope(p60)-slope(c60)
        ci=block_boot_diff(pooled,cg)
        rows.append(dict(label=label,coord=coord,n_coords=ncoords,coverage=cov,
                         pooled_slope=ps,coord_slope=cs,diff=ps-cs,ci_low=ci[0],ci_high=ci[1],
                         weighted_diff=pws-cws,diff_1960_2012=d60,n_months=len(cg)))
res=pd.DataFrame(rows).sort_values("diff",key=lambda x:x.abs(),ascending=False)
res["material_primary"]=(res["diff"].abs()>=.05)&((res.ci_low>0)|(res.ci_high<0))
res["survives"] = res.material_primary & (res.weighted_diff.abs()>=.05) & (res.diff_1960_2012.abs()>=.05)
res.to_csv(OUT/"collision_trends.csv",index=False)

summary={
 "raw_file":str(RAW),"sha256":hashlib.sha256(RAW.read_bytes()).hexdigest(),"rows_window":len(df),
 "window":f"{START} through {END}","eligible_months":N_EXPECT,"labels":int(all_labels),
 "collision_labels":int(len(collisions)),"collision_rate_pct":float(100*len(collisions)/all_labels),
 "qualifying_coordinate_comparisons":int(len(res)),"material_primary":int(res.material_primary.sum()),
 "surviving_all_checks":int(res.survives.sum()),"max_abs_diff_c_decade":float(res['diff'].abs().max()) if len(res) else None,
 "max_abs_weighted_diff_c_decade":float(res['weighted_diff'].abs().max()) if len(res) else None,
 "bootstrap":"paired 5-year moving-block resampling, 200 replicates, seed 2859",
 "software":{"python":platform.python_version(),"pandas":pd.__version__,"numpy":np.__version__}
}
(OUT/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")

top=res.head(20).iloc[::-1]
fig,ax=plt.subplots(figsize=(9,7))
yy=np.arange(len(top)); ax.hlines(yy,top.ci_low,top.ci_high,color='#7aa0d8',lw=2)
ax.plot(top['diff'],yy,'o',color='#2457a6')
ax.axvline(0,color='black',lw=.8); ax.axvline(.05,color='#b33',ls='--'); ax.axvline(-.05,color='#b33',ls='--')
ax.set_yticks(yy,[f"{a} · {b}" for a,b in zip(top.label,top.coord)],fontsize=7)
ax.set_xlabel("Pooled label slope − coordinate slope (°C/decade)\n95% paired 5-year block-bootstrap interval")
ax.set_title("Largest label-vs-coordinate trend differences, 1950–2012")
fig.tight_layout(); fig.savefig(OUT/"collision_differences.png",dpi=180); plt.close(fig)
print(json.dumps(summary,indent=2))
