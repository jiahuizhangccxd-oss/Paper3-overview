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

## Stage 2A

2026-12-18，使用公开网页搜索引擎定向检索，回查期刊、会议、作者稿、机构库和索引页。以下为实际查询，含没有返回条目的检索和后续题录复查。每次查询保留工具返回的可辨识条目数，受调用上限和结果排序影响。68 次合计 351 条展示记录，含重复、非论文及元数据复查，不能当作论文总数，不能据此计算排除率或制作 PRISMA 流程图。尚未运行 Web of Science、Scopus 和 IEEE Xplore 三库完整导出。

**筛选原则。** 优先机械多物理模态跨工况研究、工业目标流必要对照和同一模型的类别或训练方式比较。补入能解释分支选择、类别不均衡、数据相关性及交互对照的通用方法。排除纯主题相似但无法对应研究问题的条目、网页列表、专利和代码仓库。以 DOI、标题、作者和方法名核对重复。例：A02 合并 arXiv:2512.24679 与期刊版本，A17 合并 arXiv:2605.24457 与会议索引，A47 合并 arXiv:2312.06275 与 Sensors 版本。优先正式题录，所读作者稿与正式版图表编号可能不同。索引线索暂不直接用于定量综合。

**计数单位。** [新增50篇](../analysis/stage2a.md)各占一条研究候选记录，不含上轮6篇原始研究及8篇综述。矩阵保留既有30列并追加7列。stage_id 为本轮序号，study_id 对应 BibTeX，protocol_id 在正式核验后按实验协议拆分。Stage1 旧记录附加字段留空。Pending 表示仍需取证，NA 表示该项不适用。verified_at 是定向核对日期，不表示已通读。P、X、B 和短横线的判据见分析报告，编码为本轮单次判断，尚无独立复筛。

<details>
<summary>查看 68 条实际检索式与返回记录数</summary>

| 序号 | 返回 | 检索式 |
| --- | ---: | --- |
| Q01 | 8 | `"multimodal" "domain generalization" fault diagnosis machinery "fusion" domain generalization vibration acoustic motors` |
| Q02 | 8 | `"multi-modal" "domain generalization" fault diagnosis unseen conditions bearing gearbox motor multi-modal unified generalization` |
| Q03 | 8 | `"domain generalization" "multi-sensor" fault diagnosis rotating machinery vibration current generalization fusion sensor unknown conditions` |
| Q04 | 8 | `"test-time adaptation" "machinery fault diagnosis" domain generalization class imbalance TTA` |
| Q05 | 8 | `"test-time adaptation" "fault diagnosis" "multimodal" bearing fault vibration multi-sensor gearbox online adaptation dynamic speed` |
| Q06 | 8 | `"test-time" "domain generalization" fault diagnosis test time generalization unseen online prototype DG TTA fault diagnosis machinery rotating` |
| Q07 | 9 | `"test-time" "fault diagnosis" bearing test time adaptation cross-domain dynamic online test time training TTA transformer continual unsupervised machinery -Wang` |
| Q08 | 9 | `"test-time adaptation" bearing "fault diagnosis" imbalanced stream online machinery adaptation 2026 fault detection TTA label shift domain` |
| Q09 | 9 | `"vibration" "acoustic" "confusion matrix" fusion vibration sound fault diagnosis different speeds class motor vibration only fault classification multi-modal class recall fusion dataset` |
| Q10 | 9 | `"vibration" "current" "confusion matrix" motor fault diagnosis fusion varying load operating conditions single modality comparison per class multi-modal` |
| Q11 | 9 | `"multimodal" "domain generalization" unseen working conditions gearbox bearings multimodal domain generalization fusion "fault diagnosis" -evidential -acoustic -unified` |
| Q12 | 9 | `"domain generalization" "test-time adaptation" DG TTA benchmark does domain generalization enhance test time adaptation domainbed domain generalization freezing` |
| Q13 | 9 | `"multimodal test-time adaptation" reliability bias imbalanced modality adaptation class-wise video audio missing modalities selective adaptation fusion MM-TTA` |
| Q14 | 8 | `"multi-modal test-time adaptation" fusion reliability partition then adapt modality bias class-wise audio video 2026 site:arxiv.org` |
| Q15 | 6 | `"multimodal domain generalization" multimodal generalization bias modality generalization class modality balancing unseen domains site:openaccess.thecvf.com` |
| Q16 | 2 | `"test-time adaptation" "class-wise" performance degradation classes harmed adaptation worst class recall long tail imbalance entropy tent collapse site:arxiv.org` |
| Q17 | 9 | `"test-time adaptation" class imbalance temporal correlation unreliable streams online test time adaptation CoTTA SAR NOTE RoTTA EATA site:openreview.net` |
| Q18 | 9 | `"DG" "test-time adaptation" domain generalization DomainBed T3A SWAD ERM results adaptive batch normalization test time adaptation rank correlation test time adaptation benchmarks` |
| Q19 | 9 | `多模态 机械故障诊断 域泛化 声振融合 测试时自适应 变工况 多模态 域泛化 方法` |
| Q20 | 7 | `"test-time adaptation" class-wise negative adaptation "class" worst class class imbalance negative transfer class-wise unfairness test time adaptation class collapse benchmark paper` |
| Q21 | 7 | `"test-time adaptation" "worst-group" subgroup performance class-wise adaptation minority fairness under distribution shifts test-time` |
| Q22 | 7 | `"multi-modal test-time adaptation" prediction bias partition then adapt reliability multimodal test-time adaptation audio visual test time distribution shift missing` |
| Q23 | 7 | `"multimodal test-time adaptation" audio-visual test time adaptation balance 2026 audio video bias reliability multi-modal continual MM TTA` |
| Q24 | 7 | `"test-time adaptation" "online" machinery fault diagnosis bearing "test-time" dynamic industry vibration streams time-varying speed site:sciencedirect.com` |
| Q25 | 7 | `"test-time" cross domain fault "test-time" adaptation diagnosis conditions machine prognostics test time rolling bearing unseen source-free site:ieeexplore.ieee.org` |
| Q26 | 7 | `"test-time adaptation" "fault diagnosis" vibration evolving operating conditions time domain adaptation TARD chemical rotating "fault detection" class prior` |
| Q27 | 0 | `"A unified multi-modal domain generalization framework" "3711645" authors rotating machinery class imbalance` |
| Q28 | 5 | `"Online Dynamic Fault Diagnosis for Rotating Machinery" 3741562 author streaming adaptation` |
| Q29 | 5 | `"Multimodal Adaptive Signal Fusion for Domain Generalization" author 3643024` |
| Q30 | 5 | `"Online Adaptive Fault Diagnosis With Test-Time Domain Adaptation" Wu authors abstract doi` |
| Q31 | 5 | `"domain generalization" "multimodal" machinery diagnosis domain shift multimodal unseen -motor -bearing generalization modality sensor fault diagnosis gearbox audio` |
| Q32 | 5 | `"multimodal" "vibration" "domain generalization" cross-condition fault diagnosis multi-modal unseen operating conditions current domain generalization Jiang transformer 2026 multi-modal motor temperature acoustic decoupling` |
| Q33 | 2 | `"A Unified Multi-Modal Domain Generalization Framework" "IMDGFD" generalization rotating machinery` |
| Q34 | 4 | `"Multimodal unified generalization and translation network" authors 112559` |
| Q35 | 4 | `"A multi-sensor fusion and multi-source domain adaptive fault diagnosis" 111538 author` |
| Q36 | 4 | `"CNN-Based Feature Fusion Motor Fault Diagnosis" authors` |
| Q37 | 4 | `"Data Fusion and Machine Learning for Diagnosing Electrical and Mechanical Faults" BLDC authors` |
| Q38 | 4 | `"Multimodal gated fusion and domain adaptation" bearing 2026 doi authors` |
| Q39 | 4 | `"DG-TTA" domain generalization test time adaptation benchmark source model T3A TAST paper test time adaptation NeurIPS TTA domainbed` |
| Q40 | 4 | `"TENT: Fully Test-Time Adaptation by Entropy Minimization" openreview ICLR 2021` |
| Q41 | 4 | `"Continual Test-Time Domain Adaptation" CoTTA site:openaccess.thecvf.com` |
| Q42 | 4 | `"Efficient Test-Time Model Adaptation without Forgetting" site:proceedings.mlr.press` |
| Q43 | 4 | `"Towards Stable Test-Time Adaptation" SAR ICLR 2023 openreview` |
| Q44 | 4 | `"Robust Test-Time Adaptation in Dynamic Scenarios" site:openaccess.thecvf.com` |
| Q45 | 4 | `"NOTE: Robust Continual Test-time Adaptation" non iid neurips 2022` |
| Q46 | 4 | `"Test-Time Classifier Adjustment" site:papers.nips.cc T3A` |
| Q47 | 4 | `"test-time adaptation" "domain generalization" benchmark TAST "test-time adaptation" domainbed support template` |
| Q48 | 4 | `"fault diagnosis" "test-time" online test time adaptation bearing data stream continual domain shift prognostics fault diagnosis online test-time adaptation other than replay site:arxiv.org` |
| Q49 | 4 | `"vibration" "acoustic" multimodal motor "fusion" fault diagnosis multiple working conditions HUST dataset different rotational speed motor audio vibration acoustic fault diagnosis fusion HUST motor` |
| Q50 | 3 | `"Towards Multimodal Domain Generalization with Few Labels" author site:openaccess.thecvf.com` |
| Q51 | 3 | `"SATA: Style Agnostic Test time Adaptation" authors 105607` |
| Q52 | 3 | `"AdaPAC: Prototypical anchored" authors 130839` |
| Q53 | 3 | `"On Pitfalls of Test-Time Adaptation" authors site:proceedings.mlr.press` |
| Q54 | 3 | `"DG-TTA" Hansen segmentation authors Springer doi pubmed augmentation` |
| Q55 | 3 | `"Improved Test-Time Adaptation for Domain Generalization" Liang Chen site:openaccess.thecvf.com` |
| Q56 | 3 | `"DELTA: Degradation-Free" test time adaptation authors published` |
| Q57 | 3 | `"MM-TTA" site:openaccess.thecvf.com 3D multimodal TTA segmentation Shin` |
| Q58 | 3 | `"A unified multi-modal" IMDGFD Peng 3711645 multi-modal railway bearing sensor fault diagnosis` |
| Q59 | 3 | `site:proceedings.neurips.cc SimMMDG simple multi-modal domain generalization` |
| Q60 | 3 | `"Improved Test-time Adaptation for Domain Generalization" CVPR 2023 Chen site:openaccess.thecvf.com OR site:arxiv.org` |
| Q61 | 3 | `"Replay-guided Test-time Adaptation" camera-ready 2026 faults motor results` |
| Q62 | 3 | `"Towards Multimodal Domain Generalization with Few Labels" cvpr Li 2026 paper authors site:openaccess.thecvf.com` |
| Q63 | 3 | `"Improved Test-Time Adaptation for Domain Generalization" Liang Chen ICCV CVPR 2023 dblp` |
| Q64 | 3 | `"Decoupling Stability and Plasticity for Multi-Modal Test-Time Adaptation" conference 2026` |
| Q65 | 3 | `"Asymmetric Adaptation-based Real-time Fault Diagnosis Under Transitional Operating Conditions" conference` |
| Q66 | 3 | `"Fault Diagnosis of Dynamic Systems Under Unknown Operating Conditions" selective adaptation publication 2026` |
| Q67 | 3 | `"TARD: Test-time domain adaptation" fault detection Fink normal method site:sciencedirect.com` |
| Q68 | 3 | `"Logit-Adjusted Test-Time Adaptation under Partial Class Imbalance" WACV author` |

</details>

## Stage 2B

2026-12-18 · [核查报告与原文入口](../analysis/stage2b.md) · [数值对照](../tables/stage2b_comparisons.csv)

从已有候选中按问题定向取样。A02、A03、A07、A15 用于对照独立单模态与融合。A16–A18 用于核实源样本、更新时序和评价单位。A45–A47 用于复算不同训练方法的适应增益。通过机构库、出版社、会议和 arXiv 回查正文、表图及相关附录。按题名与作者补查 A03、A46 的全文入口。A03 图 10 仅取得图文转录，表内有行和疑点，待人工查看原始图像。没有新增题录，未做三库系统检索或双人独立筛选。

### 对照表读法

- 323 行是本轮选取的数值比较，含原表均值、子组及共享参照。不能作为独立样本、论文数量或完整实验清单。按 study_id 连接 BibTeX 和文献矩阵，stage_id 沿用 A 编号。protocol_id 在数值表内区分比较类型，主矩阵保留逐篇初筛粒度。
- location 的 T 表示表号，Fig 表示图号。stratum 的 Mean 直接使用论文平均列，勿与子组合算。A16 依次为故障注入时点、故障类型、负载。UC 为未见负载，KC 为已见负载。A47 器官代码沿用期刊表 1。
- reference_pct 与 comparison_pct 为原文点估计，0–1 量纲乘 100，统一保留两位小数以便复算。delta_pp = comparison_pct − reference_pct。Error 和 ECE 越低越好，Acc、Cumulative Acc、Recall 和 Dice 越高越好。未据显示精度推断统计显著性。A07 表 10–11 比较不同训练条件。A15 Fig4–6 指原文对单次运行的图文描述，不能和多次均值配对。
- 复算步骤为先按协议和指标分组，再按 stratum 配对。A02 用 Full 相对 Vibration 的 T1–4、T5–7、T8–9 分组均值。A03 各任务对照同设备较强的固定单模态，均值差用原表平均列。A16 对同一更新方式的 36 条差值等权平均，比较两种更新时按同一 stratum 对齐。A45–47 在同研究、同数据集或器官上从各自的 delta_pp 相减，常规参照分别为 ERM†、ERM、NNUNET。
- 本轮核查了数值差、分组计数、重复键以及文献与题录的对应关系。正式纳入前仍需核实原始划分、选模、版本差异和逐次配对不确定性。
