# Stage 7A　目标期刊与英文写作方案

2026-12-23 · [中文稿与现有英文摘要](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/2e1ccf696f22c8631762971703cae98395cd0b9b/paper/draft/main.md) · [大纲 V1.1](../paper/outline.md) · [第二轮模拟审稿](stage6f.md) · [既有综述对读](../literature/review_comparison.md)

**建议按 Engineering Applications of Artificial Intelligence（EAAI）的 Survey Papers / Tutorials 准备首稿，学术定位为批判性综述。** IEEE Transactions on Instrumentation and Measurement（TIM）为有条件备选。可以启动英文写作，尚未达到直接投稿状态。

[Stage 5A](stage5a.md) 从机械问题契合度出发，优先考虑 Mechanical Systems and Signal Processing（MSSP）。本轮把综述投稿途径、关键证据能支撑的贡献和改稿成本一并纳入判断。现稿最有说服力的贡献是给出一种可执行的评价方法，帮助工程人员分别判断是否加装传感器、选择哪个训练模型、是否开启部署更新。EAAI 有明确的综述稿型，也已发表本文开篇用来拆解收益的[声振电机研究](https://doi.org/10.1016/j.engappai.2025.112559)。MSSP 的主动投稿条件尚未核准。若后续取得相应邀请或编辑确认，可重新比较两刊。

## 1　四刊选择与依据

下表按当前稿件的准备顺序排列。判断以作者指南和学会或出版方页面为主。同刊论文只说明曾发表的议题。四篇邻近综述按题录与摘要比对，不计入截至 12 月 22 日的检索台账，不据此宣称另文缺少某项分析。

| 期刊与选择 | 可核验的稿型或范围 | 邻近综述及本文需要突出的问题 |
| --- | --- | --- |
| **EAAI，首投** | [作者指南](https://www.sciencedirect.com/journal/engineering-applications-of-artificial-intelligence/publish/guide-for-authors)列出综述与教程，强调工程问题、人工智能贡献和可复现验证。公开条款中未见该稿型须先获邀请，尚未实测投稿系统。 | [旋转机械生成式人工智能综述，2026](https://doi.org/10.1016/j.engappai.2025.113594)按模型讨论诊断与预测。本稿以同一任务的三组模型结果开篇，展示换参照为何会改变传感器决策。公开材料复算与具体工程判断须在正文直接相连。 |
| **TIM，有条件备选** | [作者须知](https://ieee-ims.org/publication/ieee-tim/information-authors)鼓励有技术贡献的综述。需给出新的分类、分析发现或洞见，并说明测量意义。仅比较分类准确率有初审风险。 | [Lin 等，多传感器设备故障诊断系统综述，2025](https://doi.org/10.1109/TIM.2025.3529577)与本文主题最接近。需逐篇补录物理量、安装位置、同步、采样、标定与参考真值，分析测量链的改变如何影响告警。不能把分类准确率称为仪器测量准确度。 |
| **MSSP，获邀或核准后再考虑** | [官方范围 A](https://www.sciencedirect.com/journal/mechanical-systems-and-signal-processing/about/aims-and-scope)包含机械健康监测信号处理。两份二手资料均将综述列为邀稿，见下文。 | [旋转机械诊断与先验知识，2026](https://doi.org/10.1016/j.ymssp.2025.113623)从故障机理、信号处理与学习切入。若获准，按激励、传递路径、传感器、分窗到误判的顺序改写第 3–4 章，分开实测结果和机理推测。 |
| **Information Fusion，暂缓** | [出版方范围](https://shop.elsevier.com/journals/information-fusion/1566-2535)强调融合架构、算法和应用，并提到不定期邀请综述。尚无法确认常规 Survey 主动投稿的具体条件。 | [低质量多模态数据融合综述，2026](https://doi.org/10.1016/j.inffus.2026.104437)覆盖噪声、缺失和模态质量变化。若转投，应有对齐输入质量、融合规则和更新权限的跨模态对照。第 7 章单通道算例无法承担该论证。 |

**投稿途径的边界**

- TIM 的[综述栏目](https://ieee-ims.org/publication/ieee-tim/survey-review-papers)可供选稿时对照。[联系页](https://ieee-ims.org/publication/ieee-tim/contact-tim)要求通过正式系统提交，不发稿件或摘要请求预审。[超页协议](https://ieee-ims.org/media/924/download)中的 18 页是综述经 IEEE 排版后的免超页费额度。若改投，按 IEEE 双栏试排并复核费用。按本次作者页公告，门户预计于美国东部时间 2027 年 1 月 4 日 09:00 恢复收稿。
- 本次未读取到 [MSSP](https://www.sciencedirect.com/journal/mechanical-systems-and-signal-processing/publish/guide-for-authors) 和 [Information Fusion](https://www.sciencedirect.com/journal/information-fusion/publish/guide-for-authors) 的完整作者指南，浏览器返回 HTTP 403。MSSP 的邀稿限制据 [JournalCompass](https://journalcompass.com/journals/mechanical-systems-and-signal-processing-08883270.html) 与 [Manusights](https://manusights.com/blog/mechanical-systems-and-signal-processing-submission-guide)，需确认是否有提案通道及其审批方式。Information Fusion 的[二手汇总](https://journalcompass.com/journals/information-fusion-15662535.html)另列 Survey。出版方提到邀稿不足以证明全部综述仅限邀稿。两刊均先核清稿型再投入改写。
- 若 EAAI 反馈集中在证据覆盖或对照不足，先补证据。若测量链分析形成独立发现，再启动 TIM 改稿。四刊互为替代，未发信、未发起投稿。

## 2　首投英文稿样稿

### Title

What Drives Performance Gains in Multimodal Machinery Fault Diagnosis Across Operating Conditions? A Critical Review of Sensor Configuration, Source Training, and Adaptation at Deployment

### Abstract

In a motor test at 30 Hz, concatenating acoustic and vibration features reduced diagnostic accuracy by 9.00 percentage points relative to vibration alone. Changing the fusion and training methods while retaining both signals then raised accuracy by 18.81 points. This critical review develops a framework for evaluating artificial intelligence methods for machinery fault diagnosis across operating conditions. We evaluate what each within-study comparison can establish about sensors, training and deployment by tracking input signals, access to target data and prediction timing. Across four held-out speeds, concatenation changed accuracy by −9.00 to +7.85 percentage points relative to vibration alone. In a bearing study combining current and vibration, initial calibration with 24 randomly sampled unlabeled windows per condition reduced the equally weighted mean missed-fault rate by 6.97 percentage points. The rate rose in three of four conditions, all with zero baseline misses. On a single-channel bearing benchmark, we measured adaptation gains relative to each frozen model. Changing the training augmentation reversed the sign of the mean gain in 12 of 60 comparisons with three seeds and in 12 with five. The analyses shared three seeds but only seven reversals. The two additional seeds alone yielded four reversals, all in class-sorted streams. Establishing which faults benefit from online multimodal adaptation requires paired predictions by true class on the same stream, with frozen and updated models for each training strategy.

### Keywords

Machinery fault diagnosis, multimodal fusion, operating conditions, domain generalization, test-time adaptation, fault detection

### Highlights

- Adding sound by concatenation reduced motor diagnosis accuracy at 30 Hz.
- Calibration cut the mean missed-fault rate but raised it in three conditions.
- Seven of twelve single-channel gain reversals persisted with two more seeds.
- Paired predictions separate training gains from gains during deployment.

按空白分词，摘要 226 词。四条亮点含空格和句号分别为 72、77、76、72 个字符。摘要中的三组数字依次对应[原始证据 A03、G01、C09](stage6d.md)与[三项事后敏感性检查](stage6f.md)。以上为写作样稿，投稿时将亮点另存为可编辑文件。

## 3　八章写作与证据安排

正文暂按 **9,000 词、33 页** 规划，页数已给图表留位。题名、摘要与关键词 1 页，附录 A 与声明 3 页，参考文献 7 页，合计 44 页，余 6 页用于分页、公式和文献增长。页数为内部预算。实际按单栏导出后逐页核查，中文阅读稿页数不能换算成英文页数。

| 章与英文标题 | 词数 | 页 | 本章必须回答的判断与衔接 | 中文稿图表去向 |
| --- | ---: | ---: | --- | --- |
| 1. Introduction | 950 | 4 | 从 30 Hz 的三项准确率引出“加装麦克风值得吗”。用三组既有综述说明传感器、训练与部署需分别比较，列出三个研究问题。 | 图 1，表 1 |
| 2. Review methods and scope | 1,100 | 4 | 交代实际选例和数字提取方法。定义物理输入、工况隔离、目标访问与计分时点，区分原文结果、本文复算及假设。 | 图 2，表 2 |
| 3. How operating conditions change the value of each modality | 900 | 3 | 区分独立模型、推理遮挡和删去传感器后重训。把任务级排序与同一故障的逐类排序分开，为下一章确定比较基线。 | 图 3 |
| 4. Separating sensor choice from source training | 1,200 | 4 | 分解配置差与整套方法增益，回答 RQ1。固定训练起点后，说明上线前可用的模型状态。 | 表 3a、3b |
| 5. What can a model use at deployment? | 850 | 3 | 用时间顺序区分初始校准、本批统计量、先预测后更新、更新后重推与持续更新。明确能组成配对的评分窗口。 | 表 4 |
| 6. Which faults are missed when average performance improves? | 1,500 | 6 | 将误报、漏报和故障间错分分列。先给漏报率分母，再比较工况均值和真实类别，回答 RQ2。 | 表 5a、5a 附表，表 5b 转 S1 |
| 7. Does source training change the benefit of adaptation? | 1,600 | 6 | 先呈现机械研究的缺列，再给单通道算例。分列终点差、两起点的增益与交互差，回答 RQ3。 | 图 4，表 6a、6b。表 5c、6a 附表、6b 附表、6c 依次转 S2–S5 |
| 8. Implications for evaluation and deployment | 900 | 3 | 按传感器、告警和更新决策给出最小验证设计。三项结论逐一交代证据边界及可改变判断的新对照。 | 表 7、8 |

**排版原则。** 主文保留 4 图、11 表，按首次引用顺序连续编号。其余 5 表在主文逐一引用。S1–S2 保留顺序与适应步骤拆分，S3 收纳缺格推导实例，S4 保留完整种子与批量比较，S5 仅以图像任务演示差分计算，不能作为机械证据。第 7 章正文仍须给出关键敏感性结果和交互差的适用条件。附录 A 保留检索式、数据版本和复算入口。若超页，先删除重复说明和通用算法背景，再缩减表列并另列明细，不删除分母、参照组和适用条件。

### 三个问题的写作检查

1. **RQ1　传感器配置。** [Zhao 等，表 7](https://doi.org/10.1016/j.engappai.2025.112559)的 30 Hz 振动、声振拼接与完整模型依次为 56.42%、47.42%、66.23%。两步差为 −9.00 与 +18.81 个百分点。净差 +9.81 只供系统选择。四项拼接差均值 −1.22，分别删去 20 或 30 Hz 后为 +0.93、+1.37。仅对报告结果删行重算。判断同一故障的优势模态是否反转，仍需同一标签体系下按类、按工况配对的召回率。
2. **RQ2　告警错误。** [Bian 等，S1](https://www.mdpi.com/article/10.3390/s26165065/s1)的随机初始校准每次抽 24 窗，另 456 窗供两方案共同评分。漏报率的分母只含实际故障窗。各工况先平均 25 次划分，再等权汇总。900 r/min 下从 42.80% 降到 9.51%，按归档精度变化 −33.28 个百分点。其余三工况的 75 次划分基线全为零，校准后 61 次上升、14 次持平。剔除低速工况，均差由 −6.97 转为 +1.80。保留逐类召回界，明确初始校准、持续更新和累计流指标所回答的问题不同。
3. **RQ3　训练与更新。** 每个起点分别计算更新减冻结，再比较两个增益。对单通道轴承基准采用 *channel-wise additive offset augmentation*，不译成时间平移。批量 16，10 个方向 × 3 种共有顺序 × 2 条规则。种子 0–2 与 0–4 各 12/60 组均值异号，同一位置同方向仅 7 组。单独取种子 3–4，仅 4/60，均在按类别连续排列的流中。共享记录和冻结参照限制了独立性。严格多模态域泛化能否稳定提高适应收益仍待验证。要改变这项判断，须让两种训练起点在同一目标流、相同权限和预算下分别运行冻结与相同适应器，逐窗记录预测及真实类别。

英文统一用 *within-study observation*、*partially supported conclusion* 和 *hypothesis requiring validation* 对应限定实验观察、部分支持结论与待验证假设。准确率与漏报率的差用 *percentage points*，宏平均 F1 的差用 *macro-F1 points* 并注明量表。图 4 的极值范围须标出种子数，不解释为置信区间。

## 4　EAAI 提交准备与核验

以下依据 [Guide for Authors](https://www.sciencedirect.com/journal/engineering-applications-of-artificial-intelligence/publish/guide-for-authors) 的 Aims and scope、Article types、Writing and formatting、Research data 与 References 等栏目。执行选择与期刊硬性要求分列。正式提交前复核当日版本。

| 项目 | 公开要求或建议 | 本稿执行方式 |
| --- | --- | --- |
| 格式和篇幅 | 初筛列明单栏、至多 50 页，稿件文件小于 100 MB。通用格式段另提 LaTeX 可用双栏。源文件需可编辑。 | 采用较严格的单栏要求。沿用 Markdown 和 BibTeX 管理稿件，单栏 DOCX 试排，PDF 校样核页。检查正文、图表、附录、文献与系统合成文件。 |
| 摘要与检索词 | 摘要不超过 250 词，说明人工智能贡献及工程应用。标题和摘要避免未定义缩写。英文关键词 1–6 个。 | 采用第 2 节样稿。亮点及图文摘要均为鼓励项。亮点单独交可编辑文件，文件名含 highlights，3–5 条，每条含空格至多 85 字符。图文摘要暂缓。 |
| 双匿名 | 作者题名页与匿名稿分开，补充材料也须匿名。 | 题名页单放作者、单位、通讯方式、致谢和相应利益声明。主文、补充材料、文件属性、批注、脚本路径及数据链接逐项排查身份线索。公开原文正常引用。 |
| 图表与公式 | 图另交，矢量用嵌字 PDF 或 EPS。表格及数学式可编辑。 | 4 幅 SVG 保留为源图，导出后在实际版心复查灰度、字号、边界、负号和图例。表下列注，核对交叉引用。避免把公式转为截图。 |
| 引文与补充文件 | 初投允许统一的引文格式。期刊采用作者与年份，文末按字母和年份排列。补充材料随稿提交并在文中引用。 | 按作者与年份输出，三位及以上作者用第一作者加 et al.。用 study_id 对照题录和原文表号。现稿 55 条为核对基线，移入补充材料的引文另查。正文无需访问本仓库即可理解。 |
| 数据可用性 | Option C 要求存储并提供数据链接，无法共享时解释原因。 | 列出可分享的派生表、筛选记录、脚本、环境、输入校验值与来源。核实许可后再制作匿名复算包，受限原文只给来源与版本。当前没有建立公开存档，不承诺尚未提供的链接。 |
| 人工智能辅助 | 稿件准备使用情况在参考文献前专节披露。涉及生成式工具制作图件时，逐图图注和总声明均需披露。 | 按实际使用记录核对工具、用途及人工复核。方法中另交代辅助筛选。图 1–2 核查概念与流程，图 3–4 由源数值复算。不得生成或改动原始观测。作者核实所有引文、数值与声明。 |

## 5　下一轮按顺序完成

- **7B　英文前两章与版面试排。** 以本页题名、摘要为起稿版本，用第 1 章三项比较引出图 1。第 2 章沿用[检索方案](../literature/search_strategy.md)和[筛选台账](../tables/stage6c_screening.csv)。截至 2026-12-22 登记 400 项，重点 31 项包括核到实验 18 项（含沿用旧摘录的 C07）、仅核实现 3 项、待核 10 项。说明单人辅助筛选、Web of Science 与 Scopus 未取得可核验结果集，以及事后选例。用图 1–2 和表 1–2 检查单栏版面。
- **7C　英文第 3–7 章。** 逐项核对三组复算，记录原始研究的表、图、页码和数据版本。表 6a 中 C07 若未取得同版表 III 与图 6(a)，撤下 85.88% 和 91.10%，保留汇总口径待核的原因。材料未取得不能记作原文没有对照。
- **7D　第 8 章、附录与匿名校样。** 核查三个问题在摘要、图表和结论中的证据等级。补查本页四篇邻近综述与既有 18 篇综述的重叠及必要的新增比较，增量单列。完成引文双向核对、补充材料复算与独立阅读检查。作者确认署名、许可、披露及最终投稿决定后，方进入正式提交。
