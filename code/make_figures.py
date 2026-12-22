# -*- coding: utf-8 -*-
"""Make Figures 1-4 for ILOSTAT industry manuscript v0.1 from stage-2 outputs."""
import json, math
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
ST2 = BASE / "阶段2-ILOSTAT行业"
OUT = Path(__file__).parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)
res = json.loads((ST2 / "results.json").read_text(encoding="utf-8"))
s = res["isic4_construction"]
p = pd.read_csv(ST2 / "industry_panel_isic4_construction.csv")
cs = pd.read_csv(ST2 / "country_summary_isic4_construction.csv")

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 11,
                     "axes.labelsize": 10, "pdf.fonttype": 42, "ps.fonttype": 42})

def save(fig, name):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    print(name, im.size, im.info.get("dpi"))

# ---------- Figure 1: flow diagram
fig, ax = plt.subplots(figsize=(8.6, 6.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
def box(x, y, w, h, text, fc="#eef4fb", ec="#2c5aa0", fs=8.4, bold=False):
    b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                       linewidth=0.9, edgecolor=ec, facecolor=fc)
    ax.add_patch(b)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.35)
def arrow(x1, y1, x2, y2, color="#333333"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=10,
                                 linewidth=0.9, color=color, shrinkA=0, shrinkB=0))
box(18, 80, 64, 15,
    "ILOSTAT INJ_FATL_ECO_RT_A, ISIC-Rev.4 (1998–2025)\n"
    "Total: 851 country-years, 89 countries\n"
    "F. Construction: 790 country-years, 80 countries", fc="#e8f0fb", bold=False)
box(18, 56, 64, 13,
    "Paired Total + Construction: 788 country-years, 79 countries\n"
    "Same source and note_indicator: 788/788 pairs", fc="#e8f0fb")
box(18, 29, 64, 12,
    "Primary ratio sample: 777 country-years, 77 countries\n"
    "11 pairs with total rate = 0 excluded", fc="#e4f2e8", ec="#2e7d32", bold=True)
box(18, 5, 64, 12,
    "Retained and flagged (within 777):\n"
    "Construction rate = 0: 5  |  Ratio > 10: 23 (10 countries)  |  Total rate < 1: 87 (20 countries)",
    fc="#fff6e5", ec="#b26a00", fs=8.0)
ax.text(85, 72, "Excluded\n11 country-years\n(4 countries)", ha="center", va="center", fontsize=7.6,
        color="#8c3b00", bbox=dict(boxstyle="round,pad=0.45", fc="#fdece2", ec="#c0504d", lw=0.8))
arrow(50, 80, 50, 69.3)
arrow(50, 56, 50, 41.3)
arrow(50, 29, 50, 17.3)
arrow(82, 62.5, 86.5, 70.5, color="#c0504d")
# arrow from pair to excluded label
arrow(82, 62.5, 86.5, 70.5, color="#c0504d")
ax.text(50, 97.2, "Figure 1. Sample construction", ha="center", va="center", fontsize=11, fontweight="bold")
save(fig, "Figure1")

# ---------- Figure 2: distribution
rv = p["ratio"].dropna()
pos = rv[rv > 0]
pos_ex = pos[pos <= 10]
assert len(rv) == s["ratio_valid"] == 777
assert len(pos) == 772 and (rv == 0).sum() == 5
fig, axes = plt.subplots(1, 2, figsize=(10, 4.3))
for ax, data, title in [
    (axes[0], pos, "(A) All positive ratios (n = 772; 5 zeros not shown)"),
    (axes[1], pos_ex, "(B) Positive ratios after excluding ratio > 10 (n = 749)"),
]:
    bins = np.logspace(np.log10(max(data.min(), 0.04)), np.log10(data.max()), 30)
    ax.hist(data, bins=bins, color="#4c78a8", edgecolor="white", linewidth=0.6)
    ax.set_xscale("log"); ax.axvline(1, color="0.4", ls=":", lw=1.0)
    med = np.median(data)
    ax.axvline(med, color="#d62728", ls="-", lw=1.2)
    ax.set_xlabel("Construction / total fatal injury rate ratio (log scale)")
    ax.set_ylabel("Country-years")
    ax.set_title(title, fontsize=9.5)
    ax.text(0.98, 0.94, f"median = {med:.2f}", transform=ax.transAxes, ha="right", va="top", fontsize=8,
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="0.8", alpha=0.9))
axes[0].set_xlim(0.04, 60); axes[1].set_xlim(0.04, 12)
fig.suptitle(f"Figure 2. Distribution of construction-to-total fatal injury rate ratios (primary median {s['median_ratio']:.2f})",
             fontsize=11, y=1.02)
save(fig, "Figure2")

# ---------- Figure 3: stratified median + IQR
rows = []
def add(label, d):
    rows.append((label, d["median"] if "median" in d else d["median_ratio"], d["q1"] if "q1" in d else d["q1_ratio"], d["q3"] if "q3" in d else d["q3_ratio"], d.get("n", d.get("ratio_valid"))))
add("Primary (777 / 77 countries)", s)
for k, lab in [("sensitivity_excl_ratio_gt10", "Excl ratio > 10 (754)"),
               ("sensitivity_excl_total_lt1", "Excl total < 1 (690)"),
               ("sensitivity_excl_ratio_gt10_and_total_lt1", "Excl both (766)"),
               ("sensitivity_excl_industry_zero", "Excl construction = 0 (772)"),
               ("sensitivity_only_reported", "Reported coverage only (698)"),
               ("sensitivity_only_2015_2025", "2015–2025 only (514)")]:
    add(lab, s[k])
add("Coverage: Reported (698)", s["by_coverage"]["Reported"])
add("Coverage: Compensated (32)", s["by_coverage"]["Compensated"])
add("Coverage: Unspecified (46)", s["by_coverage"]["Unspecified"])
add("Income: High (601)", s["by_income_group"]["High income"])
add("Income: Upper middle (154)", s["by_income_group"]["Upper middle income"])
add("Income: Lower middle (20)", s["by_income_group"]["Lower middle income"])
for ind, lab in [("B. Mining and quarrying", "Mining (469)"),
                 ("A. Agriculture; forestry and fishing", "Agriculture (659)"),
                 ("H. Transportation and storage", "Transport (714)"),
                 ("N. Administrative and support service activities", "Admin support (541)"),
                 ("C. Manufacturing", "Manufacturing (746)")]:
    add("Industry: " + lab, res["other_industries_isic4"][ind])
# Use exact values; verify primary
assert abs(rows[0][1] - s["median_ratio"]) < 1e-9
assert abs(rows[0][2] - s["q1_ratio"]) < 1e-9
fig, ax = plt.subplots(figsize=(8.4, 7.4))
y = np.arange(len(rows))[::-1]
for yi, (lab, med, q1, q3, n) in zip(y, rows):
    ax.plot([q1, q3], [yi, yi], color="#4c78a8", lw=1.6, alpha=0.85)
    ax.plot(med, yi, "o", color="#1f4e79", ms=5)
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=8)
ax.axvline(1, color="0.4", ls=":", lw=1.0)
ax.axvline(s["median_ratio"], color="#d62728", ls="--", lw=1.0)
ax.set_xscale("log"); ax.set_xlim(0.45, 15)
ax.set_xlabel("Construction-to-total (or industry-to-total) fatal injury rate ratio (log scale; median, IQR)")
ax.set_title("Figure 3. Median and IQR of rate ratios by sensitivity sample, reporting coverage, income group and industry",
             fontsize=10)
ax.grid(axis="x", alpha=0.25)
save(fig, "Figure3")

# ---------- Figure 4: country medians >=3 years
cs3 = cs[cs["n_years"] >= 3].sort_values("median")
assert len(cs3) == 63
fig, ax = plt.subplots(figsize=(8.8, 7.0))
vals = cs3["median"].values
y = np.arange(len(cs3))
ax.hlines(y, 0.15, vals, color="#9ecae1", lw=1.0)
ax.plot(vals, y, "o", color="#1f4e79", ms=4.2)
ax.set_yticks(y); ax.set_yticklabels([f"{c} ({int(n)})" for c, n in zip(cs3["ref_area.label"], cs3["n_years"])], fontsize=6.5)
ax.set_xscale("log"); ax.set_xlim(0.1, 20)
ax.axvline(1, color="0.4", ls=":", lw=1.0)
ax.axvline(s["median_ratio"], color="#d62728", ls="--", lw=1.0)
ax.set_xlabel("Country median construction-to-total fatal injury rate ratio (log scale)")
ax.set_title(f"Figure 4. Country median ratios among 63 countries with ≥3 ratio-valid years (median 3.27 dashed)", fontsize=10)
ax.grid(axis="x", alpha=0.25)
save(fig, "Figure4")

src = {
    "Figure1": {"source": "results.json; industry_panel_isic4_construction.csv",
                "values": {"total_rows": 851, "total_countries": 89, "con_rows": 790, "con_countries": 80,
                           "pairs": 788, "pair_countries": 79, "ratio_valid": 777, "ratio_countries": 77,
                           "total_zero": 11, "total_zero_countries": 4, "con_zero": 5, "ratio_gt10": 23,
                           "ratio_gt10_countries": 10, "total_lt1": 87, "total_lt1_countries": 20}},
    "Figure2": {"source": "industry_panel_isic4_construction.csv; results.json",
                "n_ratio_valid": int(len(rv)), "n_positive": int(len(pos)), "n_positive_excl_gt10": int(len(pos_ex)),
                "primary_median": float(s["median_ratio"])},
    "Figure3": {"source": "results.json (isic4_construction; other_industries_isic4)",
                "rows": [{"label": r[0], "median": float(r[1]), "q1": float(r[2]), "q3": float(r[3])} for r in rows]},
    "Figure4": {"source": "country_summary_isic4_construction.csv (n_years>=3)",
                "n_countries": int(len(cs3)), "median_min": float(cs3["median"].min()), "median_max": float(cs3["median"].max())},
}
(OUT / "figure_sources.json").write_text(json.dumps(src, ensure_ascii=False, indent=2), encoding="utf-8")
print("figure sources written")
