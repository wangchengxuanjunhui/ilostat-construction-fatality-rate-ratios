# 阶段 2 结果：ILOSTAT 行业维度致死性职业伤害率（建筑 vs 总率）

> 2026-12-22｜数据：INJ_FATL_ECO_RT_A.csv，脚本：build_industry_panel.py，全部数值见 results.json。

## 1. 主样本（ISIC-Rev.4，Construction vs Total）

- 配对 788 国年/79 国（1998–2025），同 source/同 note_indicator/同 note_source 均 788/788（同口径）。
- 可计算率比 777 国年/77 国（11 对 total=0 排除，另有 5 对 construction=0 保留 ratio=0）。
- 率比中位 **3.27**（IQR 2.37–4.26，mean 3.78，正值几何均值 3.06），**93.8%** 国年 >1（777 中 729），<1 为 45 国年（5.8%，含 5 个 0），无率为 1 的国年，>10 的 23 国年（3.0%）。
- 主配对 `note_indicator` 缺失 44 对，`obs_status` Unreliable 0 对。

## 2. 敏感性（主样本内）

| 子集 | n/国家 | 中位 (IQR) | >1 比例 |
|---|---:|---:|---:|
| 排除 ratio>10 | 754/76 | 3.22 (2.34–4.13) | 93.6% |
| 排除 total<1 | 690/74 | 3.24 (2.37–4.19) | 93.9% |
| 排除 ratio>10 且 total<1 | 766/76 | 3.24 (2.37–4.19) | 93.7% |
| 排除 construction=0 | 772/73 | 3.27 (2.41–4.27) | 94.4% |
| 仅 Reported coverage | 698/65 | 3.34 (2.48–4.38) | 95.3% |
| 仅 2015–2025 | 514/71 | 3.32 (2.33–4.48) | 92.4% |

## 3. 报告口径分层

- Coverage：Reported 3.34 (2.48–4.38)，n=698/65 国，Compensated 3.00 (2.40–3.66)，n=32/11 国，Unspecified 1.99 (1.09–3.02)，n=46/13 国，Other explicit n=1。
- 分母类型：Unspecified 3.27 (n=721/74 国，占 92.8%)，Employees 3.75 (n=26/8)，Workers employed 2.97 (n=20/6)，Persons insured 1.57 (n=9/3)，Workers exposed to risk 2.47 (n=1/1)。
- 通勤事故：含通勤 3.49 (n=234/20 国)，不含/未述 3.12 (n=213/37)，未说明 3.21 (n=330/30)。
- 职业病：含职业病 3.12 (n=77/13)，未述/其他 3.27 (n=700/70)。

## 4. 收入组（World Bank 现分组）

| 收入组 | n/国家 | 中位 (IQR) | >1 比例 |
|---|---:|---:|---:|
| High income | 601/46 | 3.29 (2.55–4.21) | 96.3% |
| Upper middle income | 154/24 | 3.34 (2.29–4.78) | 89.0% |
| Lower middle income | 20/5 | 1.74 (0.65–2.57) | 60.0% |
| Not classified | 2/2 | 3.32 | 50.0% |

低收入国家在主样本无记录（仅 Aggregate 体系有 1 国 17 行），样本以高收入国家为主（601/777=77.3%），收入组比较仅作描述。

## 5. 其他行业（ISIC-Rev.4 同口径，率比=行业/总率）

| 行业 | n/国家 | 中位 (IQR) | >1 比例 |
|---|---:|---:|---:|
| B. Mining and quarrying | 469/69 | 4.90 (2.72–9.72) | 92.3% |
| A. Agriculture, forestry and fishing | 659/70 | 3.40 (1.62–6.67) | 82.5% |
| F. Construction | 777/77 | 3.27 (2.37–4.26) | 93.8% |
| H. Transportation and storage | 714/71 | 2.65 (1.79–3.52) | 88.9% |
| N. Administrative and support service activities | 541/63 | 1.01 (0.63–1.58) | 50.6% |
| C. Manufacturing | 746/75 | 0.95 (0.69–1.34) | 44.0% |

## 6. 国家间异质性

- 77 个国家中位率比范围 0–37.79（IQR 1.92–3.97），≥3 年数据的 63 国中位 IQR 2.66–4.04，范围 0.12–12.00，几何均值范围 0.20–11.52。
- ≥3 年国家最高 5：Sri Lanka 12.00（10 年）、Malta 9.57（15）、Iceland 9.15（6）、Israel 8.10（10）、Greece 7.60（16），最低 5：Mexico 0.12（4）、Turkmenistan 0.29（5）、Oman 0.50（5）、Panama 0.87（14）、Uzbekistan 1.34（5）。
- 平均 rate_total<1 的 87 国年中小国/领地居多，11 个极端低 total 且高 ratio 的国年（Sri Lanka 2019–2023、Guatemala 2022 等）在异常清单中单列，不擅自剔除主分析而用敏感性呈现。

## 7. 分类体系敏感性（Aggregate 分类）

- Aggregate Construction vs Total：1,883 对/94 国（1969–2025），可算率比 1,877/93 国，中位 **2.89**（IQR 2.04–3.82），94.9% >1，n_total_zero=6、n_ratio_gt10=43。
- Coverage：Reported 2.97 (n=1,418/75 国)、Compensated 2.73 (n=369/30)、Unspecified 2.50 (n=87/22)、Other 2.51 (n=3/2)。
- 收入组：High 3.02 (n=1,341/49 国)、Upper middle 2.60 (n=323/27)、Lower middle 1.92 (n=135/10)、Low 2.10 (n=17/1)、Not classified 2.22 (n=61/6)。

## 8. 异常国年清单（主样本，明细见 anomaly_list_isic4_construction.csv）

- total=0：11 对（Colombia 2017、French Guiana 2014、Monaco 2025、Saint Vincent 2000–2007 等，ratio 无定义，排除率比）。
- construction=0 且 total>0：5 对（Bahrain 2020、Guadeloupe 2014、Oman 2022、Seychelles 2018、Saint Vincent 2008）。
- ratio>10：23 对，最极高为 Sri Lanka 2019（42.58，total 0.98）、Guatemala 2022（37.79，total 0.14）、Sri Lanka 2021/2020（27.46/27.25）、Malta 2021（17.02）、Egypt 2024（16.86）。
- total 在 (0,1)：87 对，其中同时 ratio>10 的 11 对列为极端口径可疑（未证实为错误，仅标记灵敏度）。
- 主配对 obs_status Unreliable：0 对。

## 9. 解读边界

- 主率比为官方已发布率的同国年比值，不识别真实个体风险或行业风险，分母类型 92.8% 未明示，覆盖率/参考人群不完整，国家构成以高收入国家为主（77.3%）。
- 行业排序中采矿、农业、建筑高于总率，制造与行政支持约等于或低于总率，只作描述，不作因果或“首次”声称。
- 下一步：阶段 3 据本结果写英文初稿（按探索性跨国描述定位，引用阶段 1 查新邻近文献），先按 Industrial Health 格式，补 2–3 条本刊自引，再走门禁与投稿。
