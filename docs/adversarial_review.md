# 独立对抗自审（Gate B）— ILOSTAT industry manuscript v0.1

- Date: 2026-12-22
- Reviewer: external model `deepseek-v4-pro` via configured LLM channel (independent of writing/analysis)
- Reviewed: `Manuscript_draft_v0.1.md` (abstract, methods, results, discussion, no references/declarations sent), with key numerical results provided verbatim from stage-2 `results.json`.
- Output preserved below verbatim.

## Reviewer verdict

**Major revision** (before submission).

## Answers to the four gate questions

1. **Contribution in one sentence, does evidence support it?** The study provides a descriptive cross-national benchmark that construction fatal occupational injury rates are typically about 3.3-fold higher than all-industry rates within the same country-year (median 3.27, IQR 2.37–4.26, >1 in 93.8%), based on 777 ILOSTAT country-years from 77 countries. Evidence supports this as a descriptive summary of available ILOSTAT data, but not as a globally representative estimate because of absent low-income countries, heterogeneous denominators and reporting/compensation biases.
2. **Improvement over simplest benchmark and adequacy of main table comparison?** It improves on "construction is high-risk" or national rankings by using the within-country-year all-industry rate as denominator and providing a scale of excess, distribution, percentages >1, and sensitivity by coverage, denominator and income. The main-table comparison is only partly adequate: unweighted medians treat heterogeneous country-years equally, repeated observations are not addressed, no confidence intervals are shown, and 92.8% of denominators are unspecified, so point estimates are indicative rather than robust. Cross-industry comparison may reflect different sample composition.
3. **Any conclusions exceeding evidence?** The manuscript is mostly descriptive and avoids causal claims. However, any conclusion implying a global 3.3-fold excess, sector ranking, or a lower-middle-income ratio of 1.74 would exceed evidence because lower-middle-income rests on only 5 countries/20 pairs, no low-income data exist, and denominator/source heterogeneity is substantial. Post hoc anomaly thresholds should not be presented as validated cut-offs.
4. **Would Industrial Health send it for review and what would reviewers demand?** Likely sent for external review because the topic and ILOSTAT-based international comparison fit the journal's scope, reviewers would likely demand major strengthening before acceptance.

## Reviewer P0/P1/P2 items

- **P0**: pre-specify inclusion/exclusion, source/note matching and zero handling, report sample counts per country, coverage and denominator. Address repeated country-year observations with cluster-robust/bootstrap CIs or mixed models, report 95% CI for primary median ratio. Add sensitivity analyses excluding denominator-unspecified, total<1, construction=0, ratio>10, justify post hoc anomaly thresholds or move them to supplementary. Restrict conclusions to available 77 countries/reporting systems, explicitly noting no low-income coverage.
- **P1**: present country-level medians and heterogeneity, compare construction with other sectors using identical sample restrictions with N and CIs, explore coverage/denominator/income heterogeneity with meta-regression or random-effects summaries, discuss compensated vs reported and informal-sector implications.
- **P2**: provide data/code availability and a STROBE-like checklist, improve figure/table legends and clarify zero/outlier handling, justify/reduce self-citations (note: global rule 20 requires 2–3 target-journal self-citations, three topical Industrial Health articles are retained).

## Response and revision actions (v0.2)

- Added country-cluster bootstrap (2,000 resamples of countries, seed 20261222): primary median 3.27 (95% CI 3.03–3.51), proportion >1 93.8% (95% CI 90.3–96.6%), and subgroup bootstrap CIs for coverage and income.
- Added sensitivity analyses for explicitly stated denominator (n = 56, 18 countries, median 3.12, 91.1% >1) and complete-industry sample (n = 343, 57 countries, median 3.11, 93.3% >1), all thresholds explicitly described as post hoc exploratory, anomaly list moved to supplementary Table S2 and retained in primary sample unless ratio undefined.
- Clarified repeated-observation handling (cluster bootstrap, no mixed models because descriptive) and stated per-country data in supplementary Table S1.
- Restricted abstract/conclusion wording to 77 countries with published ILOSTAT series and explicitly stated no low-income coverage.
- Added a discussion paragraph on Compensated schemes covering insured/formal workers, informal-sector exclusion, and why similar Reported/Compensated medians do not imply identical population coverage.
- All analyses remain unweighted descriptive, no causal or global-excess claims.
