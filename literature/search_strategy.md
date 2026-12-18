# 检索与筛选方案

本页记录计划。正式执行时保留各数据库的实际检索式、检索日期、命中数量、导出批次与去重记录。

## 检索范围

以 2020 年至实际检索日为主要区间，向前回溯奠基工作。优先检索 Web of Science、Scopus 和 IEEE Xplore，用出版社页面或原始论文核对题录和实验。预印本与正式版本关联，按同一工作去重。

## 检索块

```text
A = ("fault diagnosis" OR "fault classification" OR "fault detection") AND (machinery OR bearing OR gearbox OR motor OR robot OR industrial)
B = (multimodal OR "multi-modal" OR multisensor OR "multi-sensor" OR "sensor fusion" OR (vibration AND (acoustic OR sound OR current)))
C = ("domain generalization" OR "domain generalisation" OR "unseen domain" OR "out-of-distribution generalization")
D = ("test-time adaptation" OR "test time adaptation" OR "test-time training" OR "online adaptation" OR "continual test-time adaptation")
```

分别执行 A AND B AND C、A AND B AND D。用 A AND C、A AND D 补检未明示模态的机械诊断文献，用 B AND D 查找其他领域的多模态方法。检索块是逻辑简写，在各数据库展开并指定题名、摘要和关键词字段。

## 筛选与记录

1. 按 DOI、标准化标题和作者核对重复版本。保留来源信息。
2. 题名摘要初筛后，阅读全文确认实际输入信号、域划分与目标数据使用时机。无法获取全文的条目保留待核验状态。
3. 核心证据须同时涉及机械故障诊断、至少两种物理模态，以及 DG 或 TTA/CTTA 协议。多轴振动或同一信号的时域与频域表示单列。
4. 单模态诊断、通用多模态适应、DA 和同域融合可作为方法或背景证据，分别统计。排除无关任务并写明理由。
5. 矩阵每行对应一篇文献的一套实验协议。统计论文时按文献 ID 去重。未报告填 NR，不适用填 NA，待核验填 Pending。
