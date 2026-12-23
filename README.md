# Paper3-综述

**跨工况多模态机械故障诊断的收益来自哪里？传感器配置、源域训练与部署适应的证据综述**

当转速、负载或设备变化时，振动、声学和电气信号对不同故障的诊断价值会怎样变化？这篇综述从源域训练和目标域部署两个阶段梳理证据，重点考察整体性能改善时，哪些故障类别仍可能更难识别。

## 阅读顺序

| 文档 | 用途 |
| --- | --- |
| [Stage 7A 选刊与英文写作方案](analysis/stage7a.md) | 四刊比较、英文摘要与亮点、八章篇幅和图表分配、投稿前核对事项 |
| [Stage 6F 第二轮模拟审稿](analysis/stage6f.md) | [送审稿](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md)、13 项复核、三项敏感性分析、英文写作建议和[复算脚本](analysis/reproduce_stage6f.py) |
| [Stage 6E 离线阅读稿](paper/draft/review.html) | 下载原文件，用支持 MathML 的浏览器打开。含摘要、八章、附录 A、内嵌图表和参考文献 |
| [四项 P2 逐项回应](analysis/stage6e.md) | [图 1](paper/figures/fig1_framework.svg)、[图 3](paper/figures/fig3_modalities.svg)、[图 4](paper/figures/fig4_tent.svg)及[生成与检查脚本](analysis/reproduce_stage6e.py) |
| [Stage 6D 六项修订与原始证据](analysis/stage6d.md) | [模态与配置](analysis/stage6d.md#a02)、[召回界](analysis/stage6d.md#a16)、[校准分母](analysis/stage6d.md#g01)、[部署算例](analysis/stage6d.md#c09)与[复核脚本](analysis/reproduce_stage6d.py) |
| [Stage 6E 八章修订稿](paper/draft/main.md) | [中文摘要](paper/draft/main.md#摘要)及[英文摘要](paper/draft/main.md#abstract)、[图 2](paper/figures/fig2_screening.svg)、表 6b 附表及结论 |
| [三项重大意见的修订与验证](analysis/stage6c.md) | [400 项筛选台账](tables/stage6c_screening.csv)、[筛选规则](literature/search_strategy.md#stage-6c)与[复算脚本](analysis/reproduce_stage6c.py) |
| [Stage 6B 模拟审稿与修改清单](analysis/stage6b.md) | 五项质量判断、按严重程度排列的 13 项意见、验收条件及[种子与批量敏感性复核](analysis/reproduce_stage6b.py) |
| [Stage 6A 逐篇比较与独立贡献](literature/review_comparison.md) | [审查范围](literature/search_strategy.md#stage-6a)、[八章大纲](paper/outline.md)和[工况权重与流顺序复算](analysis/reproduce_stage6a.py) |
| [Stage 5C 核心文献复筛](analysis/stage5c.md) | [逐项复筛表](tables/stage5c_review.csv)、[三项缺口定性](analysis/research_gaps.md)、[复筛方法](literature/search_strategy.md#stage-5c)和[配对复算](analysis/reproduce_stage5c.py) |
| [Stage 5B 核心证据与复算](analysis/stage5b.md) | [IEEE 题录](tables/stage5b_ieee.csv)、[arXiv 线索](tables/stage5b_arxiv.csv)、[检索方法](literature/search_strategy.md#stage-5b)和[复算脚本](analysis/reproduce_stage5b.py) |
| [Stage 5A 全文审稿与修订](analysis/stage5a.md) | 三个问题的证据边界、逐章修改、期刊适配与下一轮优先项 |
| [IEEE X02、X03 编号表](tables/stage5a_ieee.csv) | [检索日志](literature/search_strategy.md#stage-5a)及[复算脚本](analysis/reproduce_stage5a.py)，含两条扩展式的位次和当前核对状态 |
| [第 7 章](paper/draft/main.md#7-源域训练如何改变部署收益)与[第 8 章](paper/draft/main.md#8-讨论研究建议与结论) | 表 6 对照训练起点与适应收益，表 7 按同一目标流组织三个研究问题。[证据记录](literature/search_strategy.md#stage-4c)及[复算脚本](analysis/reproduce_stage4c.py) |
| [图 3　独立表现与遮挡损失](paper/figures/fig3_modalities.svg) | 比较九项任务的两种排序，查看逐类对照缺少哪些数据 |
| [图 4　源训练与适应收益](paper/figures/fig4_tent.svg) | 比较四种目标顺序，结合[复核记录](literature/search_strategy.md#stage-4b)和[表 5a–c 复算脚本](analysis/reproduce_stage4b.py)阅读 |
| [Stage 3C 正文论证与图表初稿](paper/draft/stage3c.md) | 按三个问题阅读六张主表、概念框架、证据覆盖表和配对变化图 |
| [Stage 3C 证据索引](analysis/stage3c.md) | 核对文献位置、可用结论、假设和 80 组终点差与交互差，[复算脚本](analysis/reproduce_stage3c.py) |
| [IEEE X01b 检索记录](tables/stage3c_x01b.csv) | 本轮 40 条的检索位置、原编号与去重判定 |
| [Stage 3B-2 核心文献复核](analysis/stage3b2.md) | 查看三项问题的证据边界、动态偏心召回下界和 HUST 128 组比较，含[复算脚本](analysis/reproduce_stage3b2.py) |
| [Stage 3B-2 逐项判定](tables/stage3b2_review.csv) | 逐项查阅 33 项的全文获取情况、实际输入、评价协议及待核项 |
| [Stage 3B 检索及筛选进度](analysis/stage3b.md) | 查看三库实际状态、优先全文核查项和新证据 |
| [Stage 3B 逐项筛选](tables/stage3b_screening.csv) | 追溯 107 项工作在原库、IEEE Xplore 与 arXiv 中的位置、去重和筛选理由 |
| [综述大纲 V1.1](paper/outline.md) | 查看工作题名、三个研究问题、八章安排与图表计划 |
| [Stage 3A 选题核查](literature/review_comparison.md#stage-3a) | 逐项对照已有综述，检查贡献和改写条件 |
| [研究问题与 HUST 基准复算](analysis/research_gaps.md) | 对照实验判据，查看 D01 的 16 个迁移方向 |
| [Stage 2C 证据缺口补检](analysis/stage2c.md) | 查看哪些问题由补检推进，哪些仍缺同协议对照 |
| [Stage 2C 轴承四格结果](tables/stage2c_fd.csv) | 复查源端偏移增强与 BN、Tent 的交互，含[复算脚本](analysis/reproduce_stage2c.py) |
| [Stage 2B 核查报告](analysis/stage2b.md) | 阅读 10 篇核心研究的协议、分组结果和证据缺口 |
| [Stage 2B 数值对照](tables/stage2b_comparisons.csv) | 按研究、任务、指标和参照复算 323 条差值 |
| [Stage 2A 证据分析](analysis/stage2a.md) | 阅读三个问题的判断、原表复算和 50 篇逐篇记录 |
| [原引言初稿](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/ee2c3886cb5fb44856a2a78326d6de31d975b5a6/paper/draft/main.md) | 对照 Stage 4A 之前的主稿版本 |
| [检索与筛选方案](literature/search_strategy.md) | 复核检索范围、证据分层与纳入条件 |
| [文献矩阵](tables/literature_matrix.csv) | 对照设备、模态、数据访问条件与评价协议 |
| [参考文献库](references/references.bib) | 保存核对过的题录 |

## 当前进度

**Stage 7A 建议按 EAAI 综述稿型准备英文初稿。** [写作方案](analysis/stage7a.md)保留批判性综述定位，计划将 4 图、11 表放入主文，另 5 表列入补充材料。TIM 为需补强测量分析的备选。下一步先写英文引言与方法，试排单栏版式。尚未投稿。

**Stage 6F 第二轮模拟审稿建议启动英文初稿，暂缓正式投稿。** 13 项意见中 10 项通过，3 项有条件通过。[复审报告](analysis/stage6f.md)补充了删去单项转速后的均差、校准前的零漏报与不重叠种子复算。报告中的英文表述为建议稿。中文主稿与离线稿保留 Stage 6E 送审版本。

**Stage 6E 已逐项修订四项 P2 意见。** [主稿](paper/draft/main.md)保留研究证据链接。[单文件阅读稿](paper/draft/review.html)不依赖仓库路径。图 4 给出三种子终点差范围，表 6a 区分实验缺列与材料可得性，表 8 将限定实验观察、部分支持结论和待验证假设分列。已检查 175 mm 通栏、灰度及离线阅读。目标期刊版式另行适配。以下为历史记录。

**Stage 6D 已修订六项 P1 意见。** [主稿](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a4d1df6414070c0b40e4570d0df6dcfa1ca384f5/paper/draft/main.md)表 1 对照已有综述与三组复算。§6.2 给出条件召回界，§6.3 对照工况等权和故障窗次加权，§7.1 在定义交互差后解释表 5c。证据限制和复现方法见[本轮索引](analysis/stage6d.md)。

**Stage 6C 已修订三项重大意见。** [本轮稿件](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/paper/draft/main.md)区分冻结任务、初始校准和单通道部署算例。400 个工作编号均有处理记录，31 项重点核查，其中 10 项限题录、摘要或预览。对同一批 60 组比较，从五个种子中遍取三个，收益反号数为 4–12 组。详见[核验与限制](analysis/stage6c.md)。台账只覆盖已取得的记录，未做全量全文筛选。

[Stage 6A 八章审稿基线](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/afd08b23257ed190f2ae7702a36642cf34b0e6aa/paper/draft/main.md)

**Stage 6B 模拟审稿建议大修后再评。** [审稿基线](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/8f05705f60f0aec0260cd5f8d7cf18d719e530c7/paper/draft/main.md)保持不变。优先处理题名与证据范围、候选筛选去向和单通道算例的重复性。在三种共有顺序、批量 16 下，三种子与五种子各有 12/60 组收益异号，只有 7 组重合。原四顺序 14/80 已复现。[报告](analysis/stage6b.md)列出不同分母的适用条件，并记录 [Stage 5C](analysis/stage5c.md) 的文件校验值标注修正。

**Stage 6A 已完成创新性审查与八章论证重构。** [逐篇对照](literature/review_comparison.md)覆盖 18 篇综述，10 篇核到相关正文，8 篇核到摘要、图题或预览。主稿表 1 界定与既有综述的重叠，表 8 区分观察、部分支持与假设。第 6 章新增初始校准的工况权重分析，第 7 章跟踪同一迁移方向的四种流顺序。题录库 95 条，原始研究和方法矩阵仍为 77 项、94 行协议。正式数据库归并和全部候选筛选仍待完成。

**Stage 5C 已完成本轮核心复筛。** [主稿表 8](paper/draft/main.md#83-证据范围与不确定性)按已证实结论、部分支持结论和待验证假设整理 RQ1–RQ3。[复筛表](tables/stage5c_review.csv)覆盖 29 项工作、32 组核查，16 项本轮核到全文。初始校准的工况漏报变化可以核算。持续更新的同流逐类损害及专门多模态 DG 的额外适应增益仍待验证。跨库检索、全部候选筛选和最终纳入统计尚未完成。

**Stage 5B 完成补检与核心证据复核。** [修订稿](paper/draft/main.md)第 6 章区分两种无标签校准方案、跨工况漏报差异和电机故障场景变化，第 7 章讨论缺失一个对照时准确率上限能说明什么。已补齐 IEEE 窗内 243 个缺失题名。

**Stage 5A 已完成首轮全文审查，建议大修后再投。** [当时版本](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/3f9e34d1659c1c72af41cc1bc425539e8f27d5a2/paper/draft/main.md)沿用大纲 V1.1，增加电流与振动的同窗校准对照、负载分组及适应收益反转的敏感性检查。IEEE 两条扩展式保留 299 个窗内编号，当时有 243 个待补齐题名。Web of Science 与 Scopus 未取得可核验结果集，图 2 和最终纳入数暂缺。[下一轮优先项](analysis/stage5a.md#下一轮核查顺序)

**Stage 4C 已完成八章中文初稿和中英文摘要、关键词。** [当时版本](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/c2d4d74c802554798fd440a8e842cffbd7f899de/paper/draft/main.md)沿用大纲 V1.1。第 7 章分别讨论多模态机械研究、单通道轴承配对结果及跨领域参照，第 8 章统一讨论模态选择、类别损失和更新收益。图 2 与最终纳入统计仍待数据库补检和全文复筛。

**Stage 4B 已写入第 5–6 章。** [主稿](paper/draft/main.md)当时在 §6.3 回答 RQ2，现稿在 §6.4 回答 RQ2，§7.1 定义交互差。表 4 核对计分时点与数据权限，表 5a–c 比较场景得失并分离当前批统计量与进一步优化的收益。

**Stage 4A 已写入第 1–4 章。** [中文主稿](paper/draft/main.md)沿用大纲 V1.1。图 3 增补逐任务对照，表 3b 分解添加声学输入并拼接与更换融合方案的分步差值。[本轮查证及复算口径](literature/search_strategy.md#stage-4a)

**Stage 3C 已整理正文论证及核心图表。** [正文工作稿](paper/draft/stage3c.md)与大纲 V1.1、引言分开保存。IEEE X01b 取得 40 个文献编号，与前轮 107 项重合 26 项，当时有 121 项去重候选。X02、X03、Web of Science 和 Scopus 尚无可用结果，图 2 及最终纳入量待定。[检索与归并说明](literature/search_strategy.md#stage-3c)

**Stage 3B-2 已复核首批 33 项，正式筛选仍在进行。** 13 项核对全文，20 项仅有摘要或预览。7 项保留为跨工况主线候选，5 项作协议或边界参照，21 项待核。取得全文与能否进入主线分别判定。三项问题的严格配对证据均有缺口，详见[复核报告](analysis/stage3b2.md)。

**Stage 3B 原始检索快照。** IEEE Xplore 首次命中 40 条，已核前 25 条摘要与 DOI。后 15 条因分页错误未取得。Web of Science 和 Scopus 尚无结果。公开全文索引另获 23 项 arXiv 工作。与原候选合并去重后，筛选表共 107 项，9 项优先复核、24 项待查、67 项方法或边界参照、7 项综述。以上为阶段性筛选，不能作正式纳入统计。

Stage 3C 后另追引 1 篇音视频方法论文说明梯度调制，未计入机械研究的筛选批次。Stage 5B 新增 2 项工作和 4 行协议后，当时矩阵含 77 项研究及方法参考、94 行协议，题录库另含 14 篇综述，共 91 条。题录、协议与正式纳入数分别统计。详见[核查记录](literature/search_strategy.md#stage-5b)。

### 前轮基线

Stage 3A 已完成定向综述对照与大纲 V1.1，保留 [V1.0](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/b0204f15b6e5b0837077344222532629afac98b4/paper/outline.md) 及引言正文。新增 6 篇综述、1 项 HUST 电机声振基准 D01，累计 66 项原始研究候选、14 篇综述，共 80 条题录。矩阵按协议拆为 72 行，按 study_id 去重。各历史阶段的数量保持当轮口径。

当前可论证的贡献是区分不同模态对照的含义、在同一目标流上追踪适应损益、分离训练起点与适应增益。正式数据库检索及全文筛选尚未完成。

已从单通道轴承公开结果重建普通训练与偏移增强各自搭配冻结和适应的对照。多物理模态下的独立逐类比较、适应前后逐类变化和专门 DG 的成组对照仍待核。Stage 2A 初筛 50 篇，Stage 2B 定向回查 10 篇。P 为部分证据，X 为跨领域成组对照，B 为方法或协议参考。

优先梳理机械设备多模态域泛化（DG）、测试时适应（TTA）和持续测试时适应（CTTA）。传统域适应（DA）用于比较数据访问条件。单模态机械诊断和其他领域的多模态研究单独归类。
