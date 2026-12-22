# -*- coding: utf-8 -*-
import numpy as np, pandas as pd, json
from pathlib import Path
ST2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-ILOSTAT行业")
p = pd.read_csv(ST2 / "industry_panel_isic4_construction.csv")
rv = p[p["ratio"].notna()].copy()
countries = sorted(rv["ref_area.label"].unique())
groups = {c: rv.loc[rv["ref_area.label"] == c, "ratio"].to_numpy() for c in countries}
rng = np.random.default_rng(20261222)
B = 2000
meds = np.empty(B); shares = np.empty(B)
for b in range(B):
    pick = rng.choice(len(countries), size=len(countries), replace=True)
    vals = np.concatenate([groups[countries[i]] for i in pick])
    meds[b] = np.median(vals)
    shares[b] = np.mean(vals > 1)
obs_med = float(np.median(rv["ratio"])); obs_share = float(np.mean(rv["ratio"] > 1))
out = {
    "method": "country-cluster bootstrap, 2000 resamples, seed 20261222",
    "n_country_years": int(len(rv)), "n_countries": int(len(countries)),
    "median": obs_med, "median_ci_low": float(np.percentile(meds, 2.5)), "median_ci_high": float(np.percentile(meds, 97.5)),
    "share_gt1": obs_share, "share_gt1_ci_low": float(np.percentile(shares, 2.5)), "share_gt1_ci_high": float(np.percentile(shares, 97.5)),
    "bootstrap_median_min": float(meds.min()), "bootstrap_median_max": float(meds.max()),
}
res = json.loads((ST2 / "results.json").read_text(encoding="utf-8"))
res["isic4_construction"]["cluster_bootstrap_ci"] = out
(ST2 / "results.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
(ST2 / "bootstrap_ci.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
