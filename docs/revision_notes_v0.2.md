# Revision notes v0.1 → v0.2 (ILOSTAT industry manuscript)

- Date: 2026-12-22
- Input: `Manuscript_draft_v0.1.md` (kept unchanged)
- Output: `Manuscript_draft_v0.2.md`

## Changes

1. Title-page banner updated to v0.2 (revised after independent adversarial review).
2. Abstract (now 198 words, ≤200): added country-cluster bootstrap 95% CI 3.03–3.51 for the median, retained all original numbers.
3. Methods 2.4: added country-cluster bootstrap (2,000 resamples, seed 20261222) for median and proportion >1, added sensitivity definitions for explicit denominator and complete-industry sample, clarified post hoc exploratory thresholds and retained anomalies in primary sample unless ratio undefined.
4. Methods 2.5: clarified 44/788 pairs missing note, denominator unspecified 721/777 (92.8%) and explicitly stated 56 (7.2%).
5. Results 3.2: added bootstrap CI for median and proportion >1, added sensitivity results for explicit denominator (3.12, 2.30–4.39, n=56/18, 91.1%) and complete-industry sample (3.11, 2.41–3.81, n=343/57, 93.3%).
6. Results 3.4: added bootstrap CIs for coverage strata (Reported 3.07–3.61, Compensated 1.51–7.98, Unspecified 1.00–2.98) and income groups (High 3.00–3.56, Upper middle 2.48–4.13, Lower middle 0.58–2.33).
7. Discussion: added paragraph on Compensated vs Reported institutional scope and informal-sector implications.
8. Conclusions: explicitly restricted to 77 countries with published rates and noted no low-income country represented, added bootstrap CI.
9. Table 2: added explicit-denominator and complete-industry sensitivity rows, note updated with bootstrap CIs and post hoc caveat.
10. Table 3 note: added bootstrap CIs of medians.
11. No changes to raw data, primary sample definition, primary estimate, or reference list.

## Quality gates after revision

- `writing_check.py`: pass.
- `gate_text.py`: FAIL 0 / WARN 0.
- `writing-gate.py`: PASS_WITH_WARN (AI rate 63.5, low, 2 defensive hits, 0 AI-phrase hits, long-sentence alerts only).
- Gate B adversarial review: completed before revision (see `对抗自审_v01.md`), P0/P1 addressed in v0.2.
