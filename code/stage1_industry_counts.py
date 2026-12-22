# -*- coding: utf-8 -*-
"""round-003 候选 2（ILOSTAT 行业维度致死性职业伤害率）阶段 1 最小可行性计数。
只读本地缓存 CSV，输出覆盖面与匹配口径计数到 JSON，不改原始数据。
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\cluster\paper-radar\_cache\INJ_FATL_ECO_RT_A.csv")
OUT = Path(__file__).parent

df = pd.read_csv(SRC, low_memory=False)
df["system"] = df["classif1.label"].str.extract(r"^Economic activity \((.*?)\):")
df["ind"] = df["classif1.label"].str.split(": ").str[-1].str.strip()
df["is_con"] = df["ind"].str.contains("Construction", case=False, na=False)
df["is_tot"] = df["ind"].eq("Total")
d = df[df["obs_value"].notna()].copy()

res = {"source_file": str(SRC), "rows_total": int(len(df)), "rows_nonnull_obs": int(len(d)),
       "year_min": int(df["time"].min()), "year_max": int(df["time"].max()),
       "countries_total": int(df["ref_area.label"].nunique()),
       "indicator": df["indicator.label"].iloc[0]}

# 各分类体系覆盖
sys_cov = {}
for s in sorted(d["system"].dropna().unique()):
    x = d[d["system"] == s]
    sys_cov[s] = {
        "rows": int(len(x)),
        "countries": int(x["ref_area.label"].nunique()),
        "year_min": int(x["time"].min()),
        "year_max": int(x["time"].max()),
        "industries": int(x["ind"].nunique()),
    }
res["system_coverage"] = sys_cov

# 同国年同体系同标的重复行检查
key = ["ref_area.label", "time", "system", "ind"]
g = d.groupby(key).size()
res["dup_keys_same_system_ind"] = int((g > 1).sum())
res["dup_max_rows_per_key"] = int(g.max()) if len(g) else 0

# 各行业与 Total 的匹配
def match_counts(dd, sys_name, industry_mask):
    """返回 (宽松, 严格 source+note_indicator, 更严格+note_source) 的国年匹配数与国家数。"""
    if sys_name is None:
        sub = dd
    else:
        sub = dd[dd["system"] == sys_name]
    t = sub[sub["is_tot"]]
    c = sub[industry_mask(sub["ind"], sub["is_con"])]
    out = {}
    # 宽松：国年
    tk = t[["ref_area.label", "time"]].drop_duplicates()
    ck = c[["ref_area.label", "time"]].drop_duplicates()
    m = tk.merge(ck, on=["ref_area.label", "time"])
    out["loose_cy"] = int(len(m))
    out["loose_countries"] = int(m["ref_area.label"].nunique())
    out["loose_year_range"] = [int(m["time"].min()), int(m["time"].max())] if len(m) else None
    # 严格：同 source + note_indicator
    cols = ["ref_area.label", "time", "source.label", "note_indicator.label"]
    m2 = t[cols].drop_duplicates().merge(c[cols].drop_duplicates(), on=cols)
    out["strict_cy"] = int(len(m2))
    out["strict_countries"] = int(m2["ref_area.label"].nunique())
    m3 = t[cols + ["note_source.label"]].drop_duplicates().merge(
        c[cols + ["note_source.label"]].drop_duplicates(), on=cols + ["note_source.label"])
    out["strictest_cy"] = int(len(m3))
    out["strictest_countries"] = int(m3["ref_area.label"].nunique())
    # >=2015 窗口
    out["strict_2015plus_cy"] = int((m2["time"] >= 2015).sum())
    out["loose_2015plus_cy"] = int((m["time"] >= 2015).sum())
    return out

inds = {
    "Construction": (lambda ind, iscon: iscon),
    "Agriculture": (lambda ind, iscon: ind.str.contains("Agriculture", case=False, na=False)),
    "Manufacturing": (lambda ind, iscon: ind.str.contains("Manufacturing", case=False, na=False)),
    "Mining_and_quarrying": (lambda ind, iscon: ind.str.contains("Mining", case=False, na=False)),
}
res["matched_by_system"] = {}
for s in sorted(d["system"].dropna().unique()):
    res["matched_by_system"][s] = {k: match_counts(d, s, fn) for k, fn in inds.items()}

# 跨体系汇总（宽松去重国年，不区分 ISIC 版本）
res["pooled_loose"] = {}
for k, fn in inds.items():
    t = d[d["is_tot"]][["ref_area.label", "time"]].drop_duplicates()
    c = d[fn(d["ind"], d["is_con"])][["ref_area.label", "time"]].drop_duplicates()
    m = t.merge(c, on=["ref_area.label", "time"])
    res["pooled_loose"][k] = {"cy": int(len(m)), "countries": int(m["ref_area.label"].nunique()),
                              "cy_2015plus": int((m["time"] >= 2015).sum())}

# 严格口径下 Construction / Total 率比初探（只描述，不推断）
# 采用 ISIC-Rev.4 的 F. Construction 与 Total，同国年同 source 同 note_indicator；
# 若同一国年同体系有多条匹配，取第一条并计数
r4 = d[d["system"] == "ISIC-Rev.4"]
cols = ["ref_area.label", "time", "source.label", "note_indicator.label", "obs_value"]
tt = r4[r4["is_tot"]][cols].rename(columns={"obs_value": "rate_total"})
cc = r4[r4["is_con"]][cols].rename(columns={"obs_value": "rate_con"})
mm = tt.merge(cc, on=["ref_area.label", "time", "source.label", "note_indicator.label"])
mm["ratio"] = mm["rate_con"] / mm["rate_total"]
mm = mm[(mm["rate_total"] > 0) & np.isfinite(mm["ratio"])]
# 同国年去重（按 note 口径第一条完整）
mm1 = mm.drop_duplicates(["ref_area.label", "time"])
res["ratio_desc_rev4"] = {
    "n_country_years": int(len(mm1)),
    "n_countries": int(mm1["ref_area.label"].nunique()),
    "median": float(mm1["ratio"].median()),
    "q1": float(mm1["ratio"].quantile(0.25)),
    "q3": float(mm1["ratio"].quantile(0.75)),
    "min": float(mm1["ratio"].min()),
    "max": float(mm1["ratio"].max()),
    "share_gt1": float((mm1["ratio"] > 1).mean()),
}
res["ratio_extremes_top5"] = mm1.nlargest(5, "ratio")[["ref_area.label", "time", "rate_total", "rate_con", "ratio"]].to_dict("records")

(OUT / "stage1_industry_counts.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1)[:6000])
