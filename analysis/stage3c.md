# Stage 3C　三个研究问题的证据索引与复算

2026-12-19 · [正文与六张表](../paper/draft/stage3c.md) · [IEEE X01b 逐项记录](../tables/stage3c_x01b.csv) · [检索日志](../literature/search_strategy.md#stage-3c) · [原协议矩阵](../tables/literature_matrix.csv)

## 1　如何使用这份初稿

沿用[大纲 V1.1](../paper/outline.md)与[第 1 章原稿](../paper/draft/main.md)。正文文件按章给出可供整合的论证段落和图表。表 1–6 的研究为针对性选例。图 1 描述研究设计，图 3 为证据覆盖表，图 4 根据公开结果生成。图 2 在正式检索及排除统计完成后再画。本稿不作最终纳入声明。

| 正文位置 | 已查原文或实现（study_id） | 研究内比较与核查入口 | 写作判定和改变判定所需的证据 |
| --- | --- | --- | --- |
| 表 1 | Dong2026MM、Wang2026Industrial、Wang2025OTTA、Lin2027OOD | [各文所读章节](../literature/review_comparison.md#stage-3a) | 综述定位。已有综述涉及模态差异与训练部署两阶段，不能主张首次并列 |
| 表 2、图 3 | Ren2026UCF、Huang2026Distill、Wang2026MTMAG | [A01、A07](stage3b2.md) 与 [C01](stage2c.md) | 资料可支持划分和选模的差异。A07 需要跨速表与逐类表的同一划分标识 |
| 图 3 | Ali2026Hypergraph，C04-stator | [作者稿 §III–IV](https://arxiv.org/html/2510.15547v1) 图 5–6 与下文代码核查 | 可写同任务分信号表现。缺同类跨工况配对 |
| 表 3 | Xia2026Dual、Zhao2025MUGTN | [A02、A03 逐项数值](../tables/stage2b_comparisons.csv)及[代码边界](stage3b2.md) | 可写单用与遮挡的排序差异、拼接收益变号。若要主张互补机制，须有等预算子集重训和同样本纠错 |
| 表 3 | Kaya2026IoT，C02-holdout。Dong2026MMDGBench，D01-3S、D01-1S | [复核和方向统计](stage3b2.md)，[复算](reproduce_stage3b2.py) | 任务级结果。不能以重新留出训练的结果替代固定模型换速 |
| 表 4 | Zhu2024Cloud、Zhao2026SGTA、Chen2026DiagConTA、Liu2026CGSA | [A20、C08 预测顺序](stage2c.md)，[A18、C07 分组](stage3b2.md) | 代码与作者报告分列，不能将不同更新步数和计分口径的得分直接排名 |
| 第 5 章 | Yang2024READ、Chen2025Selective | [协议矩阵](../tables/literature_matrix.csv)所列 ICLR §3、4.1 和 PMLR 摘要 | 跨领域类比。在机械共同偏移条件下的作用待验证 |
| 表 5 | Wang2026Replay，表 I | [A16 分组](stage2b.md)、[召回界](stage3b2.md)与本轮中位数 | 只能写场景损益和给定分母的下界。没有同流真实类计数时不填实测召回 |
| 表 6a | Dong2026MMDGBench、Wang2026Replay、Liu2026CGSA、Chen2026DiagConTA | [研究内缺格](stage3b2.md) | 不跨研究补格。C07 的 PCL 对照也不能自动等同于专门 DG 与 ERM |
| 表 6b、图 4 | Simhaa2026Hidden，C09-iid、dir1、dir0.1、sorted | [原表转录与复算](../tables/stage2c_fd.csv)及下文检验 | 机械单通道的计算示例。多物理输入、专门 DG 与匹配 TTA 的交互方向保留为假设 |

## 2　从数据库新记录回查实际输入

**C04 与本轮 X01b.27 指向同一 DOI。** [发表记录](https://doi.org/10.1109/JSEN.2025.3648413)称为多模态，作者稿中的图 5 是同一定子分类任务的电流、振动分别评估。作者稿 §III–IV 对两种信号给出不同的时间窗。相同的测试数量不足以证明窗口一一匹配。

- [公开入口](https://github.com/EngrUsmaanAli/MM-HCAN/blob/937e239293fc7db2deaac3d7f3127c1c93792150/main.py#L151-L155)调用[加载器](https://github.com/EngrUsmaanAli/MM-HCAN/blob/937e239293fc7db2deaac3d7f3127c1c93792150/utils/dataloader.py#L6-L29)，先随机划出约 20% 测试集，再在其余样本中随机划出约四分之一验证集。该路径未体现按完整工况留出。
- [样本构造](https://github.com/EngrUsmaanAli/MM-HCAN/blob/937e239293fc7db2deaac3d7f3127c1c93792150/utils/dataset.py#L26-L56)按类别将频谱图文件序号与时间序列的列号关联。物理来源和时间同步需另核。默认图像尺寸 64×64、入口批量 16 与作者稿 §III-B 的 224×224、批量 32 不同。不能用仓库默认值替换所有论文设置。
- 作者稿图 5 附近的电流分类描述给出 499、499、497 个正确样本，每类 500 个。按这些文字计算为 1495/1500，约 99.67%，与同段给出的 99.61% 不完全一致。可能涉及单次图示和多次汇总，尚未查明。暂不把两者作为同一组数。此项异议限于作者稿。

**其他新增记录。** X01b.33 的[正文数据说明](https://www.researchgate.net/publication/408296571_Fault_Diagnosis_Under_Unknown_Operating_Conditions_Based_on_Adaptive_Graph_Learning_and_Dual-Weighted_Contrastive_Mechanism)显示 CWRU 采用驱动端 12 kHz 加速度信号，多视图图增强不能证明多物理输入。X01b.39 的 [RubNet](https://doi.org/10.1109/JSEN.2026.3695046) 对齐振动与低频状态参数，强调传感器位置和方向变化下的在线检测。未据摘要确认无标签目标流驱动测试时更新。X01b.29、30、32 仍待全文，先查输入张量、目标首次可见时点和完整工作点留出。

## 3　终点差与交互差方向是否一致

输入为 [C09 的原始结果文件](https://github.com/Simhaatt/domain-adaption/blob/76b7f768d788e8085b267efd7c5a0ddbb9cee83b/results/part6/p6_streams/tta.csv)。采用 [Stage 2C 过滤条件](reproduce_stage2c.py)，仅保留 FD、CNN、NO_ADAPT、src、default、批量 16，以及 none、bn_batch、tent 三条规则。10 方向 × 4 顺序 × 3 种子 × 2 起点 × 3 规则为 720 个单元。重新生成的 88 行（80 行方向结果加 8 行均值）与前轮归档一致。

逐方向在每个种子内计算终点差和交互差，再分别求种子均值。两个均值乘积小于零记作异号。要求每个种子的两项差值均分别与两项均值同号，才记作三种子一致。零差不记异号。

| 顺序 | 当前批 BN 异号数 / 10 | 其中三种子一致 | Tent 异号数 / 10 | 其中三种子一致 |
| --- | ---: | ---: | ---: | ---: |
| 随机打乱 | 1 | 0 | 1 | 0 |
| Dirichlet α=1 | 3 | 2 | 3 | 3 |
| Dirichlet α=0.1 | 2 | 2 | 3 | 1 |
| 按类别连续 | 3 | 1 | 2 | 1 |
| 合计 | 9/40 | 5 | 9/40 | 5 |

**异号是否仅由近似并列引起？** 下面以两项均值绝对值都严格超过给定阈值为条件，计数分母始终为原来的 80 个比较。阈值为事后敏感性检查，不能解释成统计显著性或工程最低有效差。

| 阈值（点） | 终点高，增益小 | 终点低，增益大 | 合计 | 其中三种子一致 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 12 | 6 | 18 | 10 |
| 0.1 | 11 | 6 | 17 | 10 |
| 0.5 | 10 | 4 | 14 | 10 |
| 1 | 8 | 4 | 12 | 9 |
| 2 | 6 | 4 | 10 | 9 |

例如方向 3→2、随机打乱、Tent 的增强组终点只高 0.091 点，交互差却为 −9.305 点，不能把这次微弱的终点优势写成稳定提升。此分析只描述同一基准内的比较，规则共用冻结分数，多个方向也共享域。

## 4　复算入口

在仓库根目录用 Python 3.9 或更新版本运行。第二条命令的参数指向上文固定提交中的原始文件。移除 `--figure` 即仅读取并核验，保留该参数会重新生成图 4。

```bash
python3 analysis/reproduce_stage3b2.py
python3 analysis/reproduce_stage3c.py /path/to/tta.csv --figure
```

本轮复核代表性结果并静态阅读实现，未训练模型。公开作者的原始结果文件与论文 PDF 均不随仓库分发。
