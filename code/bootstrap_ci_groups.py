# -*- coding: utf-8 -*-
import pandas as pd, numpy as np, json
from pathlib import Path
ST2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-ILOSTAT行业")
p = pd.read_csv(ST2 / "industry_panel_isic4_construction.csv")
rv = p[p["ratio"].notna()].copy()
rng = np.random.default_rng(20261222)
def boot_median(df, B=2000):
    cs = df["ref_area.label"].unique()
    groups = [df.loc[df["ref_area.label"]==c, "ratio"].to_numpy() for c in cs]
    meds = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, len(groups), size=len(groups))
        vals = np.concatenate([groups[i] for i in pick])
        meds[b] = np.median(vals)
    return float(np.median(df["ratio"])), float(np.percentile(meds,2.5)), float(np.percentile(meds,97.5))
out = {}
for var in ["coverage", "income_group"]:
    out[var] = {}
    for k, g in rv.groupby(var):
        if len(g) < 5: continue
        m, lo, hi = boot_median(g)
        out[var][str(k)] = {"n": int(len(g)), "countries": int(g["ref_area.label"].nunique()), "median": m, "ci_low": lo, "ci_high": hi}
print(json.dumps(out, ensure_ascii=False, indent=1))
res = json.loads((ST2/"results.json").read_text(encoding="utf-8"))
res["isic4_construction"]["cluster_bootstrap_ci_by_group"] = out
(ST2/"results.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
