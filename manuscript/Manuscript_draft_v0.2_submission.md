> **Submission version (v0.2).** Prepared for Industrial Health, 22 December 2026. Unstructured abstract (198 words), 6 keywords, Industrial Health section headings, superscript numeric citations in order of citation, and numbered references in Industrial Health style. Unstructured abstract, numeric citations in order of first citation, 4 tables, figure legends. No causal claims.

# Construction-sector fatal occupational injury rates relative to national all-industry rates: an observational ecological analysis of ILOSTAT economic-activity data from 77 countries, 1998–2025

**Running title:** CONSTRUCTION FATAL INJURY RATES VS ALL INDUSTRIES

**Authors and affiliations:** Chengxuan WANG1)

1) School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

Fatal occupational injuries concentrate in high-risk industries such as construction, but cross-national comparisons are limited by heterogeneous reporting and denominators. We analysed public ILOSTAT country-year data on fatal occupational injury rates per 100,000 workers by economic activity for 1998–2025. In each country-year we divided the construction-sector rate by the all-industry total rate from the same source and reporting metadata. Of 788 paired country-years from 79 countries, 777 country-years from 77 countries had a defined ratio. Median construction-to-total ratio was 3.27 (interquartile range 2.37–4.26; country-cluster bootstrap 95% CI 3.03–3.51); the construction rate exceeded the all-industry rate in 729 of 777 country-years (93.8%). Estimates were similar after excluding ratios above 10 (3.22), excluding total rates below 1 per 100,000 (3.24), and restricting to Reported coverage (3.34). Median ratios were 3.34 for Reported, 3.00 for Compensated and 1.99 for Unspecified coverage. Ratios were above 1 for mining (4.90) and agriculture (3.40) and near 1 for manufacturing (0.95). Median country ratios ranged from 0.12 to 12.00 among 63 countries with at least 3 years. Reported construction fatal injury rates were about three times national all-industry rates across countries, with variation by coverage and country; these ecological ratios do not identify individual risk.

**Key words:** Occupational injuries, Construction industry, Fatal injuries, Cross-national comparison, ILOSTAT, Surveillance

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related ill health. Global estimates have attributed about 2.3 million deaths annually to work, of which approximately 0.3 million are linked to occupational injuries [1]. Reported injury statistics are the main instrument through which countries monitor this burden, yet what they count and how completely they count it vary widely. National recording systems differ in the events included, the minimum absence threshold, the denominator used to convert counts into rates, and the coverage of workers or insured persons [2–4].

Industry differences are a consistent feature of occupational injury statistics. Comparisons based on comparable vital records in the United States, Australia and New Zealand found that agriculture, forestry and fishing, mining, and construction carried the highest fatal injury rates [2]. A harmonised comparison of Korea and the United States reported the same ordering of high-risk industries in both countries [3], and a three-country comparison of the construction industry documented differences in fatal injury profiles between the United States, Korea and China [4]. Cross-national comparisons of construction fatality rates also depend on the conditions used to calculate rates: when six countries were compared under equivalent evaluation conditions, the ranking of national construction fatality rates changed substantially relative to comparisons based on national data [5].

These findings indicate that cross-country differences in industry-specific rates combine at least three components: differences in underlying hazard and exposure, differences in how industries and workers are classified, and differences in reporting and denominator practice. Analyses of ILOSTAT indicators have shown that national injury indicators are sensitive to under-reporting of non-fatal injuries and to reporting-system characteristics [6], and a 46-country panel of national fatal injury rates examined economic development, sectoral employment structure and informality as correlates of national totals [7]. Studies using national registries have described industry-specific fatal injury patterns within single countries, including higher work-related fatality rates in the construction sector among foreign workers in Korea [8], barriers to occupational safety and health among foreign construction workers in Korea and Japan [9], and injury patterns within the transportation sector in Japan [10]. A multi-country quantification of how construction-sector fatal injury rates compare with national all-industry rates within the same country-year, and how that comparison varies by reporting metadata and across countries, has not been reported in the peer-reviewed literature. The present study describes this comparison using public ILOSTAT economic-activity data and makes no claim of causal identification.

This study therefore asked: (i) in the same country-year and reporting metadata, how does the officially published fatal occupational injury rate in construction compare with the all-industry total rate; (ii) how does the construction-to-total ratio vary across reporting-coverage categories, denominator types, calendar periods and World Bank income groups; and (iii) how wide is the variation in the ratio across countries and across other industries. The analysis is descriptive and exploratory.

---

## 2. SUBJECTS AND METHODS

### 2.1 Study design and data source

This is an observational ecological analysis of an unbalanced country-year panel of aggregate published statistics. All data were obtained from ILOSTAT, the International Labour Organization central statistics database [11], through the public ILOSTAT R API. The analysis used the indicator "Fatal occupational injuries per 100'000 workers by economic activity" (INJ_FATL_ECO_RT_A), a local copy of which was downloaded on 18 December 2026. The file comprised 37,587 rows, of which 37,557 had a non-missing observed rate, covering 135 countries or territories for 1969–2025 and five industry classification systems: Aggregate, Broad sector, ISIC-Rev.2, ISIC-Rev.3.1 and ISIC-Rev.4.

The primary classification system was ISIC-Rev.4 (1998–2025), which provides a specific category for construction (F. Construction) and a Total category at the same level of classification. The primary comparison was between F. Construction and Total within the same country-year. We also analysed other ISIC-Rev.4 industries (A. Agriculture, forestry and fishing; B. Mining and quarrying; C. Manufacturing; H. Transportation and storage; N. Administrative and support service activities) and repeated the construction analysis using the Aggregate classification (1969–2025) as a sensitivity analysis across classification systems. The study is reported in line with the STROBE statement for observational studies [12].

### 2.2 Sample construction and ratio definition

Within ISIC-Rev.4, the Total category contributed 851 country-years from 89 countries and F. Construction contributed 790 country-years from 80 countries. Inner joining on country and year produced 788 paired country-years from 79 countries in which both the total rate and the construction rate were available. In all 788 pairs the total and construction rows shared the same `source.label`, the same `note_indicator.label` and the same `note_source.label`; the paired rates therefore differ only in the industry classification of cases and workers within one national reporting series.

For each paired country-year i, the construction-to-total rate ratio was defined as:

- Ratio_i = (construction fatal injury rate per 100,000 workers_i) / (total fatal injury rate per 100,000 workers_i)

A ratio above 1 indicates that the officially published fatal injury rate was higher in construction than in all industries combined in the same country-year. The ratio is a within-country-year ecological quantity; it is not an individual risk ratio and does not compare absolute rates between countries. When the total rate was zero (11 paired country-years from four countries or territories), the ratio was undefined and those pairs were excluded from ratio summaries. When the construction rate was zero while the total rate was positive (five country-years from five countries or territories), the ratio was retained as zero and flagged.

### 2.3 Coding of reporting coverage, denominators and other metadata

ILOSTAT indicator notes contain free-text clauses describing the coverage of occupational injuries and the type of rate (denominator). We parsed `note_indicator.label` into key-value clauses separated by vertical bars and coded only explicitly stated terms; missing terms were coded Unspecified and were not inferred from country, year or source. Coverage of occupational injuries was coded as Reported injuries, Compensated injuries, other explicit restricted or nonstandard definitions, or Unspecified. Type of rate was coded as workers employed, employees, persons insured, workers exposed to risk, full-time equivalents, or unspecified. We also recorded whether the type of cases included commuting accidents and whether it included occupational disease.

Country income groups were obtained from the World Bank country and lending-group metadata through the World Bank API on 22 December 2026 [13]. Countries were assigned to High income, Upper middle income, Lower middle income, Low income or Not classified (territories not listed in the World Bank list). Calendar period was grouped into 1998–2014 and 2015–2025.

### 2.4 Statistical analysis

All analyses were unweighted and descriptive. We summarised the construction-to-total ratio with the median, interquartile range (IQR), mean and geometric mean of positive ratios, and the proportion of country-years with a ratio above 1, equal to 1, below 1 or equal to 0. Uncertainty of the median ratio and of the proportion above 1 was described with a country-cluster bootstrap (2,000 resamples of countries with replacement, seed 20261222), which accounts for repeated country-year observations without assuming independence across years within a country. No hypothesis tests or causal models were fitted; the data are an unbalanced panel of published aggregate rates and the aim is description.

We stratified the ratio by reporting coverage, denominator type, World Bank income group, calendar period, inclusion of commuting accidents and inclusion of occupational disease. We assessed robustness by re-summarising the ratio after excluding country-years with a ratio above 10, after excluding country-years with a total rate below 1 per 100,000, after excluding both, after excluding construction-zero country-years, after restricting to country-years with an explicitly stated denominator or to explicitly Reported coverage, after restricting to country-years where all six ISIC-Rev.4 industries and Total were available (complete-industry sample), and after restricting to 2015–2025. The thresholds used for these sensitivity analyses were specified during data preparation after inspection of the data and were not pre-registered. Anomalous country-years and zero values were listed in the supplementary anomaly table and retained in the primary descriptive sample unless the ratio was undefined.

For other ISIC-Rev.4 industries, the same pairing procedure with Total was used to compute industry-to-total ratios. For the Aggregate classification, the same construction-versus-total analysis was repeated across 1969–2025. Country-level summaries were computed by taking each country's median ratio across its contributing years; to limit the influence of single-year observations, country summaries were also examined among countries contributing at least 3 ratio-valid years.

### 2.5 Study size, bias and missing data

We included all paired country-years meeting the criteria described above; no a priori sample size or power calculation was performed. The primary ratio sample comprised 777 country-years from 77 countries. Potential sources of bias include measurement differences across reporting systems, denominator and reference-population differences, and misclassification arising from rate production; same-country-year and same-metadata pairing reduces, but does not eliminate, these differences. In the 788 paired country-years, 44 (5.6%) had a missing `note_indicator.label`; among the 777 ratio-valid country-years, the rate denominator type was unspecified for 721 (92.8%) and explicitly stated for 56 (7.2%), coverage was unspecified for 46 (5.9%), and income group composition was dominated by high-income countries. No values were imputed.

---

## 3. RESULTS

### 3.1 Sample characteristics and reporting metadata

The ISIC-Rev.4 Total series contained 851 country-years from 89 countries and the F. Construction series contained 790 country-years from 80 countries. Pairing yielded 788 country-years from 79 countries (1998–2025), with identical source and indicator notes in all 788 pairs. After excluding 11 country-years with a total rate of zero, the primary ratio sample comprised 777 country-years from 77 countries (Table 1).

Among the 788 paired country-years, coverage was Reported injuries for 705 (89.5%), Compensated injuries for 33 (4.2%), other explicit definitions for 1 (0.1%) and Unspecified for 49 (6.2%). In the 777 ratio-valid country-years, the rate denominator was unspecified for 721 (92.8%); where stated, denominators were employees (26), workers employed (20), persons insured (9) and workers exposed to risk (1). Commuting accidents were included for 234 ratio-valid country-years (30.1%), excluded or not stated for 213 (27.4%) and unspecified for 330 (42.5%). Occupational disease was included for 77 country-years (9.9%).

By World Bank income group, the 777 ratio-valid country-years comprised 601 (77.3%) from 46 high-income countries, 154 (19.8%) from 24 upper-middle-income countries, 20 (2.6%) from 5 lower-middle-income countries and 2 (0.3%) from 2 not-classified territories. No low-income country contributed to the primary ISIC-Rev.4 sample. The 2015–2025 period contributed 514 country-years (66.2%) and 1998–2014 contributed 263 (33.8%).

### 3.2 Construction-to-total rate ratios

Across the 777 ratio-valid country-years from 77 countries, the median construction-to-total fatal injury rate ratio was 3.27 (IQR 2.37–4.26; country-cluster bootstrap 95% CI 3.03–3.51; mean 3.78; geometric mean of positive ratios 3.06). The construction rate exceeded the total rate in 729 of 777 country-years (93.8%; bootstrap 95% CI 90.3–96.6%); 45 country-years (5.8%) had a ratio below 1, including 5 with a construction rate of zero, and 3 country-years (0.4%) had a ratio of exactly 1 (Table 2). A ratio above 10 was present in 23 country-years (3.0%) from 10 countries, and a total rate below 1 per 100,000 was present in 87 country-years (11.2%) from 20 countries. The highest ratios occurred in country-years with low total rates: Sri Lanka in 2019 (ratio 42.58; total rate 0.98 per 100,000), Guatemala in 2022 (37.79; 0.14), Sri Lanka in 2021 (27.46), 2020 (27.25) and 2023 (21.38), and Malta in 2021 (17.02).

### 3.3 Sensitivity analyses

After excluding 23 country-years with a ratio above 10, the median ratio was 3.22 (IQR 2.34–4.13; n = 754, 76 countries) and 93.6% of country-years had a ratio above 1. Excluding the 87 country-years with a total rate below 1 per 100,000 gave a median of 3.24 (IQR 2.37–4.19; n = 690, 74 countries). Excluding both groups gave a median of 3.24 (IQR 2.37–4.19; n = 766, 76 countries), and excluding the 5 construction-zero country-years gave a median of 3.27 (IQR 2.41–4.27; n = 772, 73 countries). Restricting to country-years with an explicitly stated denominator gave a median of 3.12 (IQR 2.30–4.39; n = 56, 18 countries; 91.1% above 1), and restricting to the complete-industry sample gave a median of 3.11 (IQR 2.41–3.81; n = 343, 57 countries; 93.3% above 1). Restricting to explicitly Reported coverage gave a median of 3.34 (IQR 2.48–4.38; n = 698, 65 countries; 95.3% above 1), and restricting to 2015–2025 gave a median of 3.32 (IQR 2.33–4.48; n = 514, 71 countries; 92.4% above 1) (Table 2).

### 3.4 Reporting coverage, denominator type, income group and period

Median ratios were 3.34 (IQR 2.48–4.38) for Reported coverage (n = 698, 65 countries), 3.00 (IQR 2.40–3.66) for Compensated coverage (n = 32, 11 countries), 1.99 (IQR 1.09–3.02) for Unspecified coverage (n = 46, 13 countries) and 1.00 for the single country-year with other explicit coverage (Table 3). The proportion of country-years with a ratio above 1 was 95.3% for Reported, 90.6% for Compensated and 76.1% for Unspecified coverage. Country-cluster bootstrap 95% CIs for these medians were 3.07–3.61 (Reported), 1.51–7.98 (Compensated) and 1.00–2.98 (Unspecified).

By denominator type, median ratios were 3.75 (IQR 2.94–6.68) for employees (n = 26, 8 countries), 3.27 (IQR 2.40–4.25) for unspecified denominators (n = 721, 74 countries), 2.97 (IQR 2.38–4.12) for workers employed (n = 20, 6 countries), 1.57 (IQR 1.48–2.07) for persons insured (n = 9, 3 countries) and 2.47 for workers exposed to risk (n = 1, 1 country). By income group, median ratios were 3.29 (IQR 2.55–4.21; bootstrap 95% CI 3.00–3.56) in high-income countries (n = 601, 46 countries), 3.34 (IQR 2.29–4.78; 2.48–4.13) in upper-middle-income countries (n = 154, 24 countries), 1.74 (IQR 0.65–2.57; 0.58–2.33) in lower-middle-income countries (n = 20, 5 countries) and 3.32 in the two not-classified country-years. Median ratios were 3.20 (IQR 2.58–3.86; n = 263) in 1998–2014 and 3.32 (IQR 2.33–4.48; n = 514) in 2015–2025. Country-years including commuting accidents had a median ratio of 3.49 (n = 234, 20 countries), compared with 3.12 (n = 213, 37 countries) where commuting was excluded or not stated and 3.21 (n = 330, 30 countries) where it was unspecified. Country-years including occupational disease had a median ratio of 3.12 (n = 77, 13 countries) compared with 3.27 (n = 700, 70 countries) for other country-years.

### 3.5 Other industries and alternative classification system

In ISIC-Rev.4, the median industry-to-total ratio was 4.90 (IQR 2.72–9.72; n = 469, 69 countries) for mining and quarrying, 3.40 (IQR 1.62–6.67; n = 659, 70 countries) for agriculture, forestry and fishing, 3.27 (IQR 2.37–4.26; n = 777, 77 countries) for construction, 2.65 (IQR 1.79–3.52; n = 714, 71 countries) for transportation and storage, 1.01 (IQR 0.63–1.58; n = 541, 63 countries) for administrative and support service activities, and 0.95 (IQR 0.69–1.34; n = 746, 75 countries) for manufacturing (Table 4, Panel A). The proportion of country-years with an industry rate above the total rate was 92.3% for mining, 82.5% for agriculture, 93.8% for construction, 88.9% for transportation and storage, 50.6% for administrative and support services and 44.0% for manufacturing.

In the Aggregate classification (1969–2025), 1,883 country-years from 94 countries were paired and 1,877 from 93 countries had a defined ratio. The median construction-to-total ratio was 2.89 (IQR 2.04–3.82) and 94.9% of country-years had a ratio above 1. The corresponding medians were 2.97 for Reported coverage (n = 1,418, 75 countries), 2.73 for Compensated coverage (n = 369, 30 countries), 3.02 for high-income countries (n = 1,341, 49 countries), 2.60 for upper-middle-income countries (n = 323, 27 countries), 1.92 for lower-middle-income countries (n = 135, 10 countries) and 2.10 for the single low-income country (n = 17).

### 3.6 Cross-country heterogeneity

Country median construction-to-total ratios ranged from 0 to 37.79 across all 77 countries with a defined ratio (country-median IQR 1.92–3.97). Among the 63 countries contributing at least 3 ratio-valid years, the country median ratio ranged from 0.12 to 12.00 (country-median IQR 2.66–4.04) and the country geometric mean ranged from 0.20 to 11.52 (Table 4, Panel B). The highest country median ratios among countries with at least 3 years were in Sri Lanka (12.00; 10 years), Malta (9.57; 15 years), Iceland (9.15; 6 years), Israel (8.10; 10 years) and Greece (7.60; 16 years). The lowest were in Mexico (0.12; 4 years), Turkmenistan (0.29; 5 years), Oman (0.50; 5 years), Panama (0.87; 14 years) and Uzbekistan (1.34; 5 years). Extreme country-year ratios and zero construction rates were concentrated in small territories and country-years with low total rates (Figure 4).

---

## 4. DISCUSSION

In this analysis of ILOSTAT economic-activity data, the officially published fatal occupational injury rate in construction was higher than the national all-industry rate in over nine of ten country-years, with a median construction-to-total ratio of 3.27 across 777 country-years from 77 countries. The finding was stable across sensitivity analyses that excluded extreme ratios, low total rates and construction-zero country-years, and under restriction to 2015–2025. Ratios were similar for Reported and Compensated coverage and lower where coverage was unspecified; they were similar in high-income and upper-middle-income countries and lower in the 20 lower-middle-income country-years. Mining and agriculture also had median ratios above the all-industry total, whereas manufacturing was close to or below the total. Country median ratios varied widely, from 0.12 to 12.00 among countries with at least 3 years.

The higher fatal injury rate in construction is consistent with earlier cross-national and national studies. Comparable vital records from the United States, Australia and New Zealand identified agriculture, mining and construction as the highest-risk industries [2], harmonised data from Korea and the United States showed the same industry ordering [3], and a comparison of construction fatalities in the United States, Korea and China described persistent industry-specific differences [4]. Single-country registry studies included in this study's background also report high fatal injury risk in construction, including among foreign workers in Korea [8], and occupational safety and health barriers reported by foreign construction workers in Korea and Japan [9]. The wider cross-country variation observed here, with country median ratios ranging from about 0.12 to 12.00, indicates that a single multiplier for construction cannot describe all national reporting series.

Differences in reporting practice are one plausible source of variation. Coverage coding showed that explicitly Reported and Compensated series had similar medians (3.34 and 3.00), while series with unspecified coverage had a lower median (1.99) and a lower proportion of ratios above 1 (76.1%). Denominator type also differed: series specifying employees had a median ratio of 3.75, whereas the small number of series specifying persons insured had a median of 1.57. These contrasts should be interpreted cautiously because most country-years (92.8%) had an unspecified denominator and the subgroups are small. Nevertheless, they align with prior ILOSTAT analyses showing that cross-country comparisons of occupational injury indicators are sensitive to under-reporting and reporting-system characteristics [6], that national rates are associated with structural and institutional factors [7], and that construction fatality comparisons can change ranking under equivalent evaluation conditions [5]. Industry-specific studies of national registries, such as an analysis of same-level falls in the transportation sector in Japan [10], illustrate how detailed sector-specific patterns can be documented within national reporting systems; the present study adds a cross-national, same-country-year ratio description using aggregate ILOSTAT data.

Reporting coverage also reflects institutional scope. Compensated series are restricted to workers covered by insurance or compensation schemes, which in many settings excludes informal, self-employed or temporary workers, whereas Reported series are intended to capture notified injuries across a broader workforce. The similar median ratios for Reported and Compensated series (3.34 and 3.00) therefore do not imply equivalent population coverage, and the lower median for series with Unspecified coverage (1.99) may reflect a mixture of heterogeneous reporting practices. ILOSTAT notes do not quantify the share of workers covered by each scheme, so the relation between coverage type and the construction-to-total ratio remains descriptive.

The ratios for other industries should be read alongside their reporting and denominator composition. Mining and agriculture had median ratios above the all-industry total (4.90 and 3.40), consistent with the high-risk industry ordering reported in like-dataset comparisons [2,3]. Manufacturing had a median ratio near 1 (0.95) and a ratio above 1 in 44.0% of country-years; this pattern may reflect a different mix of hazards and reporting thresholds, and the relative contribution of these factors cannot be separated in aggregate data. The Aggregate classification sensitivity analysis produced a median ratio of 2.89, slightly lower than the ISIC-Rev.4 median of 3.27, with a similar proportion of country-years above 1 (94.9% versus 93.8%). Differences between classification systems in industry definitions and in the countries and years covered may contribute to this difference.

### Limitations

This analysis has several limitations. It is an ecological analysis of published aggregate country-year rates without individual-level data, weights, or covariates for time-varying labour-market composition. The ratio is a comparison of official rates within the same country-year and does not estimate individual injury risk or the causal effect of working in construction. The reported rates combine true hazard and exposure differences with reporting practices, denominator definitions and industry classification differences; same-country-year pairing with shared source and metadata reduces but does not remove these differences. Denominator types were unspecified for most country-years, some reporting metadata were missing, and the World Bank income-group classification is time-invariant in this analysis. The primary sample is dominated by high-income countries (77.3% of country-years) and includes no low-income country, so the income-group summaries are descriptive and incomplete. The anomaly thresholds and sensitivity exclusions were specified after data inspection and were not pre-registered, and the extreme ratios in a small number of country-years with low total rates illustrate the influence of short series and small denominators. The country summaries are unweighted and the panel is unbalanced.

### Conclusions

In the main ILOSTAT ISIC-Rev.4 sample of 777 country-years from 77 countries with published rates (1998–2025; no low-income country represented), the officially published fatal occupational injury rate in construction was about three times the national all-industry rate within the same country-year (median ratio 3.27, bootstrap 95% CI 3.03–3.51; 93.8% of country-years above 1). The median ratio was similar across Reported and Compensated coverage and across high-income and upper-middle-income countries, lower where coverage was unspecified, and stable in sensitivity analyses. Cross-country variation in the construction-to-total ratio was wide. These findings characterise reported rates under ILOSTAT economic-activity definitions; explaining them requires harmonised industry-specific surveillance that links fatal injury counts to consistent denominators and reporting coverage.

---

## DECLARATIONS
- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from ILOSTAT; no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** The ILOSTAT indicator files are publicly available at https://rplumber.ilo.org/data/indicator/ (indicator ID INJ_FATL_ECO_RT_A; downloaded 18 December 2026). The derived datasets, analysis and bootstrap scripts, results, figures, codebook and country-level summaries are publicly available at https://github.com/wangchengxuanjunhui/ilostat-construction-fatality-rate-ratios. No individual-level data were used.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** The study is reported in line with STROBE [12]; the completed STROBE checklist is provided as supplementary information.

---

## Tables

### Table 1. Sample construction and reporting metadata for the construction-versus-total comparison, ILOSTAT economic-activity data

**Panel A. Sample construction (ISIC-Rev.4)**

| Step | Country-years | Countries | Notes |
|---|---:|---:|---|
| Total (ISIC-Rev.4) series | 851 | 89 | 1998–2025 |
| F. Construction series | 790 | 80 | 1998–2025 |
| Paired Total and Construction country-years | 788 | 79 | Same source and note_indicator in 788/788 pairs |
| Excluded: total rate = 0 | 11 | 4 | Ratio undefined |
| Primary ratio sample | 777 | 77 | 5 construction-zero country-years retained as ratio 0 |

**Panel B. Reporting metadata in paired country-years (n = 788 pairs)**

| Metadata field | Category | Pairs, n (%) |
|---|---|---:|
| Coverage of occupational injuries | Reported injuries | 705 (89.5) |
| | Compensated injuries | 33 (4.2) |
| | Other explicit | 1 (0.1) |
| | Unspecified | 49 (6.2) |
| Type of rate (denominator) in ratio-valid country-years (n = 777) | Unspecified | 721 (92.8) |
| | Employees | 26 (3.3) |
| | Workers employed | 20 (2.6) |
| | Persons insured | 9 (1.2) |
| | Workers exposed to risk | 1 (0.1) |
| World Bank income group in ratio-valid country-years (n = 777) | High income | 601 (77.3) |
| | Upper middle income | 154 (19.8) |
| | Lower middle income | 20 (2.6) |
| | Not classified | 2 (0.3) |

Notes: Percentages may not sum to 100 because of rounding. Coverage categories were coded from `note_indicator.label`; missing clauses were coded Unspecified and not inferred. World Bank income groups were obtained on 22 December 2026 from the World Bank country and lending-group metadata [13]. Source: results.json (isic4_construction) and industry_panel_isic4_construction.csv.

### Table 2. Distribution of the construction-to-total fatal occupational injury rate ratio and sensitivity analyses, ISIC-Rev.4

| Sample | Country-years / countries | Median ratio (IQR) | Ratio > 1, % |
|---|---:|---:|---:|
| Primary ratio sample | 777 / 77 | 3.27 (2.37–4.26) | 93.8 |
| Excluding ratio > 10 | 754 / 76 | 3.22 (2.34–4.13) | 93.6 |
| Excluding total rate < 1 per 100,000 | 690 / 74 | 3.24 (2.37–4.19) | 93.9 |
| Excluding ratio > 10 and total rate < 1 | 766 / 76 | 3.24 (2.37–4.19) | 93.7 |
| Excluding construction rate = 0 | 772 / 73 | 3.27 (2.41–4.27) | 94.4 |
| Excluding unspecified denominator | 56 / 18 | 3.12 (2.30–4.39) | 91.1 |
| Complete-industry sample (all 6 industries + Total) | 343 / 57 | 3.11 (2.41–3.81) | 93.3 |
| Only explicitly Reported coverage | 698 / 65 | 3.34 (2.48–4.38) | 95.3 |
| Only 2015–2025 | 514 / 71 | 3.32 (2.33–4.48) | 92.4 |

Notes: Ratios are construction-sector fatal injury rate per 100,000 workers divided by the all-industry total rate in the same country-year. Primary sample median 3.27 (country-cluster bootstrap 95% CI 3.03–3.51), mean 3.78, geometric mean of positive ratios 3.06; 729 of 777 country-years (93.8%; bootstrap 95% CI 90.3–96.6%) had a ratio > 1, 45 (5.8%) had a ratio < 1 (including 5 zeros), and 3 (0.4%) had a ratio equal to 1. The post hoc threshold exclusions are exploratory and all flagged country-years remain in the primary sample unless the ratio is undefined. Source: results.json (isic4_construction, sensitivity fields; cluster_bootstrap_ci).

### Table 3. Construction-to-total fatal occupational injury rate ratios by reporting coverage, denominator type and World Bank income group

**Panel A. Coverage, denominator and period**

| Stratum | Country-years / countries | Median ratio (IQR) | Ratio > 1, % |
|---|---:|---:|---:|
| Coverage: Reported | 698 / 65 | 3.34 (2.48–4.38) | 95.3 |
| Coverage: Compensated | 32 / 11 | 3.00 (2.40–3.66) | 90.6 |
| Coverage: Unspecified | 46 / 13 | 1.99 (1.09–3.02) | 76.1 |
| Coverage: Other explicit | 1 / 1 | 1.00 | 0.0 |
| Denominator: Employees | 26 / 8 | 3.75 (2.94–6.68) | 100.0 |
| Denominator: Workers employed | 20 / 6 | 2.97 (2.38–4.12) | 80.0 |
| Denominator: Persons insured | 9 / 3 | 1.57 (1.48–2.07) | 88.9 |
| Denominator: Unspecified | 721 / 74 | 3.27 (2.40–4.25) | 94.0 |
| Denominator: Workers exposed to risk | 1 / 1 | 2.47 | 100.0 |
| Period: 1998–2014 | 263 / 52 | 3.20 (2.58–3.86) | 96.6 |
| Period: 2015–2025 | 514 / 71 | 3.32 (2.33–4.48) | 92.4 |

**Panel B. World Bank income group**

| Income group | Country-years / countries | Median ratio (IQR) | Ratio > 1, % |
|---|---:|---:|---:|
| High income | 601 / 46 | 3.29 (2.55–4.21) | 96.3 |
| Upper middle income | 154 / 24 | 3.34 (2.29–4.78) | 89.0 |
| Lower middle income | 20 / 5 | 1.74 (0.65–2.57) | 60.0 |
| Not classified | 2 / 2 | 3.32 | 50.0 |

Notes: All strata are subgroups of the 777 ratio-valid country-years. Country counts within a stratum count countries contributing at least one country-year to that stratum. Country-cluster bootstrap 95% CIs of median ratios: Reported 3.07–3.61; Compensated 1.51–7.98; Unspecified 1.00–2.98; High income 3.00–3.56; Upper middle income 2.48–4.13; Lower middle income 0.58–2.33. Source: results.json (isic4_construction by_coverage, by_denominator, by_period, by_income_group; cluster_bootstrap_ci_by_group).

### Table 4. Other industries, cross-country heterogeneity and the Aggregate classification

**Panel A. Other ISIC-Rev.4 industries relative to Total**

| Industry | Country-years / countries | Median ratio (IQR) | Ratio > 1, % |
|---|---:|---:|---:|
| B. Mining and quarrying | 469 / 69 | 4.90 (2.72–9.72) | 92.3 |
| A. Agriculture, forestry and fishing | 659 / 70 | 3.40 (1.62–6.67) | 82.5 |
| F. Construction | 777 / 77 | 3.27 (2.37–4.26) | 93.8 |
| H. Transportation and storage | 714 / 71 | 2.65 (1.79–3.52) | 88.9 |
| N. Administrative and support service activities | 541 / 63 | 1.01 (0.63–1.58) | 50.6 |
| C. Manufacturing | 746 / 75 | 0.95 (0.69–1.34) | 44.0 |

**Panel B. Country-level and classification-system summaries**

| Summary | Value |
|---|---|
| Countries with a defined ratio, n | 77 |
| Country median ratio, range (IQR) | 0–37.79 (1.92–3.97) |
| Countries with ≥ 3 ratio-valid years, n | 63 |
| Country median ratio among ≥ 3-year countries, range (IQR) | 0.12–12.00 (2.66–4.04) |
| Country geometric mean ratio among ≥ 3-year countries, range | 0.20–11.52 |
| Aggregate classification: paired country-years / countries | 1,883 / 94 (1969–2025) |
| Aggregate classification: ratio-valid country-years / countries | 1,877 / 93 |
| Aggregate classification: median ratio (IQR); ratio > 1 | 2.89 (2.04–3.82); 94.9% |
| Aggregate classification: Reported coverage median (n = 1,418) | 2.97 |
| Aggregate classification: Compensated coverage median (n = 369) | 2.73 |

Notes: Industry-specific ratios use the same country-year Total rate within ISIC-Rev.4. Country-level summaries are unweighted medians of country-year ratios. Source: results.json (other_industries_isic4, country_summary_ge3years, aggregate_construction).

---

## Figures

Figures 1–4 are provided as 600 dpi PNG and RGB TIFF files in the `figures/` directory. Each figure is cited in the Results.

![Figure 1. Sample construction for the ISIC-Rev.4 construction-versus-total analysis](figures/Figure1.png)

**Figure 1. Sample construction for the ISIC-Rev.4 construction-versus-total analysis.** ISIC-Rev.4 Total (851 country-years, 89 countries) and F. Construction (790 country-years, 80 countries) series were paired into 788 country-years from 79 countries with identical source and indicator notes. Eleven pairs with a total rate of zero were excluded, leaving the primary ratio sample of 777 country-years from 77 countries. Within this sample, 5 country-years had a construction rate of zero, 23 country-years from 10 countries had a ratio above 10, and 87 country-years from 20 countries had a total rate below 1 per 100,000. Source: results.json and industry_panel_isic4_construction.csv.

![Figure 2. Distribution of the construction-to-total fatal occupational injury rate ratio](figures/Figure2.png)

**Figure 2. Distribution of the construction-to-total fatal occupational injury rate ratio.** (A) Histogram of the 772 positive country-year ratios on a log scale; the 5 country-years with a construction rate of zero are not shown. The dotted vertical line marks a ratio of 1 and the solid red line marks the median of all 777 ratio-valid country-years (3.27). (B) Histogram of the 749 positive ratios remaining after excluding 23 country-years with a ratio above 10; the median of this subset is 3.23. Source: industry_panel_isic4_construction.csv and results.json.

![Figure 3. Median and IQR of rate ratios by sensitivity sample, reporting coverage, income group and industry](figures/Figure3.png)

**Figure 3. Median and IQR of rate ratios by sensitivity sample, reporting coverage, income group and industry.** Points show medians and horizontal bars show interquartile ranges; the dotted vertical line marks ratio 1 and the dashed red line marks the primary median (3.27). Rows include sensitivity samples, reporting-coverage categories, World Bank income groups and other ISIC-Rev.4 industries vs Total. Numbers in parentheses are country-years. Source: results.json.

![Figure 4. Country median ratios among 63 countries with at least 3 ratio-valid years](figures/Figure4.png)

**Figure 4. Country median ratios among 63 countries with at least 3 ratio-valid years.** Countries are ordered by country median ratio on a log scale; numbers in parentheses are ratio-valid years per country. The dotted vertical line marks ratio 1 and the dashed red line marks the primary median (3.27). Source: country_summary_isic4_construction.csv (n_years >= 3).

---

## References

1. Takala J, Hämäläinen P, Saarela KL, Yun LY, Manickam K, Jin TW, Heng P, Tjong C, Kheng LG, Lim S, Lin GS (2014) Global estimates of the burden of injury and illness at work in 2012. J Occup Environ Hyg **11**, 326–337.
2. Feyer AM, Williamson AM, Stout N, Driscoll T, Usher H, Langley JD (2001) Comparison of work related fatal injuries in the United States, Australia, and New Zealand: method and overall findings. Inj Prev **7**, 22–28.
3. Ahn YS, Bena JF, Bailer AJ (2004) Comparison of unintentional fatal occupational injuries in the Republic of Korea and the United States. Inj Prev **10**, 199–205.
4. Choi SD, Guo L, Kim J, Xiong S (2019) Comparison of fatal occupational injuries in construction industry in the United States, South Korea, and China. Int J Ind Ergon **71**, 64–74.
5. Shim Y, Jeong J, Jeong J, Lee J, Kim Y (2022) Comparative analysis of the national fatality rate in construction industry using time-series approach and equivalent evaluation conditions. Int J Environ Res Public Health **19**, 2312.
6. Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health **15**, 2856.
7. Isik V (2026) Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024. Saf Health Work **17**, 521–529.
8. Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health (advance online publication). https://doi.org/10.2486/indhealth.2026-0087
9. Shin WH, Lee KS, Moon CS (2026) Perceptions of occupational safety and health among foreign construction workers in South Korea: a comparative analysis with Japan. Ind Health **64**, 411–420.
10. Muzembo BA, Hayashi C, Okano T, Toyoda H (2026) Fractures from same-level falls among workers in the transportation sector: a retrospective analysis of the national open database of occupational injuries in Japan. Ind Health **64**, 310–317.
11. International Labour Organization. ILOSTAT: Fatal occupational injuries per 100'000 workers by economic activity (INJ_FATL_ECO_RT_A) [data file]. https://rplumber.ilo.org/data/indicator/. Accessed December 18, 2026.
12. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457.
13. World Bank. World Bank Country and Lending Groups [online database]. https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups (accessed December 22, 2026).