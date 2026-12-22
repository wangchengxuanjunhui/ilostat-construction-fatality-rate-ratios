# 分析计划：ILOSTAT 行业维度致死性职业伤害率跨国描述（阶段 2）

> 2026-12-22｜round-003 候选 2｜阶段 1 判 CONDITIONAL GO，本阶段按“同口径配对率比 + 报告口径分层 + 异常国年清单”细化。

## 1. 研究定位

观察性、生态学、国家—年配对描述分析，不估计个体风险、不做因果推断、不做显著性宣称。主结局与暴露在同一国家—年、同一数据来源与指标注记下配对（同口径配对可部分抵消分母/覆盖定义差异）。

## 2. 分析样本与主指标

- **主样本**：ISIC-Rev.4 分类中 Total 与 F. Construction 均有非空率的国家—年（788 国年/79 国，1998–2025），计算 `ratio = rate_construction / rate_total`。`rate_total=0` 的 11 对无法计算率比，排除出率比描述，`rate_construction=0` 且 total>0 的 5 对保留 ratio=0 并标记。
- **主指标**：同国年建筑业/总率比的中位数、IQR、几何均值（仅正值）、率比>1 比例。
- **次要指标**：ISIC-Rev.4 其他行业与 Total 的同国年率比（Agriculture、Mining and quarrying、Manufacturing、Transportation and storage、Administrative and support service activities），Aggregate 分类的 Construction/Total 长时段率比作为分类体系敏感性。
- **分层**：coverage（Reported/Compensated/Other explicit/Unspecified）、分母类型、收入组（World Bank）、时期（1998–2014 vs 2015–2025）、是否含通勤事故、是否含职业病。

## 3. 异常/零值规则（数据检查后确定，未预注册）

1. `rate_total=0`：ratio 无定义，排除率比摘要（11 对）。
2. `rate_industry=0` 且 total>0：保留 ratio=0 入主描述，并做排除敏感性（5 对）。
3. `ratio>10`（23 对）与 `rate_total<1`（87 对）：列异常清单保留全量，敏感性分别剔除，其中同时满足两者 11 对（如 Sri Lanka 2019–2023、Guatemala 2022）重点标注。
4. `obs_status=Unreliable`：主配对 0 对，其他体系记录但不用于主分析。
5. 所有规则与清单落盘于 `anomaly_list_isic4_construction.csv`，主结果与敏感性结果并列报告。

## 4. 分析输出

- `industry_panel_isic4_construction.csv`、`industry_panel_aggregate_construction.csv`（逐国年数据）
- `country_summary_isic4_construction.csv`（国家层汇总，含 ≥3 年国家）
- `anomaly_list_isic4_construction.csv`、`results.json`、`结果.md`
- 复现：`python 阶段2-ILOSTAT行业/build_industry_panel.py`（只读缓存 CSV 与 WB 收入组元数据）
