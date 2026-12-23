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

## Stage 2C

2026-12-18 · [判断及出处](../analysis/stage2c.md) · [复算结果](../tables/stage2c_fd.csv)

**问题与范围。** 从 2B 的三个缺口反向检索。第一轮找实验单位和对照名，如 confusion matrices、single sensor、per-class、source only。第二轮按数据集、方法名、作者代码、机构库与补充材料回查，另搜 adaptive generalization、TTDA、AdaBN 和时序标准化。主要范围为 2020 年至本轮检索日，C06 是回溯早期归一化方法的例外。按 DOI、标题及作者核对已有 64 条题录。对论文、预印本、代码及索引只建一条研究记录。仅有代码且没有可核对论文的 ProCAT 单列。

60 次公开网页检索与 3 次 arXiv 全文索引检索共返回 689 条展示项，含重复、片段、无关页面和题录复查。按查询返回的来源标识逐项计数，单次请求上限为 12 项，Q36 空结果也保留。直接打开论文、查代码和读取结果文件不计入该数。没有逐条独立双筛，也未完成 Web of Science、Scopus、IEEE Xplore 原生数据库的系统检索。不能由展示项数计算纳入率或判定领域空白。

**定向选择。** 优先查看可能改变既有判断的对照，保留有相反结果、协议易混淆或有公开原始结果的边界研究。新建 9 条题录、14 条协议行。原 56 项候选中有 7 行补充核实字段。A 编号仍沿用 Stage 2A 的初筛分级，历史报告中计数以当时版本为准。C 行的 P 代表部分证据，B 为方法或协议参考，未取得的对照不填为零。下表是选入分析的路径，查询编号仅限本节。

| 编号 | 入口查询 | 证据状态与核查位置 |
| --- | --- | --- |
| C01 | Q26 | [期刊正文](https://www.mdpi.com/2079-9292/15/8/1631)表 6–8、图 9，分自建负载和公开转速两行 |
| C02 | Q29 | [期刊正文](https://www.mdpi.com/1424-8220/26/12/3829)表 6、8、11 及补充清单，压缩包待核，分工况与编号两行 |
| C03 | Q27 | [机构库全文](https://www.diva-portal.org/smash/get/diva2%3A1984957/FULLTEXT01.pdf)表 4、6–9 |
| C04 | Q19、Q58 | [作者稿](https://arxiv.org/html/2510.15547v1)图 5–6 和[期刊索引](https://eurekamag.com/research/102/892/102892795.php)合并 |
| C05 | Q16、Q22、Q60 | [会议原文](https://papers.phmsociety.org/index.php/phme/article/download/4021/2404)表 3–4，和 A27 按不同文章记录 |
| C06 | Q44 | [期刊原文](https://doi.org/10.3390/s17020425)算法 1 和图 9 |
| C07 | Q07、Q09 | [题录](https://www.scilit.com/publications/792f93c398e5b4f3f6537060e6408bc6)及[索引摘要](https://eurekamag.com/research/107/498/107498418.php)，全文未知 |
| C08 | Q23、Q36–38、Q55、Q61 | [出版社预览](https://www.sciencedirect.com/science/article/abs/pii/S095219762602587X)与公开训练、测试代码，完整消融未知 |
| C09 | Q40、Q59、Q62 | [预印本](https://arxiv.org/abs/2612.03549)、附录 D、作者 v1.0.0 结果与代码，分四种流顺序 |
| 旧候选 | Q04、Q06–07、Q14、Q24、Q32–35、Q50、Q52、Q57、Q60 | PADG、CTDA、A01、A03、A20–A27 等，具体限制见报告。A03 从原文提供的仓库直接追溯。Q32 未取到 Zhang2026AV 的可核实验全表 |

**缺口判别。** 若新增文献或作者数据提供了旧检索没有的实测对照，记录为覆盖不足。若已见表格、代码入口或得分文件仅有部分比较，明确缺失维度并限定证据载体。缺正文、补充包或具体实验配置时，相应内容仍记为未知。混淆矩阵能给出单个模型的逐类指标，不能独立恢复两个模型逐样本是否同时正确。无对照与已测但结果为零分开记录。

**C09 配对。** 上游结果以 dataset=FD、backbone=CNN、method=NO_ADAPT、train_norm=src、hp=default、batch_size=16 过滤。用 order、scenario、seed、aug、rule 唯一定位 4 × 10 × 3 × 2 × 3 = 720 行，未将方法名中同样带 src 的 DANN 当成源端 DG。冻结为 rule=none，适应为 bn_batch 或 tent。每次用同一流和起点的分数相减。interaction 表示增强组净增益减普通组净增益，adapted_gap 表示增强组终点减普通组终点。类别真值用于合成顺序及评估。方向和种子均有依赖，不作独立试验计数。按作者表 35 保留一位小数核对 BN 的四个共同单元格，冻结均值不跨种子批次借用。

<details>
<summary>63 条实际检索式及返回展示项数</summary>

| 编号 | 渠道 | 项数 | 检索式 |
| --- | --- | ---: | --- |
| Q01 | 网页 | 12 | `"vibration" "current" "confusion matrices" bearing fault single sensor Paderborn operating conditions different loads current alone` |
| Q02 | 网页 | 12 | `"acoustic" "vibration" fault diagnosis "confusion matrices" single sensor varying speeds classification fusion "under different" diagnosis motor gearbox` |
| Q03 | 网页 | 12 | `"confusion matrices" "vibration" "sound" "unimodal" motor fault diagnosis UOEMD varying speed microphone` |
| Q04 | 网页 | 12 | `"fault diagnosis" "test-time adaptation" confusion matrices bearing online adaptation class-wise Tent baseline fault type` |
| Q05 | 网页 | 12 | `"test-time adaptation" "fault diagnosis" "domain generalization" ablation bearing machinery TTA "source-only" ERM` |
| Q06 | 网页 | 8 | `"prototype-guided domain generalization" "imbalance-aware" fault diagnosis PDF ablation PADG github` |
| Q07 | 网页 | 12 | `"continual test-time domain adaptation" Tian "diagnosis" PDF github machinery adaptation dynamic CTDA ablation` |
| Q08 | 网页 | 12 | `故障诊断 "测试时自适应" 轴承 混淆矩阵 在线 自适应 测试阶段 域泛化` |
| Q09 | 网页 | 12 | `"DiagConTA" "fault" continual test time adaptation industrial fault diagnosis source code` |
| Q10 | 网页 | 6 | `"fault diagnosis" "test-time" "bearing" site:arxiv.org test time adaptation online streams gearbox` |
| Q11 | 网页 | 12 | `"test-time" "domain generalization" condition monitoring diagnosis "TTA" vibration mechanical -survey -review domain shift` |
| Q12 | 网页 | 12 | `"test-time training" bearing intelligent fault diagnosis generalization "test-time" loads self-supervised rotation adaptation motor` |
| Q13 | 网页 | 12 | `"test time" "domain generalization" test-time generalization adaptive generalization machinery fault diagnosis target recalibration unseen batch normalization` |
| Q14 | 网页 | 12 | `"fault diagnosis" vibration "test-time adaptation" site:github.com machinery bearings online adaptation generalization` |
| Q15 | 网页 | 12 | `"test-time" "fault diagnosis" "confusion matrix" continuous online condition monitoring gearbox site:mdpi.com` |
| Q16 | 网页 | 12 | `"test-time adaptation" "fault diagnosis" filetype:pdf class-wise bearing diagnosis online class imbalance` |
| Q17 | 全文索引 | 12 | `"test-time adaptation" "fault diagnosis"` |
| Q18 | 全文索引 | 12 | `"domain generalization" "test-time" "fault diagnosis"` |
| Q19 | 全文索引 | 12 | `"bearing" "multimodal" "fault diagnosis" vibration acoustic` |
| Q20 | 网页 | 12 | `"multimodal" "test-time adaptation" "fault diagnosis" vibration electrical motor fault detection "online" multimodal TTA sensor` |
| Q21 | 网页 | 12 | `"domain generalization" "test-time" fault diagnosis unseen machinery adaptive batch normalization inference recalibration test-time normalization single domain bearing (DG) -survey` |
| Q22 | 网页 | 12 | `"test-time" "fault diagnosis" "test-time adaptation" bearing pdf site:openreview.net OR site:papers.phmsociety.org OR site:arxiv.org OR site:zenodo.org` |
| Q23 | 网页 | 12 | `"domain generalization" online test-time adaptation "fault diagnosis" mechanical equipment test-time training generalizable adaptation DGFD PADG github industrial rotating new operating conditions` |
| Q24 | 网页 | 12 | `"test-time domain adaptation" "fault diagnosis" machinery bearings online "tent" adaptive batch normalization 2026 -review -survey -tian` |
| Q25 | 网页 | 12 | `"bearing" "test time adaptation" motor "fault diagnosis" unseen "tent" entropy test time training adaptive generalization -review -survey` |
| Q26 | 网页 | 12 | `"UOEMD" cross speed motor faults vibration acoustic signals "confusion" single signal accelerometer multimodal unseen` |
| Q27 | 网页 | 12 | `"sound signals" "vibration signals" "confusion matrices" gearbox classification different loads fault rotation speed acoustic vibration data condition monitoring comparison` |
| Q28 | 网页 | 12 | `"vibration" "acoustic" "fault diagnosis" "single-modal" "cross-condition" different speeds multimodal confusion matrices load` |
| Q29 | 网页 | 12 | `"motor current" "vibration" fault "confusion matrices" under different load conditions single modality classification induction motor bearing fusion detection vibration vs current` |
| Q30 | 网页 | 12 | `"fault diagnosis" "vibration" "acoustic" motor multimodal "unseen" test under different speeds MUGTN same class recall classification vibration signal alone` |
| Q31 | 网页 | 12 | `"振动信号" "声信号" 单模态 混淆矩阵 不同工况 故障诊断 声振 变工况` |
| Q32 | 网页 | 12 | `"acoustic–vibration fusion" "domain generalization" bearing Zhang ae6de4 ablation code pdf` |
| Q33 | 网页 | 12 | `"imbalance-aware test-time adaptation" PADG code github machinery supplementary materials Zenodo .pdf -sciencedirect` |
| Q34 | 网页 | 12 | `"adaptation" "TTA" continual domain generalization test time single domain test-time training fault diagnosis "DG" site:sciencedirect.com machinery -survey -vision` |
| Q35 | 网页 | 12 | `"A test-time adaptation method using evidential deep learning" github ablation tta pdf fault diagnosis code` |
| Q36 | 网页 | 0 | `"Adaptive generalization" "active perception" Zhao SGTA site:re.public.polimi.it` |
| Q37 | 网页 | 10 | `"adaptive generalization" "active perception" SGTA ablation test-time PEM fault diagnosis filetype:pdf` |
| Q38 | 网页 | 12 | `"fault diagnosis" "domain generalization" "test-time" online "PEM" active learning adaptation SGTA Domain generalization TTA source model rotating domain generalization and adaptation co-design` |
| Q39 | 网页 | 12 | `"test-time adaptation" "fault diagnosis" bearings site:re.public.polimi.it OR site:ira.lib.polyu.edu.hk OR site:arxiv.org OR site:openreview.net OR site:zenodo.org online detection vibration test time` |
| Q40 | 网页 | 12 | `"test-time" "fault diagnosis" bearing github Tian EDL-TTA continual IM machinery source only fine-tuning CTDA "github.com"` |
| Q41 | 网页 | 3 | `"test-time" rotating "fault diagnosis" "domain generalization" generalized fault diagnosis "adaptation" online meta source data "test time training" deployment site:ieeexplore.ieee.org OR site:sciencedirect.com` |
| Q42 | 网页 | 8 | `"Cross-domain" "vibration-only" "acoustic-only" diagnostic accuracy unseen "fault" vibration noise generalization single modality comparison motor bearing fault dataset` |
| Q43 | 网页 | 12 | `"industrial" "multimodal" fault diagnosis "test-time adaptation" bearing gearbox motor multimodal online test time fusion multimodal sensor based diagnostic mechanical fault diagnosis TTDA` |
| Q44 | 网页 | 12 | `"AdaBN" "WDCNN" "without" with and without AdaBN bearing diagnosis CNN different models domain adaptation "AdaBN" data augmentation transfer` |
| Q45 | 网页 | 12 | `"with AdaBN" "without AdaBN" rolling bearing fault diagnosis accuracy domain generalization AdaBN batch normalization "baseline" ablation study DANN` |
| Q46 | 网页 | 12 | `"test-time normalization" fault diagnosis bearings "domain generalization" test time statistics "fault diagnosis" adaptive BN multi-source online` |
| Q47 | 网页 | 12 | `"Adaptive batch normalization" "domain generalization" fault diagnosis "AdaBN" cross-domain bearing method unseen "ablation" domain generalization test data generalization` |
| Q48 | 网页 | 12 | `"fault diagnosis" "test-time" "adaptation" "class-wise" source-free diagnosis online streams imbalance bearing "confusion" class-specific imbalance source only 2026 CTTA label shift classification` |
| Q49 | 网页 | 10 | `"test-time adaptation" "fault diagnosis" "bearing" "stream" class-imbalanced industrial fault diagnosis continual TTDA TTA site:researchgate.net OR site:sciencedirect.com OR site:eurekamag.com` |
| Q50 | 网页 | 11 | `"Online Dynamic Fault Diagnosis for Rotating Machinery" test-time source-free "streaming" method code pdf` |
| Q51 | 网页 | 12 | `"fault diagnosis" "test-time" rotating machine "online test-time adaptation" 2026 continual bearings "domain shift" MCC5 TTA source-free fault diagnosis dynamic industrial data` |
| Q52 | 网页 | 12 | `"A Subspace Collaborative Continual" fault SCCTTA code pdf github` |
| Q53 | 网页 | 12 | `"multimodal" "time adaptation" machine fault diagnosis multimodal test-time adaptation vibration bearing motor online "multimodal fault diagnosis" -survey` |
| Q54 | 网页 | 10 | `"UOEMD-VAFCVS" "confusion matrix" motor vibration "current" sound single modality Github three-phase motors operating conditions dataset` |
| Q55 | 网页 | 12 | `"Adaptive generalization" "116303" Politecnico Milano IRIS 2026 abstract adaptive generalization SGTA supplementary cross-domain fault diagnosis downloads` |
| Q56 | 网页 | 12 | `"test-time adaptation" fault diagnosis bearing "without" comparison follow shift SGTA TEM "bearing" prior shift -survey site:arxiv.org OR site:sciencedirect.com OR site:eurekamag.com OR site:ieeexplore.ieee.org` |
| Q57 | 网页 | 12 | `"cross-condition" "confusion matrices" single-modality motor bearing acoustic vibration unseen "domain generalization" modality fusion shift record wise github "fault diagnosis"` |
| Q58 | 网页 | 12 | `"Hypergraph Contrastive Sensor Fusion for Multimodal Fault Diagnosis in Induction Motors" DOI journal Usman Ali MM-HCAN` |
| Q59 | 网页 | 12 | `"The Hidden Adapter" Simhaa time series 2612.03549 arxiv domain adaption github FD` |
| Q60 | 网页 | 12 | `"TARD" "evolving operating conditions" "Sun" 112135 TAAD pump multiphase flow test time adaptation extension` |
| Q61 | 网页 | 2 | `"Adaptive generalization" "SGTA" "PEM" fault diagnosis ablation "SGTA" CHAOZHAO-1 filetype:pdf domain testing` |
| Q62 | 网页 | 6 | `"Paderborn" "The Hidden Adapter" github 2612.03549 "fault diagnosis" Simhaa` |
| Q63 | 网页 | 3 | `"test-time adaptation" "FD" "Paderborn" bearing classification source-only "per-class" test time series adaptation benchmark confusion matrices` |

</details>

## Stage 3A

2026-12-18　[选题重叠核查](review_comparison.md#stage-3a) · [HUST 基准复算](../analysis/research_gaps.md)

本轮进行公开网页定向检索，以发现与拟稿重叠的综述、能挑战贡献主张的原始基准及题录版本为目的。22 次查询按返回的可识别展示记录计数，含重复、目录和非研究条目，受排序及单次返回上限影响。另回查作者稿、期刊页面和 NeurIPS 目录。尚未作正式逐库导出或逐条排除，展示数不作为筛选分母。

- S1–S11、S15、S20 交叉检查机械融合、DG、在线 TTA 和部署协议。新增 Kibrete2024Sensor、Wang2026Industrial、Wang2025OTTA 和 Liu2026Deployment，复核首轮综述的覆盖。
- S16、S18、S19 核实 Wang2026MSDF 与 Qiao2026Robots 题录和摘要。六篇新增综述进入对照页和题录库，均不计入原始研究矩阵。
- S5–S6、S12–S14、S17、S21–S22 查模态贡献、基准、训练起点和选择性适应。D01 的 HUST 声振表可直接检验本文的训练比较边界，故增列一个 study_id、两个 protocol_id。S22 和[会议目录](https://neurips.cc/Downloads/2026)核对同名条目，数值按 [arXiv 作者稿](https://arxiv.org/abs/2605.06643)表 2、10，不重复计数。D01 的 P 表示部分证据，RQ3 只有冻结列。[可穿戴多模态适应](https://arxiv.org/abs/2610.07499)留作跨领域机制线索，本轮未计入机械基准或综述。

| 编号 | 展示数 | 实际查询 |
| --- | ---: | --- |
| S1 | 12 | `"multimodal" "domain generalization" "test-time adaptation" "fault diagnosis" survey review 2026 industrial equipment rotating machinery fusion` |
| S2 | 12 | `"multimodal fault diagnosis" survey review industrial multimodal fusion modalities mechanical fault diagnosis missing modality quality evaluation domain generalization 2026` |
| S3 | 12 | `"test-time adaptation" "fault diagnosis" survey machinery 2026 review industrial condition monitoring source free continual test-time adaptation review taxonomy` |
| S4 | 12 | `"domain generalization" "test-time adaptation" multimodal survey generalization reliability bias imbalance modality contribution survey review 2026` |
| S5 | 12 | `survey multimodal learning "modality imbalance" dominance generalization performance unimodal gains evaluation fusion review 2026` |
| S6 | 12 | `"test-time adaptation" "domain generalization" evaluation benchmark source training interplay gains class-wise metrics online test-time adaptation survey 2026` |
| S7 | 12 | `多模态 故障诊断 综述 域泛化 多源信息融合 跨工况 可靠性 旋转机械 智能诊断 2026 测试时自适应` |
| S8 | 12 | `2026 survey industrial mechanical multi-sensor fusion intelligent fault diagnosis rotating machinery domain shifts reliability generalization review multimodal deep learning rotating machinery survey bearing motors fault diagnosis` |
| S9 | 12 | `"a review" "multimodal" "machinery fault diagnosis" multimodal information fusion reliability vibration sensors cross-domain rotating machines review 2026 survey electrical mechanical multi-sensor` |
| S10 | 12 | `"test-time adaptation" "domain generalization" "survey" "fault diagnosis" machinery PHM generalized fault diagnosis nonstationary intelligent fault diagnosis cross-domain TTA review time-varying condition 2026` |
| S11 | 12 | `"review" "domain generalization" "test-time adaptation" hybrid at deployment domain shifts engineering 2026 taxonomy 4 axes "deployment constraints"` |
| S12 | 12 | `"modality imbalance" "a survey" balanced multimodal learning dominance unimodal bias discrepancy generalization multimodal learning benchmark 2026` |
| S13 | 12 | `multimodal generalization evaluation unimodal modality contribution dominance synergy complementarity multimodal learning benchmark per-class multimodal gain metrics modality gap survey 2026` |
| S14 | 12 | `online test time adaptation pretraining impact domain generalization "source models" test-time adaptation "benchmark" gain source training strategies DG initialization 2026` |
| S15 | 12 | `故障诊断 多模态 故障诊断 研究综述 跨域 多传感器 域泛化 在线自适应 振动 声学 2026 综述 可靠性 机器人` |
| S16 | 12 | `"A review on the application of multi-source data fusion" diagnosis rotating machinery "ae6fd6" taxonomy review fusion` |
| S17 | 2 | `"Are We Making Progress in Multimodal Domain Generalization" Comprehensive Benchmark Study unimodal contributions domain generalization site:neurips.cc OR site:arxiv.org OR site:openreview.net` |
| S18 | 12 | `"A review on the application of multi-source data fusion in fault diagnosis of rotating machinery" 222001 authors` |
| S19 | 12 | `"Intelligent Maintenance Review for Robots" multimodal information deep diagnosis embodied artificial intelligence authors DOI Lei 2026` |
| S20 | 12 | `"multimodal" "fault diagnosis" "test time adaptation" multimodal generalization survey review 2026 industrial vibration condition recognition comprehensive machine reliability fusion "modality" sensors review protocol` |
| S21 | 12 | `"test-time adaptation" "multimodal" multimodal test-time adaptation survey "unimodal" online benchmark source training modality gap transfer evaluation unimodal performance gain fusion 2026` |
| S22 | 2 | `"Are We Making Progress in Multimodal Domain Generalization?" Dong MMDG-Bench HUST site:arxiv.org OR site:openreview.net OR site:neurips.cc OR site:proceedings.mlr.press` |

**进入正式检索前。** 使用首轮与本轮综述向前、向后追溯，对摘要级项目先取全文。将 D01 用作检索召回检查，其题名未包含故障诊断，需补查跨任务基准、数据集名称与引用链。补查多模态或多传感器同义词，并检查只在实验节交代声振输入的论文。逐库另存完整策略、导出批次和去重关系，当前定向候选与正式结果逐项对照。

## Stage 3B

2026-12-18 · [阶段报告](../analysis/stage3b.md) · [逐条筛选表](../tables/stage3b_screening.csv) · [检索前基线](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/9181e3289352a42f667b75db671d61a968f3c39d/tables/literature_matrix.csv)

### 本轮执行日志

| 批次 | 平台和字段 | 状态 | 可核数量 |
| --- | --- | --- | --- |
| X01 | [IEEE Xplore Command Search](https://ieeexplore.ieee.org/search/advanced/command)，All Metadata | 已提交。结果页显示 1–25 / 40，按页面默认顺序逐篇读取首屏文献页的摘要、DOI 和出版年。第二页报错，随后页面重载被浏览器策略阻止 | 40 条命中，25 条已转录，余 15 条未取得。无原始批量导出 |
| W | [Web of Science Core Collection](https://www.webofscience.com/wos/woscc/basic-search) | 到达 Clarivate 登录页，未执行 | 未知 |
| S | [Scopus](https://www.scopus.com/search/form.uri?display=basic) | 当前会话显示 Site Unavailable，未执行 | 未知 |
| L1–L3 | arXiv 全文索引，按相关度返回片段 | 每式上限 12 条，按论文编号归并。与三库检索分列 | 36 个片段，23 个 arXiv 编号 |

**X01 实际式。** 首轮将 DG 和适应放在同一次查询，未加设备、年份、语言或文献类型过滤。设备和主时间窗在筛选时检查。All Metadata 的覆盖与题名摘要关键词不完全相同。本式没有覆盖所有术语变体，独立记录其结果。

```text
("All Metadata":"fault diagnosis" OR "All Metadata":"fault classification" OR "All Metadata":"fault detection") AND ("All Metadata":"domain generalization" OR "All Metadata":"domain generalisation" OR "All Metadata":"test-time adaptation" OR "All Metadata":"test time adaptation" OR "All Metadata":"test-time training" OR "All Metadata":"online adaptation") AND ("All Metadata":multimodal OR "All Metadata":"multi-modal" OR "All Metadata":multisensor OR "All Metadata":"multi-sensor" OR "All Metadata":"sensor fusion" OR ("All Metadata":vibration AND ("All Metadata":acoustic OR "All Metadata":sound OR "All Metadata":current)))
```

**补充检索。** 以下为实际提交的相关度查询。引号保留原样，返回片段允许一篇多次出现。结果页次序随索引变化，按筛选表中的 positions 字段追溯当次顺序。

- L1　`"fault diagnosis" "domain generalization" "vibration" "acoustic" multimodal machinery`
- L2　`"fault diagnosis" "test-time adaptation" motor gearbox bearing vibration machinery online`
- L3　`"multimodal" "test-time adaptation" "fault diagnosis" industrial vibration multimodal machinery sensors`

另外使用以下定向查证式寻找上述条目的版本和可读全文。只核已发现的工作，不把查证过程中展示的其他结果并入本轮分母。

- `"Robust Fault Detection in Mechanical Multimodal Time Series" generalization unseen conditions evaluation setup table`
- `"A Novel Transfer Learning Method Utilizing Acoustic and Vibration Signals" source target domain independent vibration Table`
- `"Multimodal Adaptive Signal Fusion" vibration frequency mode decomposition LPME Li 3643024`
- `"Domain Generalization Fault Diagnosis of Rotating Machinery Based on Multimodal Ensemble Learning" Xiao vibration acoustic PDF`
- `"A Unified Multimodal Domain Generalization Framework" PU BJTU IMDGFD current vibration channels`
- `"Causality-Aware Multi-Sensor Fusion" CAMF sensors machine dataset cross-regime shift`
- `"STraTA-Factory" Guo 11281134 authors data online "fault detection"`
- `"Causal Contrastive Disentanglement" multi-sensor Ding 3764282 bearing Reliability datasets`
- `"A Unified Multimodal Domain Generalization Framework" 3711645 Peng Jian 96.43`
- `"Multi-Condition Fault Diagnosis of Dynamic Systems" Han 3571516 doi 2412.19497`
- `"Multimodal Domain Generalization for Inter-Turn Short-Circuit" "same stator" 3688793`

### 待执行的三库补齐方案

以下为检索草案，尚未在相应界面验证。主窗为 2020 年起至执行日，出版年与最早在线日期分记，早期奠基研究经引文回溯另列。执行时在界面选择年份，不以 DOI 字符串中的年份过滤。保留期刊、会议和预印本的版本关系。

**W1、W2** 使用主题字段，**S1、S2** 使用题名、摘要及关键词。分别提交每一行，先测正例，再保存最终被平台接受的原式。

```text
TS=(("fault diagnosis" OR "fault classification" OR "fault detection") AND (machinery OR bearing* OR gearbox* OR motor* OR robot* OR industrial) AND (multimodal OR "multi-modal" OR multisensor OR "multi-sensor" OR "sensor fusion" OR (vibration AND (acoustic OR sound OR current))) AND ("domain generalization" OR "domain generalisation" OR "unseen domain" OR "out-of-distribution generalization"))

TS=(("fault diagnosis" OR "fault classification" OR "fault detection") AND (machinery OR bearing* OR gearbox* OR motor* OR robot* OR industrial) AND (multimodal OR "multi-modal" OR multisensor OR "multi-sensor" OR "sensor fusion" OR (vibration AND (acoustic OR sound OR current))) AND ("test-time adaptation" OR "test time adaptation" OR "test-time training" OR "online adaptation" OR "continual test-time adaptation" OR "test-time domain adaptation"))
```

```text
TITLE-ABS-KEY(("fault diagnosis" OR "fault classification" OR "fault detection") AND (machinery OR bearing* OR gearbox* OR motor* OR robot* OR industrial) AND (multimodal OR "multi-modal" OR multisensor OR "multi-sensor" OR "sensor fusion" OR (vibration AND (acoustic OR sound OR current))) AND ("domain generalization" OR "domain generalisation" OR "unseen domain" OR "out-of-distribution generalization"))

TITLE-ABS-KEY(("fault diagnosis" OR "fault classification" OR "fault detection") AND (machinery OR bearing* OR gearbox* OR motor* OR robot* OR industrial) AND (multimodal OR "multi-modal" OR multisensor OR "multi-sensor" OR "sensor fusion" OR (vibration AND (acoustic OR sound OR current))) AND ("test-time adaptation" OR "test time adaptation" OR "test-time training" OR "online adaptation" OR "continual test-time adaptation" OR "test-time domain adaptation"))
```

**X01 续取。** 从相同检索式的全量导出重新核对首批 25 个 DOI，不依赖原始排名直接跳过前 25 条。记录检索日期、结果总数、各导出区间及实际文件行数。若命中集发生变化，将新批次保留为 X01b 并按编号比较变动。不得用补检候选填补原页的 15 项。

**X02–X03 补查。** 依次去掉强制模态词，覆盖只在方法或实验章节交代物理信号的工作。分别检查两个阶段，补回 X01 缺失的适应词与泛化词。

```text
("All Metadata":"fault diagnosis" OR "All Metadata":"fault classification" OR "All Metadata":"fault detection") AND ("All Metadata":"domain generalization" OR "All Metadata":"domain generalisation" OR "All Metadata":"unseen domain" OR "All Metadata":"out-of-distribution generalization")

("All Metadata":"fault diagnosis" OR "All Metadata":"fault classification" OR "All Metadata":"fault detection") AND ("All Metadata":"test-time adaptation" OR "All Metadata":"test time adaptation" OR "All Metadata":"test-time training" OR "All Metadata":"online adaptation" OR "All Metadata":"continual test-time adaptation" OR "All Metadata":"test-time domain adaptation")
```

W、S 也须运行不强制模态词的 A 与 C、A 与 D 组合。另用 HUST Motor、Paderborn、KAIST 与多模态泛化或测试时适应交叉补查，并向前、向后追引。用 X01.2 作为明确写出跨工况声振的检查项，D01 用于检查题名未写诊断的跨任务基准。若已知条目未收录，记录索引覆盖，不自动判为检索词遗漏。

### 归并和审计

1. 每批记录平台、日期、实际式、字段、限制条件、命中及导出行数。优先取得带题名、作者、摘要、关键词、年份、DOI、数据库唯一号和来源的 CSV 或 RIS。原始导出保留在受控存储，仓库记录必要题录、链接和自行归纳的判据。
2. 先规范 DOI（去前缀、空白、大小写），再以 arXiv 编号归并片段。按规范题名比对首作者及版本。不同实验同一来源不自动归并，疑似扩展版保留映射。
3. 一项工作在筛选表占一行。key 为已有 study_id 或暂用的 IEEE / arXiv 编号，positions 保留所有入口，X01.n 为首屏序位，Lk.n 为第 k 式片段序位。alt 保留辅助链接。seed 为 V1.1 的 66 项原始研究，14 篇既有综述只用于选题对照。
4. 全文补齐后，在文献矩阵按协议记录物理输入、首次目标访问、标签用途、比较组、计分和重置时点。未报告、未取得与不适用分开。最终纳入数按工作去重，筛选数与协议行数分列。各库未齐前不填正式流程图。

## Stage 3B-2　既有候选的定向全文追查（2026-12-19）

从[原始表](../tables/stage3b_screening.csv)抽出 decision 为 F 或 U 的全部 33 个 key。按 DOI、出版商页面、作者稿、机构库、已取得的正式版和公开实现回查。先核对全文方法及表图，再把信号采集、模型输入、目标访问、选模、计分时点和可配对对照分开登记。仅有摘要时沿用前轮可核信息。未新增独立数据库批次，不以网页检索排序或片段数量计数。

[复核表](../tables/stage3b2_review.csv)按 key 关联原记录，保留位置和原判。access 区分全文、预览、摘要，附加代码表示静态阅读。disposition 只记录当前证据用途，边界参照可限于一个公开实现。具体版本、代码提交与分母见[复核报告](../analysis/stage3b2.md)。未获得可用正文不等于实验缺失。Web of Science、Scopus 和 IEEE 剩余条目的待办状态保持不变。

<details>
<summary>公开网页定向查找用语（按检索编号顺序，另有按标识符直接访问）</summary>

```text
"A multimodal domain generalization bearing fault diagnosis method based on acoustic-vibration fusion" pdf
"Multi-modal cross-domain mixed fusion model with dual disentanglement for fault diagnosis under unseen working conditions" arxiv
"Are We Making Progress in Multimodal Domain Generalization? A Comprehensive Benchmark Study" arxiv
"Domain Generalization Fault Diagnosis of Rotating Machinery Based on Multimodal Ensemble Learning" pdf
"Evidential deep learning-based multi-modal domain generalization for fault diagnosis of permanent magnet synchronous motors" pdf
"Robust machinery fault diagnosis via prototype-guided domain generalization and imbalance-aware test-time adaptation" pdf
"A continual test-time domain adaptation method for online machinery fault diagnosis under dynamic operating conditions" pdf
"A Unified Multimodal Domain Generalization Framework for Fault Diagnosis Under Class Imbalance and Distribution Shifts" pdf
"Multimodal Adaptive Signal Fusion for Domain Generalization in Imbalanced Few-Shot Rotating Machinery Fault Diagnosis" pdf
"Replay-guided Test-time Adaptation for Fault Diagnosis Under Unseen Operating Conditions" arxiv
"Fault Diagnosis of Dynamic Systems Under Unknown Operating Conditions: A Condition-Guided Selective Adaptation Approach" arxiv
"Online Adaptive Fault Diagnosis With Test-Time Domain Adaptation" pdf
"Cloud-Edge Test-Time Adaptation for Cross-Domain Online Machinery Fault Diagnosis via Customized Contrastive Learning" pdf
"A Subspace Collaborative Continual Test-time Adaptation Framework for Online Fault Diagnosis in Non-stationary Data Streams" pdf
"Online Dynamic Fault Diagnosis for Rotating Machinery under Source-Free Streaming Test-Time Adaptation" pdf
"DiagConTA: Continual Test-Time Domain Adaptation for Industrial Fault Diagnosis Under Dynamic Working Conditions" pdf
"Decoupling Physical and Statistical Shifts in Cross-Domain Fault Diagnosis Using a Wavelet Scale-Equivariant Network With Test-Time Adaptation" pdf
"Causal Contrastive Disentanglement for Domain Generalization in Multi-Sensor Fault Diagnosis" pdf
"A Novel Sensor Heterogeneous Federated Domain Generalization Method Based on Prototype Contrastive Learning for Intelligent Fault Diagnosis" pdf
"Enhancing Domain Generalization in Rotating Machinery Fault Diagnosis Through Diffusion Model-Based Data Augmentation" pdf
"Causality-Aware Multi-Sensor Fusion for Explainable Fault Diagnosis of IoT-Enabled Equipment Under Operating-Regime Shift" pdf
"STraTA-Factory: A Dual-Domain Fusion Method for Industrial Time-Series Fault Detection" pdf
"An Auxiliary Branch Semisupervised Domain Generalization Network for Unseen Working Conditions Bearing Fault Diagnosis" pdf
"Enhancing Bearing Fault Diagnosis in Real Damages: A Hybrid Multidomain Generalization Network for Feature Comparison" pdf
"Intelligent Fault Identification Based on Multisource Domain Generalization Towards Actual Diagnosis Scenario" pdf
"A Time-Frequency-Condition Multimodal Fusion Foundation Model for Universal Rotating-Machinery Fault Diagnosis under Multi-Element Heterogeneous Scenarios" arxiv
"Compound Fault Diagnosis for Train Transmission Systems Using Deep Learning with Fourier-enhanced Representation" arxiv
"Multimodal unified generalization and translation" MUGTN filetype:pdf site:polimi.it
"PADG" "prototype-guided domain generalization" testing vibration unbalanced github fault diagnosis Wang input dataset signals
"Evidential deep learning-based multi-modal" vibration current fault DG dataset github Wan signal modalities
"A continual test-time domain adaptation method" vibration fault dataset github Tian CTDA bearing
"DiagConTA" fault diagnosis dataset vibration github code filetype:pdf
"subspace collaborative" SC-CTTA fault diagnosis dataset signals code github bearing
"Online adaptive fault diagnosis with test-time domain adaptation" vibration gearbox dataset github Wu TTA fault
"Cloud-Edge Test-Time Adaptation" dataset input vibration github DtCC machinery
"Sensor Heterogeneous Federated Domain Generalization" fault vibration sensors input PDF
"Causality-Aware Multi-Sensor Fusion" CAMF dataset vibration ablation github bearing motor publicly
"Causal Contrastive Disentanglement for Domain Generalization in Multi-Sensor Fault Diagnosis" Xu Ding TR 3764282 pdf
"multimodal domain generalization bearing" Zhang Zhao acoustic vibration ae6de4 "dataset" filetype:pdf
"Intelligent Fault Identification Based on Multisource" site:edu.cn OR filetype:pdf bearing Zheng vibration motor
"Online Dynamic Fault Diagnosis" ODFD code github vibration streaming test time adaptation Jia source-free
site:papers.ssrn.com "6264500" "vibration" dataset current acoustic signals experiment
site:papers.ssrn.com "5142091" vibration signal experiment "fault" domain gearbox machinery
"Evidential Deep Learning-Based Multi-Modal" site:papers.ssrn.com "dataset" acoustic current experiments results table PMSM
"A Continual Test-Time Domain Adaptation Method" site:papers.ssrn.com experiment bearing vibration Table adaptation signal sensor
"Multimodal unified generalization" site:re.public.polimi.it "M1" T12 M4 Table 7 MUGTN
"multi-modal domain generalization" "IMDGFD" vibration current paderborn time frequency fusion signals
"M-ASFD" "LPMEs" signal fault multimodal frequency vibration Li vibration signal domain generalization decomposition
"Intelligent Fault Identification Based on Multisource Domain Generalization" "vibration signals" Zheng bearing source PDF github
"A Novel Sensor Heterogeneous" fault "heterogeneity" federated vibration data site:github.com OR site:arxiv.org
"Multi-Condition Fault Diagnosis" "six-channel" "torque" "current" gearbox Zeyi Liu motor test 6 channels raw data Chen github fault diagnosis CGSA
"3691586" DiagConTA "fault" model prototype data abstract site:ieeexplore.ieee.org OR site:eurekamag.com OR site:github.com OR site:booksci.cn
"DiagConTA" "restoration" "source" "prototype" continual test time code on Github vibration
"Domain Generalization" "Ding" "3764282" fault diagnosis "Mamba" causal bearing dataset dataset site:ieeexplore.ieee.org OR site:eurekamag.com OR site:researchgate.net
"Enhancing domain generalization in rotating machinery" diffusion "fault" site:arxiv.org OR site:github.com OR site:ieeexplore.ieee.org OR site:hal.science
"Enhancing Bearing Fault Diagnosis in Real Damages" "vibration" Paderborn testbench PDF dataset
"An Auxiliary Branch Semisupervised" vibration signal data bearing unseen working condition dataset "domain" code
"MCC5-THU" "CGSA" condition-guided diagnosis code implementation data current vibration six channels github
"Replay-guided Test-time Adaptation" gearbox motor "vibration" code implementation github "current" Wang data
"A Unified Multimodal Domain Generalization Framework" "IMDGFD" data acquisition sensor PU current sensor signal fault pdf dataset code github
"EviMGDN" vibration current pmsm github acoustic "dataset" fault diagnosis open repository data signals
"A Subspace Collaborative" "code" online fault diagnosis bearing SC-CTTA github motor
"Multimodal Adaptive Signal Fusion" "LPMEs" frequency input vibration transfer Github MASFD modes subbands
```

</details>

## Stage 3C

2026-12-19 · [X01b 全部位置及去重](../tables/stage3c_x01b.csv) · [证据索引](../analysis/stage3c.md)

| 批次 | 执行及观察 | 可用记录 |
| --- | --- | --- |
| IEEE X01b | [Command Search](https://ieeexplore.ieee.org/search/advanced/command) 完整复用 Stage 3B 的 X01 实际式，All Metadata，无新增过滤。默认排序，单页数量由 25 改为 50，显示 1–40 / 40 | 40 个不同编号。按页面转录与原表关联，未取得平台原始批量导出 |
| IEEE X03 | 按 Stage 3B 适应专式提交，随后浏览器访问受限，未能读取结果 | 未知 |
| IEEE X02 | 泛化专式入口返回 HTTP 420，未提交 | 未知 |
| W | Web of Science Core Collection 转到 Clarivate 登录页，未执行 | 未知 |
| S | Scopus 检索入口显示 Site Unavailable，复试仍为 HTTP 403，未执行 | 未知 |

本轮先按 IEEE 编号与前轮对齐，再按 DOI 去重及核对题名。新旧两次的前 24 个编号顺序相同，本轮第 26 条是前轮第 25 条。前轮全部 25 个 IEEE 编号均在本轮出现，不能据此断定前轮未见的 15 条与本轮新增编号完全一致。另有本轮第 27 条与既有 C04 同 DOI。故本轮 40 条中 26 项在原候选池，14 项新增，合并为 121 项。新条目 3 项 U、11 项 B，均按临时筛选去向编码。前轮筛选表、33 项复核表和详细文献矩阵分母各自保留。

**核验层次。** 1–24 核编号并沿用原 X01 的摘要和题录。26–40 逐篇读取 IEEE 文献页摘要与 DOI。第 25 条在结果页取得编号 11424406，用[题录索引](https://kesifaraci.com/index.jsp?fields=authors&modul=advantage-search&operator=or&p=1&searchword=Ayca+Ak)关联 DOI，再以[作者上传版本 Data Description](https://www.researchgate.net/publication/401795956_Hybrid_Learning_Framework_for_Motor_Fault_Diagnosis_via_Optimized_Wavelet-Based_Time-Frequency_Analysis_and_Deep_Feature_Classification)复核题名与振动输入。该行仍待正式导出复查。第 27、33 条另核代码或正文，见[复核记录](../analysis/stage3c.md)。定向查找使用文献号 11424406、DOI 10.1109/ACCESS.2026.3672016、DMGAT CWRU TEP、RubNet sensor vibration 和第 29 条完整题名，仅用于验证已定位论文。

X01b 保留原批次的筛选身份，前 24 项的 decision 沿用 X01。逐项深度复核后的用途另查 [Stage 3B-2](../tables/stage3b2_review.csv)。结果页转录与数据库原始导出分列。收到正式导出后以编号和 DOI 对比，单独记录变动，不用排序覆盖旧行。

## Stage 4A

2026-12-21 · [第 1–4 章主稿](../paper/draft/main.md) · [逐项数值表](../tables/stage2b_comparisons.csv) · [C02 与 D01 复算](../analysis/reproduce_stage3b2.py) · [前轮证据索引](../analysis/stage3c.md)

本轮以正文查证和向后追引为主，未新增数据库批次。沿用 12 月 19 日的 X01b 候选口径，121 项仍为候选工作。新增 F01 为通用方法参考，单独登记，不能当作新增机械实验或三库命中。原作者稿与正式版同题时，数字仅对应下列所读版本。

| 正文位置 | 来源与查证内容 | 本轮处理 |
| --- | --- | --- |
| §2.2、§3.1 | [Ren 等](https://www.mdpi.com/2075-1702/14/11/1285) §3.1 及表 3，[Li 等](https://www.mdpi.com/2075-1702/14/2/251) 数据预处理与 §3.4，[Huang 与 Tong](https://www.mdpi.com/2079-9292/15/8/1631) 自建试验划分 | 复核声发射采样率，按 2048/51200 与 80/2000 换算两个 40 ms 窗口。目标工况内留出验证集单列 |
| §3.2 | [Sowmya 等](https://www.diva-portal.org/smash/get/diva2%3A1984957/FULLTEXT01.pdf#page=11) 表 7、9，[Ali 等作者稿 v1](https://arxiv.org/html/2510.15547v1) 图 5、6，[Wang 等](https://www.mdpi.com/2076-3417/16/9/4310) 表 11、12 | 以部件、类别和留出协议逐层核对。3000 r/min 的逐类表与跨速结果不能直接拼接 |
| 图 3A、§4.1、§4.3 | [Xia 等作者稿 v2](https://arxiv.org/abs/2512.24679v2) §3.2，表 3–7 | 原始任务名 T1–9。按同一任务分别用表 6 的电流减声学、表 7 的遮挡声学后得分减遮挡电流后得分。后一个差值等于电流损失减声学损失。9 项均为前负后正，未使用单轴振动遮挡作等强度对照 |
| 表 3b、§4.2 | [Zhao 等期刊全文](https://re.public.polimi.it/bitstream/11311/1306466/1/1-s2.0-S0952197625025904-main.pdf#page=9) §4.1 与表 4–7 | 仅用双模态完整的场景 1。将 A03-motor 每项任务的 M4 和 MUGTN 按 M1 参照配对。两条相对 M1 的差值相减，得到 MUGTN 相对 M4 的变化，不能解释为单个模块的因果贡献 |
| §4.1 | [SimMMDG](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f88bec15cc4cb56b432ee040bb63f94f-Abstract-Conference.html) 摘要，以及由 D01 参考文献追引的 [Li2026GMP v1](https://arxiv.org/html/2603.14175v1) Preliminaries、训练目标与表 2 | 按英文完整题名检索 GMP。F01-EPIC、F01-HAC 两行分别登记音视频实验。机械训练对照只取 D01，未将 F01 的音视频数值并入 |
| §4.3 | [Kaya 与 Esmaeili Jobani](https://www.mdpi.com/1424-8220/26/12/3829) 表 3、6、8 及验证划分说明，[Dong 等作者稿 v1](https://arxiv.org/html/2605.06643v1) §2.3、表 2、10、附录 C.2 | C02 按单次与多种子分列，补充包本轮未取得。D01 在每一方向内减 ERM，排除 Oracle，再对方向等权汇总 |

图 3A 与表 3b 使用逐任务显示值。引用论文的平均结果时直接使用原表均值列。例如 A02 的声学遮挡损失按原表均值之差为 88.32−87.45=0.87 点，若改用九列已舍入数值逐任务计算再平均则约为 0.88 点。表内任务共享训练条件，本轮复算未作独立样本显著性推断。

## Stage 4B

2026-12-21 · [中文主稿第 5–6 章](../paper/draft/main.md#5-无标签部署中哪些信息可以用于适应) · [表 5a–c 复算与核对](../analysis/reproduce_stage4b.py)

本轮定向复核已有研究、代码和公开结果，未新增检索批次、候选或纳入数。保留大纲 V1.1，将单通道配对案例用于 §6.4 回答 RQ3，第 7 章继续负责比较多项研究的实验组合。未重新训练模型。

| 位置 | 核查来源 | 取值与限制 |
| --- | --- | --- |
| §5.1、表 4，A20 | [主程序的加载与评估](https://github.com/ZhuMengliang/DtCC_TTA_MFD/blob/039b1171e27495a600d81c929d67661378b8bb0d/main_Tar.py#L65-L137)、[运行入口](https://github.com/ZhuMengliang/DtCC_TTA_MFD/blob/039b1171e27495a600d81c929d67661378b8bb0d/main_Tar.py#L197-L245)、[循环与输出](https://github.com/ZhuMengliang/DtCC_TTA_MFD/blob/039b1171e27495a600d81c929d67661378b8bb0d/TTA_Utils/tta.py#L36-L158) | 更正前稿 A20 批量。入口第 200 行显式设为 128，再创建训练器与加载器。两步中的第二次前向计分。程序构造源加载器，所核更新路径未用源样本回放。不能将 128 推及论文全部实验 |
| §5.1、表 4，C08 | [更新函数与测试循环](https://github.com/CHAOZHAO-1/SGTA/blob/49944eb5f40bff1d0f50962800534db4697e240f/SGTA_Testing.py#L16-L148)、[主调用](https://github.com/CHAOZHAO-1/SGTA/blob/49944eb5f40bff1d0f50962800534db4697e240f/SGTA_Testing.py#L184-L210) | 批量 100，入口阈值 0，按最大概率加权，复制模型后同批更新并重推，逐批重新创建优化器 |
| §5.1、5.3、6.4，A18 | [Liu 等作者稿](https://arxiv.org/pdf/2608.21302#page=4)算法 1、§IV、表 V–VI | 非空集更新，先输出再筛选。耗时、吞吐、显存均来自齿轮箱表 V，显卡为 RTX 5090。表 VI 的 77.9、86.8、91.8 均为准确率百分数，未配齐常规基线接同一在线模块 |
| §5.2 | [Tent](https://arxiv.org/abs/2006.10726)、[CoTTA](https://arxiv.org/abs/2203.13591)、[READ](https://openreview.net/forum?id=TPZRq4FALB)、[选择性适应](https://proceedings.mlr.press/v267/chen25ch.html) | 作为方法参考，分别用于归一化、平均教师与恢复、跨模态注意力及单模态偏移下的选择。未计入机械实验 |
| 表 4、表 5a、§6.2，A16 | [Wang 等作者稿 v1](https://arxiv.org/html/2605.22028v1) §II–III、表 I，核对[逐项记录](../tables/stage2b_comparisons.csv)的 36 组冻结及两种更新 | 比较原表 Without Update、Without Replay 与 Proposed。三列均值逐行相符。五次试验的场景均值用于计数，条件下界的[推导与敏感性检查](../analysis/stage3b2.md)不恢复真实逐类召回 |
| 表 4、表 5b–c、图 4，C09 | [排序与前向实现](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/tta.py#L49-L160)、[流级输出](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/tta.py#L250-L270)、[原始结果](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part6/p6_streams/tta.csv) | 复核固定提交的程序和结果。四种顺序下均以更新前的 logits 计分，批统计已生效。设置 16 的实验中冻结路径内部按 256 分块，无批统计更新。若末批仅一例，批统计路径复用前一例并按索引回填。未假定测试流有独立逐窗观测 |

在仓库根目录运行 `python3 analysis/reproduce_stage4b.py` 可用归档表检查正文表 5a、5b 和 5c。附加上述原始结果的路径即可先核对 720 个配对单元形成的 88 行汇总。本轮从 39,600 条结果中按 [Stage 2C 条件](../analysis/reproduce_stage2c.py)筛出 FD 的 10 方向 × 3 种子 × 4 顺序 × 2 起点 × 3 规则。复算与[归档表](../tables/stage2c_fd.csv)一致。脚本默认按归档的四位小数计算，两位小数展示值另与原记录直接计算的结果核对。图 4 沿用 [Stage 3C 脚本](../analysis/reproduce_stage3c.py)生成的版本。

表 5b 按方向先对三次种子取均值，正向计数以严格大于零为准。表 5c 的统计量部分为两组当前批 BN 相对冻结的增益差，附加参数更新部分为两组 Tent 相对当前批 BN 的增益差。两项都按增强减常规，和为 Tent 总交互差。该分解比较三种独立运行规则，依赖选定的中间参照，不分配因果贡献。

## Stage 4C

2026-12-21 · [八章主稿与中英文摘要](../paper/draft/main.md) · [表 6b–c 复算脚本](../analysis/reproduce_stage4c.py) · [大纲 V1.1](../paper/outline.md)

本轮沿用现有题录，定向核对原表、公开测试入口及逐次结果。未新增数据库检索批次，未将既有 121 项候选作为纳入量。第 6 章保留起点与增益的定义和图 4，第 7 章按研究核查对照，第 8 章将三项问题放在同一批记录上讨论。摘要中的数量均指具体研究内部的比较。

| 主稿位置 | 对应材料 | 取值与限制 |
| --- | --- | --- |
| 摘要、§8.1 | [Xia 等作者稿 v2](https://arxiv.org/html/2512.24679v2)表 6–7，[Zhao 等期刊版](https://doi.org/10.1016/j.engappai.2025.112559)表 7，[Wang 等作者稿 v1](https://arxiv.org/html/2605.22028v1)表 I | A02 九项任务按独立模型、遮挡损失分别比较。A03 电机 T12 沿用表 3b 的 M1、M4 与 MUGTN。A16 的 22/36 和 −10.86 点仅指在线库相对冻结 DANN 的场景变化 |
| 表 6a、§7.1 | [Dong 等作者稿 v1](https://arxiv.org/html/2605.06643v1)表 2、10，[方向明细](../analysis/research_gaps.md)，[Liu 等](https://arxiv.org/pdf/2608.21302#page=9)表 VI，[DiagConTA 前轮全文核对](../analysis/stage3b2.md) | D01 两种源域设置分列，均为冻结。A18 为齿轮箱。C07 图 6(a) 与表 III 未据相同聚合口径配齐，正文沿用前轮记录 |
| 表 6a 后 | [PADG](https://doi.org/10.1016/j.jii.2026.101237)摘要与实验预览，[SGTA](https://doi.org/10.1016/j.engappai.2026.116303)预览和[测试入口](https://github.com/CHAOZHAO-1/SGTA/blob/49944eb5f40bff1d0f50962800534db4697e240f/SGTA_Testing.py#L184-L210) | PADG 完整消融尚待全文。SGTA 该入口逐任务加载 PEM 后先普通测试再适应，不能据此判定论文中其他训练起点的实验是否实施 |
| 表 6b、§7.2 | C09 [固定版本的逐次结果](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part6/p6_streams/tta.csv)，[88 行归档](../tables/stage2c_fd.csv)，[前轮敏感性分析](../analysis/stage3c.md) | FD 单通道，条件见 Stage 4B。每条规则分别按十个方向和四种顺序比较常规与偏移增强两组的适应增益。两条规则共享同一冻结参照 |
| 表 6c、§7.3 | [Iwasawa 与 Matsuo](https://papers.nips.cc/paper_files/paper/2021/file/1415fe9fea0fa1e45dddcff5682239a0-Paper.pdf#page=7)表 1，[Jang 等](https://arxiv.org/pdf/2207.10792#page=17)表 1、5，[A45、A46 逐项记录](../tables/stage2b_comparisons.csv) | 取原表均值和 Terra 列。T3A 用 † 行，TAST 固定 ResNet-18，排除 TAST-BN。两者只作跨领域计算参照 |
| §8、表 7 | 第 3.2、4.2、6.2、6.4 节定义与[研究问题判据](../analysis/research_gaps.md) | 逐类分解为综述作者提出的比较路径，需相同样本及权重。三组优先实验为建议，不计为已实施 |

**两种判据分别计算。** 用相同训练起点的适应结果减冻结结果，按三个种子平均。两种起点的平均增益严格异号共 14 项，常规组均为正。三个种子各自均重现该正负组合的共 4 项。它们是 α=1 的 3→2（当前批 BN、Tent 各一项），α=0.1 的 0→3（Tent），以及按类连续的 0→1（Tent）。两个规则共用部分结果，不能解释成四项独立研究。另一个判据比较终点差与交互差，异号共 18 项。两种计数有重叠，不能相加。

**复算办法。** 在仓库根目录运行 `python3 analysis/reproduce_stage4c.py`，用归档表核对 80 项组合的方向计数、终点与交互差异号数和表 6c。附加固定版本的 `tta.csv` 路径才能核验逐种子一致性。本轮已核对全部 720 个匹配单元，重新生成的 88 行与归档相同。表 6a 的 HUST 比较用 `python3 analysis/reproduce_stage3b2.py`，1 点敏感性检查用 `python3 analysis/reproduce_stage3c.py /path/to/tta.csv`。表 5a–c 沿用 Stage 4B 脚本。未在仓库中分发原始数据，也未重新训练模型。

## Stage 5A

2026-12-22 · [审稿记录](../analysis/stage5a.md) · [编号与查询位次](../tables/stage5a_ieee.csv) · [复算](../analysis/reproduce_stage5a.py)

### 数据库实查与记录单位

IEEE Xplore 的 Command Search 使用 All Metadata，沿用 Stage 3B 的两式。按下列顺序分别运行 X02 与 X03，在页面上不限制年份或文献类型，按结果出现顺序记录文献编号和显示年份，随后保留 2020 年至本次检索日可见的记录。位次仅用于追溯当次分页，不代表证据等级。未取得完整的数据库原生题录导出。

```text
("All Metadata":"fault diagnosis" OR "All Metadata":"fault classification" OR "All Metadata":"fault detection") AND ("All Metadata":"domain generalization" OR "All Metadata":"domain generalisation" OR "All Metadata":"unseen domain" OR "All Metadata":"out-of-distribution generalization")

("All Metadata":"fault diagnosis" OR "All Metadata":"fault classification" OR "All Metadata":"fault detection") AND ("All Metadata":"test-time adaptation" OR "All Metadata":"test time adaptation" OR "All Metadata":"test-time training" OR "All Metadata":"online adaptation" OR "All Metadata":"continual test-time adaptation" OR "All Metadata":"test-time domain adaptation")
```

| 批次 | 页面条数 | 窗外 | 年份范围内 | 采集字段 |
| --- | ---: | ---: | ---: | --- |
| X02 泛化 | 100 + 100 + 84 | 1 | 283 | 编号、年份、位次，已按编号回填部分旧题录 |
| X03 适应 | 27 | 8 | 19 | 编号、年份、位次、题名及部分 DOI |

两式共有 311 个检索位置，重复编号为 11703767、11737673、11567749。合计 308 个不同编号，剔除 9 个早于 2020 年的编号后剩 299 个。保留窗外行以便还原分页。对每个检索式按一基位次计算 Σ[位次 × (编号 + 37 × 年份)] mod 1 000 000 007，采集端和归档结果分别为 98455652、434726997。这项校验用于发现转录差错，不能验证题名、DOI 或索引覆盖率。

- [X01b](../tables/stage3c_x01b.csv) 的全部 40 个编号及年份均匹配。X03 窗内 19 项中，3 项已见于 X01b，另有 5 项与早期候选题名匹配，按同工作线索处理。11695071 对应 Liu2026CGSA 的题名，原稿数字仍归于所读预印本，发表版数值待对照。
- 其余 11 项中，3 项列入 G02–G04，2 项优先取全文，6 项根据题名标记任务或设备边界待核。优先项为 [11808281](https://ieeexplore.ieee.org/document/11808281/) 的类别先验如何获得及是否影响在线预测、[11151301](https://doi.org/10.1109/TIM.2025.3606021) 的少样本标签在何时参与。题名判断不等于排除决定。
- 299 个窗内编号中，254 个未与旧候选建立上述关联，其中 243 个 X02 编号仍缺题名。空 DOI 或题名表示本轮未取得。各列的 key 可来自旧筛选表，未必进入 BibTeX。应先补齐题录，再做 DOI、题名、作者和版本归并。不得将 254 当成新论文数，也不得将 299 与原 121 相加。
- Web of Science 入口重定向至 Clarivate 登录页。Scopus Advanced Search 首次及重试均显示 Site Unavailable。两库均未获得检索结果，命中数未知。保留 Stage 3B 的 W、S 检索计划。未完成跨库筛选，暂不生成最终流程图。

### 定向追查及证据定位

另按 Paderborn、current、vibration、leave-one-condition-out、macro F1 等词组合追查，按题名、作者和 DOI 回查适应研究。网页定向追查不计入三库命中数。以下 G01–G04 是[矩阵](../tables/literature_matrix.csv)中的查证编号，与正式筛选结论分开。

| 工作及原始材料 | 原文或实现所见 | 本文处理 |
| --- | --- | --- |
| G01 [Bian 等全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13517865/) §§4.3、5.6，表 6、图 7 | K001、KI04、KA04 三只轴承，四工况留一。相电流初筛与电流加振动确认。全窗口初筛 24.38、始终确认 91.08。5% 校准时全输入模型用每折前 24 窗估计特征统计量 | 拆分 G01-source、G01-buffer。每折余下 480 − 24 = 456 窗上，以同后缀的 90.90 为参照，96.44 − 90.90 = 5.54。宏 F1 按 0–100 标度。图 7 阴影为工况均值范围，不能当作置信区间。策略级的 91.91 与全输入模型的 96.44 分列理解 |
| G02 [Han 等](https://doi.org/10.1109/TMECH.2026.3698965)，X03 第 10 项 | [精简演示](https://github.com/Jay0804/DSDA/blob/6703a6852a1c7c54c9ea9a9a5f654f053fa39196/README.md)、[配置](https://github.com/Jay0804/DSDA/blob/6703a6852a1c7c54c9ea9a9a5f654f053fa39196/opt.py#L21-L57)、[分窗与组流](https://github.com/Jay0804/DSDA/blob/6703a6852a1c7c54c9ea9a9a5f654f053fa39196/gearbox_data.py#L62-L204)、[训练与计分](https://github.com/Jay0804/DSDA/blob/6703a6852a1c7c54c9ea9a9a5f654f053fa39196/dsda_trainer.py#L242-L341) | 仅静态查代码。先保存预测，逐批 partial_fit，每 8 批另更新提取器并重拟合分类器。初始化位于轮次循环外。相同稳速文件的窗口可能跨集合，未测实际交集。六通道振动不作为多物理输入证据 |
| G03 [Han 等题录](https://doi.org/10.1109/TIE.2026.3753362)及[摘要](https://eurekamag.com/research/112/847/112847530.php)，X03 第 2 项 | 样本可信度、记忆及在线优化 | 仅作方法线索，实际输入、预测时点及逐类结果待全文 |
| G04 [Zhu 等题录](https://dblp.org/rec/journals/tase/ZhuLFXWC26.html)及[摘要](https://www.researchgate.net/publication/404467395_Test-Time_Domain_Adaptation_With_Time-Frequency_Consistency_and_Instance-Aware_Batch_Renormalization_for_Online_Machinery_Fault_Diagnosis)，X03 第 5 项 | 时频一致性与实例感知批重归一化 | 不由两个表示域推断物理模态数，具体层和评价流待全文 |

### 复算边界

[Wang 等表 I](https://arxiv.org/html/2605.22028v1)用[原逐场景差值](../tables/stage2b_comparisons.csv)按 UC、KC 分组，先在场景内减冻结 DANN，再对 18 个场景等权平均。C09 沿用 Stage 4C 的 720 个单元。分别判断两个起点的平均收益是否严格异号、终点差与交互差是否严格异号，再按相同的顺序、方向和规则取交集。逐方向计数及 0.5、1、2 点阈值均为事后分析。

运行 `python3 analysis/reproduce_stage5a.py` 核查检索位置、年份、A16 分组和 C09 交叉计数。追加 Stage 4C 所列固定版本的 `tta.csv` 路径可从原始单元重算四项差值，两种入口本轮均通过。G01 直接核对论文显示值，未取得逐窗预测。此脚本不重新访问数据库或运行模型。

## Stage 5B

2026-12-22 · [分析与复算](../analysis/stage5b.md) · [IEEE 逐项登记](../tables/stage5b_ieee.csv) · [arXiv 逐项登记](../tables/stage5b_arxiv.csv)

### 数据库与核对层次

本轮沿用 [Stage 5A](#stage-5a) 的 X02、X03 式和时间窗。重新打开原结果页，按文献号、显示年份和位次逐条核对，X02 为 284/284，X03 为 27/27。原生导出需要个人登录，改从公开页面提取题名、作者和刊源。新增窗内题名 243 条，另补一个 2019 年窗外题名。共 308 个编号有题名，其中 299 个窗内、9 个窗外。归一化题名将英文转小写并移去非英数字，308 个题名均不同。已有 40 个 X01b 编号和另外 5 个旧题名关联，尚未做完跨库版本去重。Stage 5A 原表保留不改。

IEEE 表中 67 项有 DOI，其中 40 项沿用 X01b，16 项从 X03 原始摘要页补齐或核对（另 3 项与 X01b 重合），11 项按题名在公开题录中交叉查找。DOI 比对忽略大小写。未确认字段留空。补查 11427594 详情页时返回 HTTP 420，沿用前轮记录。Web of Science 仍显示 Clarivate 登录页，Scopus Advanced Search 重载后仍显示 Site Unavailable。W、S 式未取得结果集，命中量均未知。

| 队列 | 数量 | 处理依据 |
| --- | ---: | --- |
| A | 12 | X03 本轮查 IEEE 摘要，适应方法或待查对照，含已读作者稿的记录 |
| B | 7 | X03 本轮查 IEEE 摘要，少量目标标签、检测或任务边界参照 |
| P | 37 | 其余 X01b 本轮不重复评级，沿用原表判据 |
| Q | 16 | X02 其余记录中优先词命中，已有部分题录回查，含任务边界 |
| T | 227 | X02 其余记录未命中优先词，保留待查摘要 |
| Y | 9 | 早于主窗，保留检索轨迹 |

队列只表示这张表的处理路径，独立于矩阵中 P、B 等证据等级。先按年份，再按 X03、X01b、题名规则依序赋值，每个编号只落入一个队列。Q 使用下式，不区分大小写。缺少关键词无法排除论文在实验节使用多种信号。

```text
adaptation|online |deploy|multi[- ]?modal|multi[- ]?sensor|sensor fusion|source[- ]?free|test[- ]?time|multi[- ]?channel|multi[- ]?signal|cross[- ]?modal|acoustic|vibro|sensor heterogeneous
```

### 全文索引与追引

以下四组检索分别请求最多 24 条 arXiv 全文片段结果，单次文本预算 8 900 tokens。仅登记实际返回文本中可识别的编号，按检索顺序记为 1–4，组内分别为 12、18、18、8 个编号，合并得 43 个。5 个早于 2020 年。片段检索按相关性返回，不能作为数据库全量统计。prior_hint 仅表示与旧表编号或归一化题名匹配，版本和正式纳入另判。

```text
"fault diagnosis" "test-time adaptation" "multimodal" (motor OR bearing OR gearbox)
"fault diagnosis" "test-time adaptation" "domain generalization" machinery
"fault diagnosis" "test-time adaptation" "vibration" "current" motor
"fault diagnosis" "online adaptation" "vibration" "acoustic" machinery
```

另用中英文网页检索追查全文、出版版本、数据说明和代码。代表式如下。上述批次和定向网页追查分别统计。

```text
"test-time adaptation" "multimodal" fault diagnosis vibration acoustic motor gearbox bearing test time fusion dataset 2026
"多模态" "测试时自适应" 轴承 电机 变工况 声振 故障诊断 测试时间自适应 在线
"test-time adaptation" "Paderborn" "motor current" vibration fault diagnosis Paderborn PU unsupervised TTA test time normalization
"MCC5" "test-time" motor dataset adaptation github fault diagnosis "MCC5-THU" input channels 6 acceleration
"online adaptation" "MCC5-THU Motor" "current" dataset label MCC5 fault diagnosis github classifier input three-phase vibration test time adaptation
"adaptive generalization" Chao Zhao SGTA fault diagnosis source github TTA PDF ablation dynamic environments TTA prototype
```

重点核查三条路径。其一从 [G01 正文与附件](https://pmc.ncbi.nlm.nih.gov/articles/PMC13517865/)按输入通道、校准索引、漏报定义、确认启用率和测试集合复算。其二回查 [A18 表 IV](https://arxiv.org/pdf/2608.21302#page=7)和 [A16 表 I](https://arxiv.org/html/2605.22028v1)，保留场景与类别的区别。其三查阅 [KAIST 动态阈值](https://arxiv.org/pdf/2609.16314#page=12)、[目标微调 §3.6.1](https://arxiv.org/pdf/2508.07536#page=6)、[电流与振动目标微调](https://arxiv.org/pdf/2502.17524#page=7)和[声振迁移](https://arxiv.org/pdf/2310.14796)，将二元告警和目标微调单独列为参照。

### 记录与后续

矩阵新增 G01-random 和 A18-motor-SupCon 两行协议，另增 H01、H02 两篇摘要级候选。A18 期刊 DOI 写入 IEEE 表，数据仍指向所读作者稿。公开补充表验证不涉及重新训练或重发原始附件。共 77 个矩阵工作、94 行协议和 91 条题录。仍需补两库、核查 Q 和 T 的题摘、关联版本并记录全文取回及排除原因，暂不输出最终纳入数、图 2 或缺失对照在全领域的占比。

## Stage 5C

2026-12-22 · [逐项复筛表](../tables/stage5c_review.csv) · [定性及复算结果](../analysis/stage5c.md) · [主稿表 8](../paper/draft/main.md#83-证据范围与不确定性)

### 选择原则与核查范围

以 Stage 5B 结束时的证据库为起点，定向选择能改变三个问题判断的研究。RQ1 取有独立训练、测试干预、分工况或逐类对照的工作。RQ2 优先同流冻结与适应、初始校准、错分与报警记录。RQ3 优先存在不同源端起点、冻结与适应消融、可复算输出或易被误读为完整四格的表。保留单通道、同物理多测点、检测和需要已知正常参照等边界案例，以核实它们能回答的范围。排除电池健康估计和非机械任务对核心结论的直接支撑。未纳入个人未发表实验。

按工作标识去重，29 项共 32 组，D01 的两种源设置、A18 的两种设备、G01 的两种校准分别列行。28 项可对应文献矩阵，WENA 沿用 [IEEE 表](../tables/stage5b_ieee.csv)的 IEEE11703767，不新增正式纳入或题录。此次为问题导向抽查，未做第二名独立筛选者复核。下列数字不进入最终检索流程图。

| 本轮可用材料 | 工作数 | 范围 |
| --- | ---: | --- |
| 全文 | 16 | A02、A15、C01、C02、D01、G01、A16、A17、A18、C05、C06、A23、A24、A25、E04、C09。核查实验设置和相应表图，按实际可得版本记录。G01 加查 S1，C09 通过作者稿镜像及固定版本结果交叉核查 |
| 前轮全文记录 | 2 | A03 机构页可达但未重新取得 PDF，C07 正文未重新取得。沿用 [Stage 3B-2](../analysis/stage3b2.md)与存档提取，仅重算可核数字 |
| 代码 | 3 | A20、C08、G02 仅对指定提交做静态检查，文件与行号见复筛表及报告 |
| 摘要或预览 | 8 | PADG、A22、A26、G03、G04、H01、H02、WENA。含仅检得题录或前轮摘要的线索，待全文复审 |

### 检索途径和判定

按题名、DOI、arXiv 编号回查出版商、机构库、作者预印本、补充材料和 GitHub。为查找可补齐对照的公开版本，另执行以下通用网页检索。表内同行为同组查询，排序不作筛选标准。该过程不能替代 Web of Science 或 Scopus 的数据库导出。搜索片段只作定位线索，不据此认定全文缺项。

| 组 | 查询 |
| --- | --- |
| 1 | `"PADG" prototype-guided domain generalization imbalance-aware UIDG-TTA ablation Hong Wang pdf target fault diagnosis github`、`"Robust machinery fault diagnosis via prototype-guided domain generalization" full text pdf filetype:pdf` |
| 2 | `"Adaptive generalization" "SGTA" fault diagnosis pdf 116303 site:polimi.it OR site:sciencedirect.com OR site:researchgate.net OR site:hal.science`、`"SGTA" "PEM" "fault diagnosis" online ablation source Chao Zhao paper pdf supplementary github` |
| 3 | `"DiagConTA" 85.88 91.10 SDUST pdf prototype site:edu.cn OR site:researchgate.net OR site:arxiv.org OR site:github.com`、`DiagConTA "prototype" fault diagnosis filetype:pdf Chen` |
| 4 | `"ODFD" Wanying "Test-Time Adaptation" rotating machinery full manuscript data source prototype incremental pdf 3741562`、`"WENA" test time adaptation decoupling "diagnosis" WAVELET physical statistical shifts PDF Jingcheng Wen` |
| 5 | `"Class-Prior-Constrained Online Adaptation" "EATA-Prior" SEU results pdf Mou machine TTA paper`、`"A Cross-Domain Online Diagnosis Framework" CDODF target label shots CLIP pdf repository github` |
| 6 | `"credibility-guided" "test-time" MCCDA "motor" "fault" pdf code github multichannel real motor channels Pengyu Han`、`"dual-stage dynamic adaptation" rotating "IEEE" online changing speed Zeyi Liu pdf gearbox sensor data` |
| 7 | `"Time-Frequency Consistency" "TFCTA" Online Machinery code pdf ablation full text github`、`"online adaptive fault diagnosis" "memory bank" Kangkai Wu test time adaptation ablation pdf github bearing data` |
| 8 | `"fault diagnosis" "multimodal" "test-time adaptation" "vibration" mechanical motor bearing acoustic multiclass fault class recall online domain generalization 2026`、`"online adaptation" "multimodal" "bearing" "test-time" fault recognition acoustic current motor domain generalization 2026` |
| 9 | `"MCC5-THU" "CGSA" source code github fault diagnosis Jiaming Liu motor channels adaptation dataset offline repo`、`"Replay-guided Test-time" Yakun Wang fault adaptation Github online motor 6 vibration current signals motor MCC5 github` |
| 10 | `"STraTA-Factory" full text frequency detection adaptive data pdf`、`"online" "vibration" "acoustic" test time domain adaptation industrial mechanical fault condition "multimodal" 2026 classwise fusion test mechanical` |
| 11 | `"A subspace collaborative continual" "fault diagnosis" filetype:pdf bearing online TTA ablation`、`"TARD" "test-time" "fault diagnosis" inference ablation 112135 sensor dataset model data source PDF` |

复筛表的 `access` 表示本轮主要取证途径，`limit` 表示具体判断首先受到哪一种限制。“报告”指已核表图的粒度不足，“设计”指指定实验未形成所需成组对照，“协议”指输入、标签、时序或指标不同，“代码”限于所读实现，“获取”表示关键原文仍待取得。以上均不等于作者确认未实施。RQ2 先比相同评分样本，再区分宏观结果、工况、场景、真实类别和逐窗错误去向。

`F0_T0_F1_T1` 固定按常规冻结、常规适应、另一训练起点冻结、该起点适应排列。有表示该角色在所列协议中可定位，含代码路径，不能单独证明可比性。缺表示所查对照未配齐，疑表示待核或汇总口径未匹配，异表示指标不兼容，横线表示未据此评价 RQ3。对只有一个起点的通用校准，按第一组列示。只有专门起点时按第二组列示。C09 的第二组为偏移增强，不能等同专门多模态 DG。

复算采用公开汇总数与作者结果文件。记录共享比例、分段差、缺格范围和种子一致性为本文事后核查，不作为原作者报告或独立重复试验。输入版本、哈希与运行方式见[复算说明](../analysis/stage5c.md)。本轮不改动历史检索批次。

## Stage 6A

2026-12-22 · [综述逐篇比较](review_comparison.md) · [主稿](../paper/draft/main.md) · [复算脚本](../analysis/reproduce_stage6a.py)

**目的与材料。** 本轮针对创新性与已有覆盖，不扩大原始研究纳入统计。先按 Stage 3A 的 14 篇综述题名与 DOI 回查期刊页面、可读作者版本和索引。对无 DOI 的 Xiao 与 Snoek 用题名及 arXiv 号。另做下列 10 组网页补查，寻找能挑战三个贡献主张的综述及相关基准。每行列同组查询，排序随页面变化，未将网页展示条目计作数据库检索分母。

| 组 | 查询 |
| --- | --- |
| S6-01 | `"test-time adaptation" "fault diagnosis" survey review machinery online deployment domain generalization diagnosis TTA 2026 review`、`"test-time adaptation" "rotating machinery" review fault diagnosis review test time adaptation survey continual TTA` |
| S6-02 | `multimodal fault diagnosis survey multimodal domain generalization test time adaptation vibrations rotating machinery 2026 multi-source review mechanical review`、`机械 故障诊断 多模态 域泛化 测试时自适应 综述 2026 变工况` |
| S6-03 | `test-time adaptation benchmark study impact of source training domain generalization effects initial model test-time adaptation survey interaction TTA DG`、`"test-time adaptation" multimodal adaptation survey modality imbalance missing modalities class-wise benchmark test-time adaptation 2026 multimodal generalization` |
| S6-04 | `"fault diagnosis" domain generalization review protocols data leakage generalization unseen operating conditions vibration survey benchmark 2026`、`industrial rotating machinery fault diagnosis "multimodal" "review" 2026 class faults feature fusion multisensor current review multimodal rotating machinery fault diagnosis review challenges` |
| S6-05 | `"multimodal domain generalization" "multimodal test-time adaptation" survey review work 2026 benchmark multimodal OOD perspective fusion multimodal distribution shifts survey`、`2026 "Multimodal Test-Time Adaptation" "A Survey" test-time multimodal taxonomy adaptation methods survey review TTA` |
| S6-06 | `"域泛化" "故障诊断" "研究进展" 机械 故障 域泛化 综述 10.1360/SST-2024-0149 泛化 验证`、`"Domain generalization for cross-domain fault diagnosis" benchmark application-oriented DGFD review protocol benchmark results source 2024` |
| S6-07 | `"fault diagnosis" "test-time adaptation" review survey rotating machinery industrial intelligent fault diagnosis TTA new surveys site:sciencedirect.com OR site:ieeexplore.ieee.org OR site:link.springer.com`、`"fault diagnosis" survey "test-time adaptation" including machinery adaptation source-free domain adaptation survey cross-domain rotating machinery fault diagnosis SFDA review 2026 industrial` |
| S6-08 | `"How" "source training" effects "test-time adaptation" domain generalization TTA benchmark ERM initial models online adaptation on top of domain generalization gains Pitfalls` |
| S6-09 | `site:sciencedirect.com "S1474034624007146" "Domain generalization for rotating" benchmark "task"`、`site:ieee-jas.net "applications of domain generalization" fault diagnosis figure appendix PDF JAS.2025.125120 filetype:pdf` |
| S6-10 | `"Beyond Model Adaptation at Test Time" survey Xiao IEEE DOI 2026`、`"Advances in Multimodal Adaptation and Generalization" survey Dong official latest version arxiv adaptation` |

**选择与版本。** 优先保留直接讨论机械诊断、传感器评价、工况迁移、在线适应、源端训练或实验验证的综述。优先核对原刊正文、章节及图表，作者版本另标。S6-04 定位 Horvath、Bhusare 与 Sayyad 以及 Zhao 等的综述。S6-02、S6-06 查到并核对 Shao 等，S6-06 另核 Zhao 等题录和摘要。按 DOI 或预印本编号去重，以上 4 篇补入[题录库](../references/references.bib)。Shao 与 Xiao 两文虽作者重叠，刊源和 DOI 不同，分别登记，不以两篇综述作为两次独立实验验证。Zhao 等兼有基准，仅在综述对照中计一次。已入库的原始基准与方法不重复作为综述计数。

**取证限制。** 18 篇中，10 篇核到相关正文，8 篇为摘要、图题或预览。仅能从后者确认已提及的内容。最接近的通用研究和机械综述用于检查既有先例，期刊级别不作为研究结论的替代。尚未完成 WoS 和 Scopus 正式结果集的归并。综述数、原始研究与方法条目数、复筛组数、正文引文数分别统计。题录库现含 18 篇综述及矩阵关联的 77 项工作，共 95 条。原始证据矩阵保留 94 行协议。

**新增检查。** G01 的权重和 C09 的方向均沿用已读结果作事后敏感性分析。权重在工况均值间分配，未假设故障发生率。C09 沿用 Stage 4C 展示的单通道方向 3→2，保持规则为 Tent，分别核对四种流顺序。均不作总体概率推断。复算脚本在无参数时读取仓库记录，提供 Stage 5C 指定的 S1 和 Part 6 文件时从公开记录交叉核验两张衍生表。

## Stage 6C

2026-12-22 · [逐项去向](../tables/stage6c_screening.csv) · [筛选与复算核验](../analysis/stage6c.md) · [图 2](../paper/figures/fig2_screening.svg)

**统计边界。** 对 Stage 6B 基线中可逐条回查的批次做回溯归并，不将后续网页推荐量作为独立数据库命中。原始式子、检索日和位次见 [3B](#stage-3b)、[3C](#stage-3c)、[5A](#stage-5a)、[5B](#stage-5b)。前期 107 项与 X01b 的 40 项有 26 项重合，得 121 个编号，包含早期追引。扩展结果按 2020 年及以后统计。IEEE 窗外 9 项和 arXiv 窗外 5 项留在原表。时间限制只作用于增量，前期已列的早期定义性文献仍保留。

| 顺序 | 输入量 | 与已有编号重合 | 新增 | 累计 |
| --- | ---: | ---: | ---: | ---: |
| [3B](../tables/stage3b_screening.csv) 与 [X01b](../tables/stage3c_x01b.csv) 归并 | 121 | 0 | 121 | 121 |
| [IEEE](../tables/stage5b_ieee.csv) 窗内 | 299 | 45 | 254 | 375 |
| [arXiv](../tables/stage5b_arxiv.csv) 窗内 | 38 | 15 | 23 | 398 |
| 矩阵中未被以上来源覆盖的定向追引 F01 和 G01 | 2 | 0 | 2 | 400 |

优先沿用已经核过的工作编号。核对 DOI、预印本号或正式题名与作者，规范化题名仅用于检出冲突。IEEE 旧编号 45 项由 X01b 的 40 项与另 5 项组成。arXiv 表原 14 个关联经核对保留，含 [2603.07054](https://arxiv.org/abs/2603.07054) 和 [11755929](https://ieeexplore.ieee.org/document/11755929/) 的 Xia 等工作。新识别的 [AeroGPT](https://arxiv.org/abs/2506.16225) 与 [11430185](https://ieeexplore.ieee.org/document/11430185/) 题名、作者一致，合并为同一工作。Alam 等的 [2502.17524](https://arxiv.org/abs/2502.17524) 与 [2508.07536](https://arxiv.org/abs/2508.07536) 同作者但题名和编号不同，保留两条，均不作独立的在线更新验证。[10965929](https://ieeexplore.ieee.org/document/10965929/) 与综述层 [Chen2025DG](https://doi.org/10.1109/JAS.2025.125120) 对应，不进入机械实验计数。未索引的同研究多版本仍可能存在。

**补查。** 对 A 队列中原未列入重点表的两项，用完整英文题名加 full text、ablation、github、sensor 等词组合检索。另以 PADG、UIDG-TTA、WENA、MCCDA、TFCTA 配 fault diagnosis、test-time adaptation、pdf 或 code 核查相关记录。重点核查结果及原文入口见[修订记录](../analysis/stage6c.md)。Q 队列的 16 项中，3 项依题名分入对象不符，其余 13 项按英文题名加 abstract 查阅可见摘要或摘要摘录。原表保留原查阅深度，新增判断以筛选台账为准。

| 核查方向 | 公开位置与判断 |
| --- | --- |
| 实际输入与传感器计数 | [10664604](https://ieeexplore.ieee.org/document/10664604/)、[11618913](https://ieeexplore.ieee.org/document/11618913/) 的跨模态、声学描述待核推理输入。[11221242](https://ieeexplore.ieee.org/document/11221242/) 的声谱成分、[10749208](https://ieeexplore.ieee.org/document/10749208/) 的声音图像、[9941970](https://ieeexplore.ieee.org/document/9941970/) 的多尺度振动仅作边界参照 |
| 无源或多域适应 | [10243035](https://ieeexplore.ieee.org/document/10243035/)、[10058437](https://ieeexplore.ieee.org/document/10058437/)、[11009887](https://ieeexplore.ieee.org/document/11009887/)、[10477388](https://pubmed.ncbi.nlm.nih.gov/38512740/)、[11408109](https://ieeexplore.ieee.org/document/11408109/) 的域对齐或无源条件不足以判断同流部署时序 |
| 任务定义 | [11233248](https://ieeexplore.ieee.org/document/11233248/) 振动实时显示和 [10025983](https://ieeexplore.ieee.org/document/10025983/) 换相角误差用于限定范围。[10981655](https://ieeexplore.ieee.org/document/10981655/) 电梯工况评估待核类别定义 |
| 补查预印本 | [2503.08749](https://arxiv.org/abs/2503.08749) 的目标伪标签和 [2502.00545](https://arxiv.org/abs/2502.00545) 的频域重构分别需核查时序和物理输入 |

另以 multimodal、test-time adaptation、fault diagnosis、vibration、acoustic、motor、domain generalization 组合网页探查。以下两条线索独立于冻结台账。[行星齿轮箱](https://www.sciencedirect.com/science/article/abs/pii/S156849462601402X)摘要讨论仿真与实测对齐及振动电流融合，需核训练时目标访问。[轴承跨模态方法](https://www.sciencedirect.com/science/article/pii/S0263224126004252)需核实际输入和工况隔离。两项均保留为后续线索，未纳入本轮分母或用来支持数值结论。未取得新的 WoS 或 Scopus 导出，未将其命中量记作零。
