# Stage 6D　正文证据索引与六项审稿意见复核

2026-12-22 · [修订稿](../paper/draft/main.md) · [修订前版本](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/paper/draft/main.md) · [审稿清单](stage6b.md) · [复算程序](reproduce_stage6d.py)

## 六项修订如何核验

| 意见 | 稿件位置 | 核查结果 |
| --- | --- | --- |
| P1-1 创新性 | §1.3 表 1、§8.1、表 8 | 将三组已有综述与 T3 排序、工况权重、终点与增益异号逐项对照。贡献限于复算改变的判断。恒等式只核对差值 |
| P1-2 可追溯性 | §2.3、图 3B、表 4、表 6a | 正文可按下列锚点定位版本、原表和计算入口。A18 分设备，G01 分协议，C09 分文件。原研究键与题录一致 |
| P1-3 模态对照 | 图 3、表 3b、§4.3 | 分开独立训练、置零与配置重训。保留五次和十次重复层级，以及 T8、T9 显示值相同的敏感性检查 |
| P1-4 初始校准 | §6.3 | 核对逐次划分、工况及真实故障窗次三种分母。补充归档精度下的漏报数重建。没有用现场运行时间替代故障窗数 |
| P1-5 数学条件 | §§6.1–6.2、表 6a、§7.1 | 先限定评分权重和同规则可运行性，再给出两侧界。仅在线库与双库回放分行，列出未测项和舍入敏感性 |
| P1-6 章节衔接 | §§5.1、6.4、7.1、7.2 | 表 4 交代时序，表 5b 固定起点，表 5c 移到交互差定义后，图 4 和表 6b 分析选型与更新决策。沿用原图表号 |

## 如何复查

以文献键连接[题录](../references/references.bib)和[筛选台账](../tables/stage6c_screening.csv)。实验编号优先沿用[复筛单元](../tables/stage5c_review.csv)或[逐项比较表](../tables/stage2b_comparisons.csv)的协议名。行号从表头为 1 起算。代码行链接固定在本轮修订前的提交，避免后续行号漂移。历史[文献矩阵](../tables/literature_matrix.csv)有 56 行协议名为 Pending，以下映射只在能定位原表时细分，未改写早期筛选记录。题录层、方法层和实验层不混计。

本轮另将 A02 表 6 四行、表 7 电流与声学两行的 54 个任务均值，以及 A16 表 I 四列的 144 个场景均值，与归档和 MLP 转录值逐格比对，均一致。此项为原文核对记录。下方脚本复查已提取的数据，不自动下载网页。

三项贡献的最近对照分别见 [Bhusare 等 §§3、4.2](https://doi.org/10.3390/machines14121509)、[Horvath §2.6](https://doi.org/10.3390/vibration9040062)、[Dong 等 §§IV–V](https://arxiv.org/html/2501.18592v1)和 [Xiao 与 Snoek §IV](https://arxiv.org/html/2411.03687v1)。全部 18 篇的查阅深度及证据位置见[逐篇比较](../literature/review_comparison.md)。

## RQ1　独立识别、遮挡与配置价值

### A02

**Xia2026Dual · §§3.3、4.3、图 3A、表 1。** [作者稿 v2](https://arxiv.org/html/2512.24679v2)表 3–4 分配任务，§4.2 给出五次重复，表 5 为组件消融，表 6–7 分别对应 A02-single 和 A02-mask。[归档第 2–61 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L2-L61)每六行一个任务，最后六行为原表均值。第 14–19 行给出 T3。按同一任务比较电流减声学，独立为 22.76−60.90，遮挡损失差为 (96.24−85.32)−(96.24−96.05)。后者消去共同完整模型项，不把准确率差当成逐类损失。

T8、T9 分别对应 C8、C9，两种负载变化率。第 44–55 行的两对差值同为 −13.61 和 +6.46 个百分点。仅在敏感性检查中合看这两个任务，八组仍同方向。原表统计保留九行。振动只随机遮一个通道，未纳入等强度比较。

### A03

**Zhao2025MUGTN · 引言、图 3B、§4.2、表 3b。** [期刊 PDF，第 9 页](https://re.public.polimi.it/bitstream/11311/1306466/1/1-s2.0-S0952197625025904-main.pdf#page=9)及[出版记录](https://doi.org/10.1016/j.engappai.2025.112559)。按表 4–5 任务与场景定义，在信号齐全时从表 6 取 A03-bearing [62–106 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L62-L106)，从表 7 取 A03-motor [107–131 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L107-L131)。分别以声学、振动为基线。T12 取第 124、126 行 M4 与 MUGTN 共用的 M1-V。56.42 → 47.42 → 66.23 是三个配置各自的十次均值。图 10 的 T5 是联合网络输出。前轮[实现核查](stage3b2.md)限定于所见任务循环，未据此断言电机实验用目标标签选模。

### C04

**Ali2026Hypergraph · §3.2、图 3B。** [作者稿 v1 §IV，图 5–6](https://arxiv.org/html/2510.15547v1)与[早期提取](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/literature_matrix.csv#L63)。C04-stator 只用图 5 的电流和振动分类结果。图 6 改为转子，不能作为同一定子类别的第二工况。没有逐窗对应关系时不计算纠错重合率。

### A07

**Wang2026MTMAG · §3.2、图 3B。** [期刊版 §4.4 表 10–12](https://www.mdpi.com/2076-3417/16/9/4310)与[早期提取](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage3b2_review.csv#L6)。A07-speed [第 139 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L139)同速 100%，跨速 75.36%。表 12 的 C0–C6 召回率列均为 1.0000、支持各 80。显示值加权为 100%。不得把这七行直接当成表 11 的 3000 r/min 留出预测，也不能只凭一致性确认表 10 与表 12 属同一运行。

### D01

**Dong2026MMDGBench · §§4.3、7.1，表 6a。** [作者稿 v1 表 2、10](https://arxiv.org/html/2605.06643v1)。[方向数组及复算](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/analysis/reproduce_stage3b2.py#L26-L56)前四列为 D01-3S，后十二列为 D01-1S，排除 Oracle，以 ERM 逐列作差。8 种方法分别有 27/32 和 69/96 组胜出，多列共用源域或目标域。MOOSA 的 8.33 与 4.86 点按原表平均列作差，均无部署更新。

其他工况或同步参照如下。

| 正文 | 研究、版本及位置 | 取数边界 |
| --- | --- | --- |
| 表 2、§3.1 | [Ren2026UCF](https://doi.org/10.3390/machines14111285) 表 3、6–7 与 [Li2026AGTN](https://doi.org/10.3390/machines14020251) §3.4，见[早期提取](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage3b2_review.csv#L3-L7) | A01 两设备的任务分列。A09 用 2048/51200 与 80/2000 核对同为 40 ms |
| 表 2、§3.2 | [Huang2026Distill](https://doi.org/10.3390/electronics15081631) 表 6–8、图 9，[Sowmya2025Sound](https://doi.org/10.1109/ACCESS.2025.3587652) 表 7–9 | C01-load 目标验证可见。C03-component 固定 SVM-RBF，按轴与轴承任务分别计算声学减振动 |
| 图 3B、§4.3 | [Kaya2026IoT](https://doi.org/10.3390/s26123829) 表 6、8。C02-holdout [复算数组](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/analysis/reproduce_stage3b2.py#L57-L65) | 1D-CNN，末工况分别为 (0.9115−0.9288)×100 与 (0.9248−0.7991)×100。重复划分同时改变，未合并 |

## RQ2 与 RQ3　场景、漏报与更新增益

### A16

**Wang2026Replay · 表 4、5a、6a，§§6.1、6.2、7.1。** [作者稿 v1 §§II-B–C、III、表 I](https://arxiv.org/html/2605.22028v1)。Baseline 为常规 MLP，Without Update 为冻结 DANN。Without Replay 和 Proposed 各自与冻结 DANN 配对。前者更新仅用在线库，后者回放离线样本。原文 §II-B 说明在线库用离线库抽样初始化。不能据更新时不回放推断消融的初始在线库一定没有源样本。

- [A16-UC、A16-KC 第 153–224 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L153-L224)按注入位置、故障类型、负载和方法逐项区分。每个场景有两行。行内是五次试验显示均值，不能恢复对应的五次预测。
- [第 159–160 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L159-L160)为 30% 动态偏心、40 N·m。按正常占比 0.30，冻结故障召回区间为 [93.14%, 100%]，仅在线库为 [19.00%, 61.86%]。两端交叉相减得到降幅范围。允许占比不超过 0.31，并按每个显示值 ±0.05 点作最不利计算，下界约 30.14 点。比例先按 0–1 运算，差值最后乘 100。
- [第 219–220 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L219-L220)为 70% 电压不平衡、30 N·m。补入[原表 MLP 数组](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/analysis/reproduce_stage5b.py#L163-L185)中对应的 99.8%，保持相同规则可移植的假设。两路条件下界依次为 99.6−87.1+99.8−100 和 99.9−87.1+99.8−100。36 个场景均保留。五个正下界中最小值分别为 0.70 与 0.90 点，均超过三个显示值合计的 0.15 点舍入界。其余场景不填入任何推测得分。

### A18-motor

**Liu2026CGSA · §6.1。** [作者稿 v1 第 7 页表 IV、图 5](https://arxiv.org/pdf/2608.21302#page=7)，A18-motor-SupCon。[固定转录](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/analysis/reproduce_stage5b.py#L133-L162)以千分数保存，按各列减 SupCon 后除以 10，得到百分点。第 9–11 个数据行是滚珠三段，第 12 个数据行是滚珠整体，第 13 个数据行是总平均。Tent-Full 第二段 (531−793)/10＝−26.2，滚珠整体 −5.9，总平均 +1.8。不把滚珠段当成仅有滚珠样本的类别召回。不将完整 CGSA 或 Tri-Training 强行并入六种共起点方法。

### A18-gear

**Liu2026CGSA · §5.1、§7 开头与表 6a。** [同一作者稿第 8–9 页表 V、VI](https://arxiv.org/pdf/2608.21302#page=8)。表 V 为齿轮箱的计算效率，不与电机分段混用。A18-gearbox 对应[第 241–250 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L241-L250)，只读 Acc。第 241 行保存基线减 CAL，正文反向为 +8.9 点。第 249 行 CGSA 减 CAL 为 +5.0 点。其余模块消融不补常规起点的适应值。

### G01

**Bian2026Acquisition · §§4.2、6.3，表 1、4。** [期刊正文](https://www.mdpi.com/1424-8220/26/16/5065)、[补充包 S1](https://www.mdpi.com/article/10.3390/s26165065/s1)、[包版本校验](stage5c.md)。各路径的名称和筛选字段如下。

| 协议 | 文件及位置 | 比较单位 |
| --- | --- | --- |
| G01-source | §4.3、§5.6 表 6，矩阵 87 行 | 电流初筛与全输入，完整留出工况，不能用 91.08 作为余下 456 窗的基线 |
| G01-buffer | §5.6 图 7，S1 的 paderborn_ordered_calibration_fold_results.csv，BufferWindows=24 | 按 HeldOutCondition 比 Source-only full stage 与 Ordered-buffer normalized full stage。每工况一对。图中报告宏 F1，未据此推漏报 |
| G01-random | S1 的 paderborn_calibrated_policy_probe.csv，取 Source policy 与 Calibrated confirmation policy | 用 HeldOutCondition、BufferWindows、Repeat 配对。24 窗时 4×25 对，全部预算共 300 对。激活率均为 1，策略与抽样规则同时区别于顺序试验 |

**分母如何恢复。** 依 S1 的 run_paderborn_multimodal_validation.py 第 27–30、97–116 行，每类 20 条记录，每记录 8 窗，正常排在前 160 窗。依 probe_paderborn_calibrated_policy.py 第 44–69 行和 run_cwru_public_validation.py 第 15、193 行重建顺序，保留置换后第 25 窗至第 480 窗。逐划分枚举整数漏报数，要求对应比率与归档值偏差不超过 0.000005。每个分母恰有一个可行整数。下表为重建值，并非作者另报的原始混淆矩阵。

| 留出工况 | 故障窗次 | 校准前漏报 | 校准后漏报 |
| --- | ---: | ---: | ---: |
| N09_M07_F10 | 7599 | 3252 | 721 |
| N15_M01_F10 | 7588 | 0 | 156 |
| N15_M07_F04 | 7602 | 0 | 70 |
| N15_M07_F10 | 7612 | 0 | 182 |
| 合计 | 30401 | 3252 | 1129 |

校准和评分按索引不交叠。按原记录归组，[划分重建](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/analysis/reproduce_stage5c.py#L76-L107)中 13,880/45,600 为含正常窗在内的全部评分窗次中与校准集共享原记录的比例，分母与上表不同。窗口复用不能换算成设备数。

### C09

**Simhaa2026Hidden · 表 4、5b、5c、6b、图 4 及 §7.2 附表。** [作者稿](https://arxiv.org/abs/2612.03549)附录表 35 说明三种子 BN 相对冻结的变化，[表 38，第 37 页](https://zga-arxiv.unionpdf.com/pdf/2612.03549#page=37)为五种子、无增强、两种顺序。下列来源分开核查。

- 主分析取 [Part 6](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part6/p6_streams/tta.csv) 的 FD、CNN、NO_ADAPT、src、default、批量 16 与种子 0–2。常规和偏移增强分别配 none、bn_batch、tent。[88 行归档](../tables/stage2c_fd.csv)每个顺序有两块，每块先汇总再列十个方向。C09-iid、C09-dir1、C09-dir0.1、C09-sorted 分别对应文件第 2–23、24–45、46–67、68–89 行。计算反号时排除 Mean。表 5c 使用两条规则相对同一冻结值的差，不能把两条路径串联。
- 匹配复核取 Part 7 的[种子 0–2](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part7_seed0-1-2/p7_streams_a/tta.csv)及[种子 3–4](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part7_seed3-4/p7_streams_a/tta.csv)，test 的 901 窗、f1 列。按十方向五种子等权，常规冻结为 70.3，随机流 BN/Tent 为 91.8/92.2，按类连续为 33.7/33.4。与表 38 的 FD 行逐格一致。主分析冻结值 70.46 来自前三个种子。表 38 不覆盖全部四种顺序，也不含增强起点。
- [顺序及更新实现](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/tta.py#L56-L159)用于核对计分时点。增益与终点异号的两套计数见[四顺序对照](stage5a.md)及[固定重复数的子集复算](stage6c.md)。全程只按一项研究计数。

## 部署协议与相邻证据

### Timing

表 4 的条目依原表、方法说明或固定版本实现分列。A16、A18、G01、C09 的原表见上节。表 6a 的代码路径和摘要线索不能代作实测结果。

| 文献键及协议 | 可核位置 | 适用范围 |
| --- | --- | --- |
| Zhu2024Cloud，A20 | [主调用 68–137 行](https://github.com/ZhuMengliang/DtCC_TTA_MFD/blob/039b1171e27495a600d81c929d67661378b8bb0d/main_Tar.py#L68-L137)与[更新循环](https://github.com/ZhuMengliang/DtCC_TTA_MFD/blob/039b1171e27495a600d81c929d67661378b8bb0d/tta.py#L62-L86) | 初评与适应的顺序不同，第二次前向计分 |
| Zhao2026SGTA，C08-PEM | [测试入口 81–145、184–210 行](https://github.com/CHAOZHAO-1/SGTA/blob/49944eb5f40bff1d0f50962800534db4697e240f/SGTA_Testing.py#L81-L210) | 同一起点逐批复制。常规训练的配套消融未由该入口确认 |
| Han2026DSDA，G02-demo | [训练循环 242–341 行](https://github.com/Jay0804/DSDA/blob/6703a6852a1c7c54c9ea9a9a5f654f053fa39196/dsda_trainer.py#L242-L341)与[窗口构造](https://github.com/Jay0804/DSDA/blob/6703a6852a1c7c54c9ea9a9a5f654f053fa39196/gearbox_data.py#L140-L204) | 演示中 1024−16＝1008 是相邻窗的采样重合数 |
| Chen2026DiagConTA，C07-CTTA | [正式版表 III 与图 6(a)](https://doi.org/10.1109/TII.2026.3691586)，[前轮全文提取](../tables/stage3b2_review.csv) | SDUST 的 91.10−85.88＝5.22 点为终点差 |
| Goodarzi2025NC，A24 | [期刊版图 4 与表 4–5](https://www.mdpi.com/1424-8220/25/24/7614) | 准确率、AUROC 与指定召回率下的误报不能相减 |

### Other

- §6.2 的 Sun2024TAAD，C05-pump [表 3–4](https://papers.phmsociety.org/index.php/phme/article/download/4021/2404)核对 A-C 泵正常期和泄漏前时段。Jensen2026Reconstruction，E04-KAIST-T [作者稿 §5.1.2、表 6–7](https://arxiv.org/pdf/2609.16314)只说明二元检测。两者不计为逐类召回变化。
- §7.3 的 Iwasawa2021T3A，A45-T3A [表 1 † 行](https://papers.nips.cc/paper_files/paper/2021/file/1415fe9fea0fa1e45dddcff5682239a0-Paper.pdf#page=7)与 Jang2023TAST，A46-TAST [作者稿 v2 表 1 及附录表 5](https://arxiv.org/pdf/2207.10792v2#page=17)对应[第 251–280 行](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/a44f117dacc9f9f75cef6844b9a992e2923a3900/tables/stage2b_comparisons.csv#L251-L280)。表 6c 仅取各自的 ERM、CORAL，Terra 是均值的组成部分。
- 只在机制或边界处使用的研究按[选例台账](../tables/stage6c_screening.csv)中的 cited_sections 和 locator 回查。源训练与更新机制涉及 Dong2023SimMMDG、Li2026GMP、Wang2021Tent、Wang2022CoTTA、Yang2024READ、Chen2025Selective。协议仍有限制的线索包括 Tian2026CTDA、Wang2026PADG、Guo2025STraTA、Wu2025Online、Han2026MCCDA、Zhu2026TFCTA、Mou2026Prior、Chen2025CDODF。未据摘要推断实验未实施。

## 复现与限制

第一条命令使用仓库内的转录值。第二条还需 NumPy、[S1 原包](https://www.mdpi.com/article/10.3390/s26165065/s1)与上方两份 Part 7 CSV，文件顺序为种子 0–2、3–4。使用[版本及校验值](stage6b.md)，保持原始字节。

```bash
python3 analysis/reproduce_stage6d.py
python3 analysis/reproduce_stage6d.py --s1 sup.zip --part7 p7a.csv p7b.csv
```

脚本检查章节位置、索引锚点、文献键、选定转录行、条件界、故障窗次与原文表 38。既有表 5、表 6 和筛选台账的逐项检查沿用 [4B](reproduce_stage4b.py)、[4C](reproduce_stage4c.py) 与 [6C](reproduce_stage6c.py) 的脚本。脚本不自动判定论文的因果结论。没有重训或恢复原始逐窗预测。部分取数仍依赖早期全文提取和代码版本，未完成独立双人核查。
