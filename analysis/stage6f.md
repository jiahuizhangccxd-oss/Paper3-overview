# Stage 6F　第二轮模拟审稿与英文写作评估

2026-12-23 · [冻结送审稿 7b81a2d](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md) · [独立阅读稿](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/review.html) · [首轮审稿](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/analysis/stage6b.md) · [本轮检查脚本](reproduce_stage6f.py)

## 编辑决定

**建议小修后进入英文定稿。可以立即启动英文初稿，暂缓正式投稿。** 评估对象为一篇按研究内对照选例的批判性综述。原先影响题名、筛选可追溯性和定量推断的三项重大问题已经解决。若改称系统综述或要估计全领域缺口比例，本结论不适用。

文章最有价值的判断是，选传感器、选择最终系统和决定是否开启更新，需要三种不同的对照。原稿中有一个读者可以当场复核的例子。30 Hz 电机上，增加声音并直接拼接后准确率低了 9.00 个百分点，保留声振再改变方法则高了 18.81 个百分点。首尾的 +9.81 个百分点不能全部归给麦克风。建议英文稿保留这个开头，以表 7 的可执行实验设计收束。

第二轮建议在英文稿中补充三项解释。下文给出可直接用于英文稿的表述。评审沿用原稿和原数据，未修改已评定的正文，也未模拟多位独立审稿人的投票。

## 一、五项质量判断

| 维度 | 二审判断 | 支持判断的证据及限制 |
| --- | --- | --- |
| 创新性 | 可以独立成文 | 表 1 给出换参照后发生变化的判断。贡献限于具体复算、失败条件及可检验的设计。领域首创、四格公式创新均缺少依据。 |
| 文献覆盖 | 满足限定选例，仍有检索局限 | 400 个工作编号有去向。重点 31 项中有 18 项核到实验、3 项只核实现、10 项仍待核。两个数据库没有可核验结果集，不能据此排除未见的完整对照。 |
| 定量严谨性 | 主结果可复算，解释需小修 | 配置差、漏报率分母与跨阶段差分一致。新增检查发现校准前的漏报率下限和种子集合重叠会影响读法。详见第三节。 |
| 章节逻辑 | 保留八章 | 第 3–4 章界定输入和冻结起点，第 5–6 章固定起点核查部署，第 7 章改变起点，第 8 章回到同一评分流。英文稿第 7 章首段应同时说清机械多模态直接证据与单通道算例的边界。 |
| 图表与表达 | 通栏阅读通过 | 4 图、16 表、16 条表注、125 处 MathML 和 55 条题录均可重建。图 4 区分终点差与交互差，范围是种子极值。85 mm 单栏版仍需拆图排字。 |

### 创新性复核

以[18 篇综述比较表](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/literature/review_comparison.md)为范围，本轮直接回查四篇最接近的工作。其余沿用前轮记录，不宣称逐篇重新取得全文。

| 问题 | 前人已覆盖 | 本文可以主张的增量 | 哪种证据会改变判断 |
| --- | --- | --- | --- |
| RQ1 | [Bhusare 与 Sayyad](https://doi.org/10.3390/machines14121509) 已要求消融和输入缺失测试 | [Xia 等表 6–7](https://arxiv.org/html/2512.24679v2)的独立准确率与固定模型遮挡损失给出相反排序。[Zhao 等表 7](https://re.public.polimi.it/bitstream/11311/1306466/1/1-s2.0-S0952197625025904-main.pdf#page=9)可分离配置变化与同输入换方法的差值 | 同一真实故障、固定独立模型、不同工况下配对的召回率，才能检验优势模态反转。 |
| RQ2 | [Horvath](https://doi.org/10.3390/vibration9040062) 已审查记录独立性、泄漏与目标数据访问 | 由[补充材料 S1](https://www.mdpi.com/article/10.3390/s26165065/s1)恢复同窗对比，解释均值改善、多个工况受损和初始错误水平之间的关系 | 同一多物理在线流的冻结与更新预测按真实类别配对，并区分漏报、误报、故障间错分。 |
| RQ3 | [Dong 等](https://arxiv.org/html/2501.18592v1) 已并列多模态泛化与测试时适应，[Xiao 与 Snoek](https://arxiv.org/html/2411.03687v1) 已讨论源端准备 | 在同一方向上区分终点排名、两组增益符号和交互差。缺一格时给出条件界，并量化结论对种子集合的敏感性 | 两种训练起点均能运行同一适应器，并在相同多物理输入、权限、预算和计分时点报告四格。 |

## 二、首轮 13 项意见逐条复核

“通过”表示原意见的验收条件已满足。“有条件通过”表示结论依赖表中列明的范围。10 项通过，3 项有条件通过。原始意见、历史工作表和首轮稿保留，便于比较。

| 编号 | 结论 | 复核位置与理由 |
| --- | --- | --- |
| P0-1 | 通过 | [双语摘要](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md#L1-L15)与[表 8](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md#L609-L619)分开任务级、工况级和单通道观察。三项更强主张均列为假设。 |
| P0-2 | 有条件通过 | [§2.1](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md#L63-L77)及[逐项台账](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/tables/stage6c_screening.csv)实现 121 + 254 + 23 + 2 = 400、31 + 369 = 400。保留实际覆盖范围及单人辅助筛选说明。 |
| P0-3 | 通过 | [表 6b 附表](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md#L528-L544)分列 80、60、40。共有三种顺序才比较三、五种子。两套结果共用前三个种子。 |
| P1-1 | 通过 | 表 1 的三项贡献逐项对应既有工作、可重算反例及推断限制。§8.1 的恒等式只用于核对差值。 |
| P1-2 | 有条件通过 | [证据索引](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/analysis/stage6d.md)的 12 个定位点均可回查。A03 本轮恢复原表核对。C07 仍沿用既有提取，不能标为二次全文核验。 |
| P1-3 | 通过 | 图 3 的 T3 两项差分别为 −38.14 与 +10.73 个百分点。T8、T9 即使合为一组，其余对照结论仍一致。表 3b 未将配置差赋予单一传感器。 |
| P1-4 | 通过 | [§6.3](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md#L377-L406)区分工况等权 −6.97 与 30,401 个故障窗次加权 −6.98 个百分点。5.12% 为条件零点。共享记录与重复评分限制已写明。 |
| P1-5 | 通过 | [§6.2](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/draft/main.md#L338-L371)的 31.29–81.00 个百分点以正常窗占比 0.30 为条件。§7.1 的两种平均交互差界均跨零，未把缺失项当作实测值。 |
| P1-6 | 通过 | §6.4、§7.1、§7.2 共用 C09，分别回答流顺序、差值分解与更新决策。图 4 与各表计为同一研究。 |
| P2-1 | 通过 | [图 1](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/paper/figures/fig1_framework.svg)每个起点各有冻结和更新路径，更新作用于下一批，真实标签只到评分环节。 |
| P2-2 | 有条件通过 | 图 2 已有实际分流，图 3B 下移。图 4 的 −0.06 点旁有跨零的种子范围。维持 175 mm 通栏条件。 |
| P2-3 | 通过 | 表 4 分开预算与计分时点。表 6a 区分五类缺项。表 8 的三类结论与 §2.3 的四类单项证据各有定义。 |
| P2-4 | 通过 | HTML 重建与送审版逐字节一致。引文键与题录集合一致，图表和公式内嵌。外部来源需联网。沿用[上轮离线渲染记录](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/analysis/stage6e.md)，本轮未重复浏览器排版测试。 |

### 选例与原始文献追溯

重点核查的 18 项实验中有 13 项进入正文。另有 3 项实现、7 项待核、5 项早期机械参照和 9 项方法参照，共 37 项。再加 18 篇综述得到 55 个引用键。该分母不能用于统计多模态实验数量。两份筛选材料之间的差异可由[复筛单元](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/tables/stage5c_review.csv)和[去向表](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/tables/stage6c_screening.csv)核查。

- 五项查到实验但未直接引用的工作中，Chan2026Motor 缺同故障固定模型配对，Li2024LearnAdapt 依赖正常属性，Li2025Online 未给同流逐类错分，Zhang2017WDCNN 与逐批因果更新的协议不同，Zhao2026Asymmetric 是同物理量多测点。这是选例范围说明，不能据此断言五篇均无相关实验。
- [Wang 等表 I](https://arxiv.org/html/2605.22028v1) 的 36 行 × 4 组显示均值与转录一致。Without Replay 只限制更新取样。不能推断初始化时从未接触离线样本。[Liu 等表 IV、VI](https://arxiv.org/pdf/2608.21302#page=7)给出的电机滚珠故障场景均值从 85.1% 到 79.2%，总均值从 81.0% 到 82.8%。齿轮箱 CAL 到完整方法为 86.8% 到 91.8%。两套设备不能拼成四格。
- [Dong 等表 2、10](https://arxiv.org/html/2605.06643v1)分别是多源和单源的冻结比较。单源原表均值 47.49% 与 42.63% 相差 4.86 个百分点。对 [Chen 等 C07](https://doi.org/10.1109/TII.2026.3691586) 本轮未重获表 III 和图 6(a)，仅沿用[既有记录](https://github.com/jiahuizhangccxd-oss/Paper3-overview/blob/7b81a2db8acdacb60f3cc164daffe720d40cd471/tables/stage3b2_review.csv)。85.88% 与 91.10% 可说明所列终点差，不能相减得到两种训练的增益差。
- 31 个重点编号不等于 32 个复筛单元。首轮 29 个编号中有 3 个各拆成两个单元，随后补查 A19 和 E03 摘要。新核验结果不追改 2026-12-22 的检索截止日或历史筛选标签。

## 三、新增的三项敏感性检查

下列检查在读过结果后设计，分别改变任务组成、核对校准前误差、拆开重复使用的种子。它们用于试探结论边界，不提供总体概率、显著性检验或跨设备复现。

### RQ1　改变留出转速的组合，配置差是否仍为负

按 Zhao2025MUGTN 表 4、5、7 的 T9–T12 转录 16 个显示均值，核对振动、声学、直接拼接和完整模型。每次从四行中删去一行，对剩余三行等权平均。未重新训练模型。单位为准确率百分点。

| 取值范围 | 拼接减振动 | 完整方法减拼接 | 完整方法减振动 |
| --- | ---: | ---: | ---: |
| 全部四项 | −1.22 | +11.01 | +9.79 |
| 去掉 5 Hz | −4.25 | +11.20 | +6.96 |
| 去掉 10 Hz | −2.95 | +12.87 | +9.92 |
| 去掉 20 Hz | +0.93 | +11.56 | +12.50 |
| 去掉 30 Hz | +1.37 | +8.41 | +9.78 |

拼接差的符号取决于保留的方向。完整方法相对振动在四个单项中均为正，删去任一行后仍为正。两者并存支持分步比较。每次轮换留出同时改变训练转速集合，无法据此定位声学在某个转速失效。各列按未舍入均差独立舍入。

### RQ2　校准前是否已有改善空间

从 S1 的 `paderborn_calibrated_policy_probe.csv` 取 24 窗预算，按工况、重复号匹配两种策略，核对两组确认启用率均为 1。各行取 25 次划分的等权均值。差值先按归档精度计算，分母为每次划分中实际故障窗数。

| 留出工况 | 校准前漏报率 | 校准后漏报率 | 变化（百分点） | 上升 / 持平 / 下降的划分数 |
| --- | ---: | ---: | ---: | ---: |
| N09_M07_F10 | 42.80% | 9.51% | −33.28 | 0 / 0 / 25 |
| N15_M01_F10 | 0.00% | 2.06% | +2.06 | 22 / 3 / 0 |
| N15_M07_F04 | 0.00% | 0.92% | +0.92 | 17 / 8 / 0 |
| N15_M07_F10 | 0.00% | 2.40% | +2.40 | 22 / 3 / 0 |

三个 N15 工况的 75 次未校准结果均为零。该指标没有继续下降的空间，实际新增漏报也不能忽略。四工况平均变化 −6.97 个百分点，去掉 N09 后为 +1.80，依次去掉三个 N15 后为 −9.99、−9.61、−10.10。故总体改善依赖保留 N09。转速、其他工况参数和初始错误水平未被单独操纵。该结果不能推出转速的因果效应，也不能据此推断同一划分内宏平均 F1 上升伴随漏报增加。

### RQ3　不共享随机种子后，还能复现多少组合

对 Simhaa2026Hidden 的 FD 固定 10 个迁移方向、3 种共有顺序、2 条规则与批量 16。每个起点先对同种子的适应减冻结，再对指定种子取均值。两组均值一正一负记作异号，取零不计。比较时同时核查哪一组为正。

| 种子集合 | 当前批 BN | Tent | 合计 | 与 0–2 组同位置且符号方向相同 |
| --- | ---: | ---: | ---: | ---: |
| 0–2 | 7/30 | 5/30 | 12/60 | 参照 |
| 0–4 | 6/30 | 6/30 | 12/60 | 7 组 |
| 仅 3–4 | 2/30 | 2/30 | 4/60 | 4 组 |

三种子与五种子结果共享 0–2，异号项并集为 17，交集为 7。只用新增的两个种子时，4 个异号组合均来自按类连续的 0→1 和 0→3，每个方向各出现两条规则。若要求两组平均增益的绝对值均大于 1 个宏平均 F1 点，0–2 与 0–4 各剩 8 项，交集也是这 4 项。此阈值沿用前轮事后敏感性检查。

只有两次重复的均值波动与三次、五次不同。两组种子互不重叠仍共享设备、记录和目标方向。两条规则也共享冻结参照。4 个组合不等于 4 台设备上的验证，更不意味着 5 个种子逐一同号。原表 6b 附表中的 0/12 仍然成立。

[训练实现](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/runner2.py#L130-L142)对每个样本的每个通道加一个沿时间轴恒定的随机偏置。[训练入口](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/runner2.py#L237-L244)和[流式评分](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/tta.py#L128-L161)分别说明增强发生于源端，Tent 用更新前的同次前向输出计分。[作者稿表 38](https://zga-arxiv.unionpdf.com/pdf/2612.03549#page=37)的 FD 五种子无增强值 70.3、91.8、92.2、33.7、33.4 与公开记录一致。增强组与三种子比较属于本文复算。

## 四、按优先级落实到英文稿

| 优先级与位置 | 建议写法 | 验收条件 |
| --- | --- | --- |
| 优先，摘要与 §7.2 | The three-seed and five-seed analyses shared their first three seeds. Using only the two additional seeds, we observed opposite mean gains in four of 60 comparisons, all under class-sorted streams. | 明示新旧集合的关系。将 shift 写为 channel-wise additive offset augmentation，避免时间平移的歧义。 |
| 优先，§6.3 与表 5a 附表 | Before calibration, the missed-fault rate was zero in all 75 splits across the three higher-speed conditions. The aggregate reduction depended on the 900 rpm condition, where the baseline rate was 42.80%. | 给出初始水平与同窗分母，保留三个工况上升的事实。 |
| 建议，§4.2 | The mean accuracy difference between concatenation and vibration alone changed sign when either the 20 Hz or the 30 Hz task was omitted. The full model outperformed vibration alone in all four tasks. | 明示删行重算均值，避免读者理解为重新划分并训练。 |

**英文定稿前。** 表 6a 的 C07 如仍未取得同版正文，建议撤下 85.88% 与 91.10% 这组非核心数字，保留“冻结结果与最终结果的汇总口径待核”。若保留数字，应由同版表 III、图 6(a) 逐项复核。材料可得性不改变 RQ3 的主判断。

**投稿前。** 按目标期刊确定综述类型、引用格式、版心和补充材料提交方式。若继续采用批判性综述定位，方法部分须保留实际检索日期、未取得结果的数据库、单人辅助筛选与事后选例。若扩大检索，应另列增量、版本合并和改变判断的证据。当前稿不支持全面系统筛选或首创性声明。

## 五、复现与核查范围

从仓库根目录运行。脚本只读，使用 Python 3.9+ 标准库，按下列顺序传入原始字节。所需输入为 [Bian S1](https://www.mdpi.com/article/10.3390/s26165065/s1)、[Part 6](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part6/p6_streams/tta.csv)、[Part 7 种子 0–2](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part7_seed0-1-2/p7_streams_a/tta.csv) 和 [Part 7 种子 3–4](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part7_seed3-4/p7_streams_a/tta.csv)。文件校验值写在脚本中。

```bash
python3 analysis/reproduce_stage6f.py S1.zip part6.csv part7_012.csv part7_34.csv
```

本轮重跑 Stage 2C、3B-2、3C、4B、4C、5A–5C、6A–6E 共 13 个已有脚本，均通过。Stage 2C 的 CSV 与原表相同，Stage 6E 以 Pandoc 3.1.11.1 重建的三幅图与 HTML 均与送审提交一致。新脚本单独读取原始表格，不调用这些脚本。批量 16、三种共有顺序时，Part 6 与 Part 7 共有的 540 个分数逐项相等。前轮 900 项还包括批量 64 的 360 项。全部核查未重训模型。本报告属于同一项目的模拟复审，未完成独立双人筛选或期刊外审。
