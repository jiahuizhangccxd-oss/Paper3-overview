# Paper3-综述

**多模态工业故障诊断中的域泛化与测试时适应**

当转速、负载或设备变化时，振动、声学和电气信号对不同故障的诊断价值会怎样变化？这篇综述从源域训练和目标域部署两个阶段梳理证据，重点考察整体性能改善时，哪些故障类别仍可能更难识别。

## 阅读顺序

| 文档 | 用途 |
| --- | --- |
| [Stage 2C 证据缺口补检](analysis/stage2c.md) | 查看哪些问题由补检推进，哪些仍缺同协议对照 |
| [Stage 2C 轴承四格结果](tables/stage2c_fd.csv) | 复查源端偏移增强与 BN、Tent 的交互，含[复算脚本](analysis/reproduce_stage2c.py) |
| [Stage 2B 核查报告](analysis/stage2b.md) | 阅读 10 篇核心研究的协议、分组结果和证据缺口 |
| [Stage 2B 数值对照](tables/stage2b_comparisons.csv) | 按研究、任务、指标和参照复算 323 条差值 |
| [Stage 2A 证据分析](analysis/stage2a.md) | 阅读三个问题的判断、原表复算和 50 篇逐篇记录 |
| [引言初稿](paper/draft/main.md) | 阅读研究动机、范围及三个研究问题 |
| [已有综述对照](literature/review_comparison.md) | 核对选题重叠、证据来源与待补工作 |
| [综述大纲 V1.0](paper/outline.md) | 查看章节安排和每章需要回答的问题 |
| [检索与筛选方案](literature/search_strategy.md) | 复核检索范围、证据分层与纳入条件 |
| [文献矩阵](tables/literature_matrix.csv) | 对照设备、模态、数据访问条件与评价协议 |
| [研究问题](analysis/research_gaps.md) | 查找支持或反驳各项假设的证据 |
| [参考文献库](references/references.bib) | 保存核对过的题录 |

## 当前进度

Stage 2C 补检增加 9 项研究，累计 65 项原始研究候选、8 篇综述，共 73 条题录。文献矩阵按协议拆分后有 70 行，按 study_id 去重。候选尚未计入正式系统综述统计。大纲 V1.0 和引言初稿保持原样。

已从单通道轴承公开结果重建普通训练与偏移增强各自搭配冻结和适应的对照。多物理模态下的独立逐类比较、适应前后逐类变化和专门 DG 的成组对照仍待核。Stage 2A 初筛 50 篇，Stage 2B 定向回查 10 篇。P 为部分证据，X 为跨领域成组对照，B 为方法或协议参考。

优先梳理机械设备多模态域泛化（DG）、测试时适应（TTA）和持续测试时适应（CTTA）。传统域适应（DA）用于比较数据访问条件。单模态机械诊断和其他领域的多模态研究单独归类。
