# ilostat-construction-fatality-rate-ratios

Analysis code and derived results for an observational ecological analysis of construction-sector fatal occupational injury rates relative to national all-industry rates using ILOSTAT economic-activity data (ISIC-Rev.4, 1998–2025).

## Study summary

- Data: ILOSTAT indicator `INJ_FATL_ECO_RT_A` (Fatal occupational injuries per 100'000 workers by economic activity), downloaded 18 December 2026 from the public ILOSTAT R API (https://rplumber.ilo.org/data/indicator/).
- Primary comparison: ISIC-Rev.4 F. Construction vs Total within the same country-year and the same source/indicator notes. 788 paired country-years / 79 countries; 777 ratio-valid country-years / 77 countries after excluding 11 pairs with total rate 0; 5 construction-zero country-years retained as ratio 0.
- Primary result: median construction-to-total ratio 3.27 (IQR 2.37–4.26; country-cluster bootstrap 95% CI 3.03–3.51), 729/777 (93.8%) above 1.
- World Bank income groups downloaded 22 December 2026 from the World Bank country API (`_cache/wb_country.json`).

## Repository contents

- `code/build_industry_panel.py` — parsing, pairing, coverage/denominator/income coding, descriptive results; outputs derived CSVs and `results.json`.
- `code/bootstrap_ci.py` — country-cluster bootstrap for the primary median and proportion >1 (2,000 resamples, seed 20261222).
- `code/bootstrap_ci_groups.py` — country-cluster bootstrap CIs for coverage and income-group medians.
- `code/make_figures.py` — Figures 1–4 (PNG/TIFF 600 dpi) and `figure_sources.json`.
- `code/stage1_industry_counts.py` — stage-1 data coverage and pairing counts.
- `results/` — derived panels (`industry_panel_isic4_construction.csv`, `industry_panel_aggregate_construction.csv`), country summary, anomaly list, `results.json`, `bootstrap_ci.json`.
- `figures/` — Figures 1–4 (600 dpi PNG), `figure_sources.json`.
- `docs/` — data dictionary, analysis plan, results summary, STROBE checklist.
- `manuscript/Manuscript_draft_v0.2_submission.md` — submission manuscript (Industrial Health format).

## Reproducing

1. Place the ILOSTAT indicator file `INJ_FATL_ECO_RT_A.csv` in a local cache path and update `SRC` in `code/build_industry_panel.py` if needed.
2. Run `python code/build_industry_panel.py`, `python code/bootstrap_ci.py`, `python code/bootstrap_ci_groups.py`, `python code/make_figures.py`.
3. The `_cache/wb_country.json` World Bank metadata is included for income-group coding.

## Data availability

ILOSTAT indicator files are publicly available from the International Labour Organization. This repository contains derived aggregate data, analysis code and results only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968.
