# 数据字典：ILOSTAT 行业维度致死性职业伤害率（阶段 2）

## 原始数据

- 文件：`_src/cluster/paper-radar/_cache/INJ_FATL_ECO_RT_A.csv`（ILOSTAT 指标 `INJ_FATL_ECO_RT_A`，Fatal occupational injuries per 100'000 workers by economic activity）
- 规模：37,587 行，非空 `obs_value` 37,557 行，135 个国家/地区，1969–2025，5 套行业分类（Aggregate、Broad sector、ISIC-Rev.2、ISIC-Rev.3.1、ISIC-Rev.4）
- 关键字段：`ref_area.label`（国家/地区）、`source.label`（数据来源）、`indicator.label`、`classif1.label`（分类体系:行业）、`time`（年）、`obs_value`（率/10 万工人）、`obs_status.label`、`note_classif.label`、`note_indicator.label`、`note_source.label`
- 派生：`system`=从 `classif1.label` 提取括号内分类体系，`ind`=冒号后行业名

## 派生变量（build_industry_panel.py）

| 变量 | 定义/编码 |
|---|---|
| `rate_total` | 同国年 Total 行业率/10 万 |
| `rate_industry` | 同国年目标行业率/10 万（主分析 F. Construction） |
| `ratio` | `rate_industry / rate_total`，`rate_total=0` 记为缺失，`rate_industry=0` 且 total>0 时 ratio=0 |
| `log_ratio` | `ln(ratio)`，ratio≤0 为缺失 |
| `coverage` | 解析 `note_indicator.label` 中 "Coverage of occupational injuries" 条款：Reported／Compensated／Other explicit／Unspecified |
| `denominator` | 解析 "Type of rate" 条款：Workers employed／Employees／Persons insured／Workers exposed to risk／Full-time equivalents／Unspecified，未明示者归类 Unspecified |
| `commuting` | 解析 "Type of cases of occupational injuries" 是否含 "commuting"：Includes commuting／Excludes/not stated／Unspecified |
| `occupational_disease` | 是否含 "occupational disease"：Includes／Not stated/other |
| `income_group` | World Bank 收入组（High／Upper middle／Lower middle／Low income），源 `_cache/wb_country.json`（2026-12-22 下载 API `api.worldbank.org/v2/country`），12 个 ILOSTAT 国家名用别名映射（如 Türkiye→Turkiye、Slovakia→Slovak Republic 等），French Guiana、Guadeloupe、Réunion 非 WB 国家，记 Not classified |
| `same_source` / `same_note_indicator` / `same_note_source` | Total 与目标行业同国年的来源/指标注记/来源注记是否完全一致 |
| `period` | 2015–2025 vs 1998–2014（仅 ISIC-Rev.4） |
| `flag_total_zero` | `rate_total = 0` |
| `flag_industry_zero` | `rate_total > 0` 且 `rate_industry = 0` |
| `flag_total_lt1` | 0 < `rate_total` < 1（每 10 万） |
| `flag_ratio_gt10` | `ratio > 10` |
| `flag_extreme_low_total` | `rate_total < 1` 且 `ratio > 10` |
| `flag_obs_unreliable` | 任一行的 `obs_status.label` 为 Unreliable |
| `flag_industry_lt_total` | `ratio < 1` |

## 配对完整性与校验

- 主分析 ISIC-Rev.4 Total 与 F. Construction 共 **788 对/79 国**（1998–2025），配对行同 source 788/788、同 note_indicator 788/788、同 note_source 788/788（同国年同口径配对）。
- 主配对中 `note_indicator.label` 缺失 44 对（覆盖/分母均记 Unspecified）。
- 主配对 `obs_status.label` 全部为空（Unreliable=0），全表 54 条 Unreliable 均在其他体系/行业。
- 其他行业与 Total 配对时同样按国家+年份内连接，跨体系不混合。
