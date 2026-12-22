# -*- coding: utf-8 -*-
"""阶段 2：ILOSTAT 行业维度致死性职业伤害率面板构建与描述性分析。
只读本地缓存 INJ_FATL_ECO_RT_A.csv 与 World Bank 收入组元数据；
输出 industry_panel_isic4.csv、industry_panel_aggregate.csv、anomaly_list.csv、
country_summary.csv、results.json/results.md。不做因果推断。
"""
import json, re
from pathlib import Path
import numpy as np
import pandas as pd

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\cluster\paper-radar\_cache\INJ_FATL_ECO_RT_A.csv")
WB = Path(__file__).parent / "_cache" / "wb_country.json"
OUT = Path(__file__).parent

df = pd.read_csv(SRC, low_memory=False)
df = df[df["obs_value"].notna()].copy()
df["system"] = df["classif1.label"].str.extract(r"^Economic activity \((.*?)\):")[0]
df["ind"] = df["classif1.label"].str.split(": ").str[-1].str.strip()

def parse_notes(s):
    out = {}
    if pd.isna(s):
        return out
    for part in str(s).split("|"):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip()] = v.strip()
    return out

def code_coverage(s):
    d = parse_notes(s)
    c = d.get("Coverage of occupational injuries", "")
    cl = c.lower()
    if not cl:
        return "Unspecified"
    if cl.startswith("reported injuries"):
        return "Reported"
    if cl.startswith("compensated injuries"):
        return "Compensated"
    return "Other explicit"

def code_denominator(s):
    d = parse_notes(s)
    r = d.get("Type of rate", "").lower()
    if not r:
        return "Unspecified"
    for key in ["workers employed", "employees", "persons insured", "insured persons",
                "full-time equivalents", "workers exposed to risk"]:
        if key in r:
            return "Persons insured" if key in ("persons insured", "insured persons") else key.capitalize()
    return "Other/Unspecified"

def code_commuting(s):
    d = parse_notes(s)
    c = d.get("Type of cases of occupational injuries", "").lower()
    if not c:
        return "Unspecified"
    return "Includes commuting" if "commuting" in c else "Excludes/not stated commuting"

def code_occupational_disease(s):
    d = parse_notes(s)
    c = d.get("Type of cases of occupational injuries", "").lower()
    if "occupational disease" in c:
        return "Includes occupational disease"
    return "Not stated/other"

# World Bank income groups
wb = json.load(open(WB, encoding="utf-8"))[1]
wbmap = {w["name"]: w["incomeLevel"]["value"] for w in wb}
alias = {
    "Egypt": "Egypt, Arab Rep.",
    "Hong Kong, China": "Hong Kong SAR, China",
    "Kyrgyzstan": "Kyrgyz Republic",
    "Occupied Palestinian Territory": "West Bank and Gaza",
    "Republic of Moldova": "Moldova",
    "Saint Vincent and the Grenadines": "St. Vincent and the Grenadines",
    "Slovakia": "Slovak Republic",
    "Türkiye": "Turkiye",
    "United Kingdom of Great Britain and Northern Ireland": "United Kingdom",
    "United States of America": "United States",
}
def income_group(c):
    name = alias.get(c, c)
    return wbmap.get(name, "Not classified")

def build_pairs(system, ind_name):
    sub = df[df["system"] == system]
    t = sub[sub["ind"] == "Total"].copy()
    c = sub[sub["ind"] == ind_name].copy()
    m = t.merge(c, on=["ref_area.label", "time"], suffixes=("_total", "_ind"))
    m = m.rename(columns={"obs_value_total": "rate_total", "obs_value_ind": "rate_industry",
                          "source.label_total": "source_total", "source.label_ind": "source_ind",
                          "note_indicator.label_total": "note_total", "note_indicator.label_ind": "note_ind",
                          "note_source.label_total": "note_source_total", "note_source.label_ind": "note_source_ind",
                          "obs_status.label_total": "obs_status_total", "obs_status.label_ind": "obs_status_ind",
                          "note_classif.label_total": "note_classif_total", "note_classif.label_ind": "note_classif_ind"})
    m["system"] = system
    m["industry"] = ind_name
    m["same_source"] = m["source_total"] == m["source_ind"]
    m["same_note_indicator"] = m["note_total"].fillna("") == m["note_ind"].fillna("")
    m["same_note_source"] = m["note_source_total"].fillna("") == m["note_source_ind"].fillna("")
    m["coverage"] = m["note_total"].map(code_coverage)
    m["denominator"] = m["note_total"].map(code_denominator)
    m["commuting"] = m["note_total"].map(code_commuting)
    m["occupational_disease"] = m["note_total"].map(code_occupational_disease)
    m["income_group"] = m["ref_area.label"].map(income_group)
    m["ratio"] = np.where(m["rate_total"] > 0, m["rate_industry"] / m["rate_total"], np.nan)
    m["log_ratio"] = np.log(m["ratio"].where(m["ratio"] > 0))
    m["period"] = np.where(m["time"] >= 2015, "2015-2025", "1998-2014")
    m["flag_total_zero"] = m["rate_total"] == 0
    m["flag_industry_zero"] = (m["rate_industry"] == 0) & (m["rate_total"] > 0)
    m["flag_total_lt1"] = (m["rate_total"] > 0) & (m["rate_total"] < 1)
    m["flag_industry_lt_total"] = m["ratio"] < 1
    m["flag_ratio_gt10"] = m["ratio"] > 10
    m["flag_extreme_low_total"] = (m["rate_total"] > 0) & (m["rate_total"] < 1) & (m["ratio"] > 10)
    m["flag_obs_unreliable"] = (m["obs_status_total"] == "Unreliable") | (m["obs_status_ind"] == "Unreliable")
    return m

def summarize(x, label):
    r = x[x["ratio"].notna()].copy()
    pos = r[r["ratio"] > 0]
    out = {
        "label": label,
        "pairs": int(len(x)),
        "countries_pairs": int(x["ref_area.label"].nunique()),
        "year_min": int(x["time"].min()) if len(x) else None,
        "year_max": int(x["time"].max()) if len(x) else None,
        "ratio_valid": int(len(r)),
        "countries_ratio_valid": int(r["ref_area.label"].nunique()),
        "median_ratio": float(r["ratio"].median()),
        "q1_ratio": float(r["ratio"].quantile(.25)),
        "q3_ratio": float(r["ratio"].quantile(.75)),
        "mean_ratio": float(r["ratio"].mean()),
        "sd_ratio": float(r["ratio"].std()),
        "geom_mean_ratio_positive": float(np.exp(np.mean(np.log(pos["ratio"])))) if len(pos) else None,
        "share_ratio_gt1": float((r["ratio"] > 1).mean()),
        "share_ratio_lt1": float((r["ratio"] < 1).mean()),
        "share_ratio_eq0": float((r["ratio"] == 0).mean()),
        "n_ratio_gt10": int((r["ratio"] > 10).sum()),
        "n_total_lt1": int((r["rate_total"] < 1).sum()),
        "n_total_zero": int((x["rate_total"] == 0).sum()),
        "n_industry_zero": int((x["rate_industry"] == 0).sum()),
        "n_obs_unreliable": int(x["flag_obs_unreliable"].sum()),
        "same_source_all": bool(x["same_source"].all()),
        "same_note_indicator_all": bool(x["same_note_indicator"].all()),
        "missing_note_indicator": int(x["note_total"].isna().sum()),
        "coverage": r["coverage"].value_counts().to_dict(),
        "income_group": r["income_group"].value_counts().to_dict(),
    }
    return out

def by_group(r, var):
    out = {}
    for k, g in r.groupby(var):
        out[str(k)] = {
            "n": int(len(g)), "countries": int(g["ref_area.label"].nunique()),
            "median": float(g["ratio"].median()),
            "q1": float(g["ratio"].quantile(.25)), "q3": float(g["ratio"].quantile(.75)),
            "share_gt1": float((g["ratio"] > 1).mean()),
        }
    return out

res = {}
# Primary: ISIC-Rev.4 Construction
p_con = build_pairs("ISIC-Rev.4", "F. Construction")
p_con.to_csv(OUT / "industry_panel_isic4_construction.csv", index=False, encoding="utf-8-sig")
r_con = p_con[p_con["ratio"].notna()].copy()
res["isic4_construction"] = summarize(p_con, "ISIC-Rev.4 Construction vs Total")
res["isic4_construction"]["by_coverage"] = by_group(r_con, "coverage")
res["isic4_construction"]["by_denominator"] = by_group(r_con, "denominator")
res["isic4_construction"]["by_income_group"] = by_group(r_con, "income_group")
res["isic4_construction"]["by_period"] = by_group(r_con, "period")
res["isic4_construction"]["by_commuting"] = by_group(r_con, "commuting")
res["isic4_construction"]["by_occupational_disease"] = by_group(r_con, "occupational_disease")
# sensitivity excluding flagged extremes / zero industries
for name, mask in [
    ("excl_ratio_gt10", r_con["ratio"] <= 10),
    ("excl_total_lt1", r_con["rate_total"] >= 1),
    ("excl_ratio_gt10_and_total_lt1", ~((r_con["ratio"] > 10) & (r_con["rate_total"] < 1))),
    ("excl_industry_zero", r_con["ratio"] > 0),
    ("only_reported", r_con["coverage"] == "Reported"),
    ("only_2015_2025", r_con["time"] >= 2015),
    ("same_note_all", r_con["same_note_indicator"]),
]:
    q = r_con[mask]
    res["isic4_construction"]["sensitivity_" + name] = {
        "n": int(len(q)), "countries": int(q["ref_area.label"].nunique()),
        "median": float(q["ratio"].median()) if len(q) else None,
        "q1": float(q["ratio"].quantile(.25)) if len(q) else None,
        "q3": float(q["ratio"].quantile(.75)) if len(q) else None,
        "share_gt1": float((q["ratio"] > 1).mean()) if len(q) else None,
    }
# country summary
cs = r_con.groupby("ref_area.label").agg(
    n_years=("ratio", "size"), geo_mean=("ratio", lambda z: float(np.exp(np.mean(np.log(z[z > 0])))) if (z > 0).any() else np.nan),
    median=("ratio", "median"), min=("ratio", "min"), max=("ratio", "max"),
    income_group=("income_group", "first"), coverage_reported_share=("coverage", lambda z: float((z == "Reported").mean()))).reset_index()
cs = cs.sort_values("median", ascending=False)
cs.to_csv(OUT / "country_summary_isic4_construction.csv", index=False, encoding="utf-8-sig")
res["isic4_construction"]["country_summary"] = {
    "n_countries": int(len(cs)),
    "country_median_range": [float(cs["median"].min()), float(cs["median"].max())],
    "country_median_iqr": [float(cs["median"].quantile(.25)), float(cs["median"].quantile(.75))],
    "top5_country_median": cs.head(5)[["ref_area.label", "median", "n_years"]].to_dict("records"),
    "bottom5_country_median": cs.tail(5)[["ref_area.label", "median", "n_years"]].to_dict("records"),
}
cs3 = cs[cs["n_years"] >= 3]
res["isic4_construction"]["country_summary_ge3years"] = {
    "n_countries": int(len(cs3)),
    "median_range": [float(cs3["median"].min()), float(cs3["median"].max())],
    "median_iqr": [float(cs3["median"].quantile(.25)), float(cs3["median"].quantile(.75))],
    "geo_mean_range": [float(cs3["geo_mean"].min()), float(cs3["geo_mean"].max())],
    "top5": cs3.sort_values("median", ascending=False).head(5)[["ref_area.label", "median", "n_years"]].to_dict("records"),
    "bottom5": cs3.sort_values("median").head(5)[["ref_area.label", "median", "n_years"]].to_dict("records"),
}

# Anomaly list
anom = p_con[p_con["flag_total_zero"] | p_con["flag_industry_zero"] | p_con["flag_ratio_gt10"] | p_con["flag_extreme_low_total"] | p_con["flag_obs_unreliable"] | p_con["flag_total_lt1"]].copy()
anom = anom.sort_values(["flag_extreme_low_total", "ratio"], ascending=[False, False])
keep_cols = ["ref_area.label", "time", "rate_total", "rate_industry", "ratio", "coverage", "denominator",
             "flag_total_zero", "flag_industry_zero", "flag_total_lt1", "flag_ratio_gt10", "flag_extreme_low_total", "flag_obs_unreliable"]
anom[keep_cols].to_csv(OUT / "anomaly_list_isic4_construction.csv", index=False, encoding="utf-8-sig")
res["anomaly_flags"] = {k: int(p_con[k].sum()) for k in ["flag_total_zero", "flag_industry_zero", "flag_total_lt1", "flag_ratio_gt10", "flag_extreme_low_total", "flag_obs_unreliable", "flag_industry_lt_total"]}
res["anomaly_top10"] = p_con[p_con["ratio"].notna()].nlargest(10, "ratio")[["ref_area.label","time","rate_total","rate_industry","ratio","coverage","income_group"]].to_dict("records")

# Secondary: other ISIC-Rev.4 industries and Aggregate Construction
res["other_industries_isic4"] = {}
for ind in ["A. Agriculture; forestry and fishing", "B. Mining and quarrying", "C. Manufacturing",
            "F. Construction", "H. Transportation and storage", "N. Administrative and support service activities"]:
    p = build_pairs("ISIC-Rev.4", ind)
    r = p[p["ratio"].notna()]
    res["other_industries_isic4"][ind] = {
        "pairs": int(len(p)), "countries": int(p["ref_area.label"].nunique()),
        "ratio_valid": int(len(r)), "countries_valid": int(r["ref_area.label"].nunique()),
        "median": float(r["ratio"].median()), "q1": float(r["ratio"].quantile(.25)), "q3": float(r["ratio"].quantile(.75)),
        "share_gt1": float((r["ratio"] > 1).mean()),
    }
p_agg = build_pairs("Aggregate", "Construction")
p_agg.to_csv(OUT / "industry_panel_aggregate_construction.csv", index=False, encoding="utf-8-sig")
res["aggregate_construction"] = summarize(p_agg, "Aggregate Construction vs Total")
r_agg = p_agg[p_agg["ratio"].notna()]
res["aggregate_construction"]["by_coverage"] = by_group(r_agg, "coverage")
res["aggregate_construction"]["by_income_group"] = by_group(r_agg, "income_group")

# Source file metadata
res["meta"] = {
    "source_file": str(SRC), "rows_nonnull_obs": int(len(df)),
    "countries_total": int(df["ref_area.label"].nunique()),
    "year_min": int(df["time"].min()), "year_max": int(df["time"].max()),
    "wb_income_source": str(WB), "wb_downloaded": "2026-12-22",
    "unmatched_income_countries": sorted([c for c in p_con["ref_area.label"].unique() if income_group(c) == "Not classified"]),
}
(OUT / "results.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(res["isic4_construction"], ensure_ascii=False, indent=1)[:3500])
print("\nANOMALY FLAGS", res["anomaly_flags"])
print("\nOTHER IND", json.dumps(res["other_industries_isic4"], ensure_ascii=False, indent=1))
print("\nAGG", json.dumps({k: v for k, v in res["aggregate_construction"].items() if k not in ("by_coverage", "by_income_group")}, ensure_ascii=False, indent=1))
