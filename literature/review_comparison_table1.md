# 已有综述核验与第 1 章“拟制表 1”初稿（REV-01 ~ REV-04，第二轮深核）

> **核验原则（2026-12-24 第二轮更新）**：严格区分“已核验公开页面/元数据/局部正文”与“待完整 PDF 核验字段”。凡未在公开检索片段或页面直接确认的内容，均如实标注 `?` 或 `待PDF核验`，绝不猜测或补造。

---

## 1. 核验状态总览

| 编号 | 引用与标识符 | 核验等级 | 已确认核心事实（本轮新增标 **粗体**） | 仍待完整 PDF 核验项 |
| --- | --- | --- | --- | --- |
| `REV-01` | Chen, Y., Zhang, D., Yan, R., & Xie, M. (2025). *Applications of Domain Generalization to Machine Fault Diagnosis: A Survey*. *IEEE/CAA Journal of Automatica Sinica*, 12(10), Oct. 2025. DOI: [`10.1109/JAS.2025.125120`](https://www.ieee-jas.net/article/doi/10.1109/JAS.2025.125120?pageType=en) | `Verified_PartialHTML` | 从学习机制视角分类梳理机械故障诊断 DG 方法（含多源域对抗 MSDAL、GAN 数据增强等），按时间脉络梳理演进与挑战；正文中引用了多模态特征融合相关文献。 | 是否专章讨论多物理模态异质性；是否覆盖 SFDA/TTA/CTTA；是否讨论类别级可靠性或 $\Delta R_c$；总纳入篇数与检索协议。 |
| `REV-02` | Wang, C., Wang, Z., Liu, W., Liu, X., et al. (2025). *A comprehensive survey on domain adaptation for intelligent fault diagnosis*. *Knowledge-Based Systems*, 327, 114109 (pp. 1–16). Jul. 2025. DOI: [`10.1016/j.knosys.2025.114109`](https://bura.brunel.ac.uk/handle/2438/32019) | `Verified_Abstract_Meta`（机构库含 OA PDF） | 聚焦智能故障诊断中的传统域适应（DA）；**本轮经 Brunel BURA 页面确认明确涉及 `source-free domain adaptation`（SFDA）、`domain generalization`（DG）与 `partial domain adaptation`**。 | 需打开完整 OA PDF 核查是否覆盖在线 TTA/CTTA、多物理模态融合、逐类可靠性与泄漏审查。 |
| `REV-03` | Dong, H., et al. (2026). *Advances in Multimodal Adaptation and Generalization: From Traditional Approaches to Foundation Models*. *IEEE TPAMI* (accepted/2026); arXiv: [`2501.18592`](https://arxiv.org/abs/2501.18592); GitHub: [`donghao51/Awesome-Multimodal-Adaptation`](https://github.com/donghao51/awesome-multimodal-adaptation) | `Verified_Abstract_Repo` | 通用领域综述，系统定义 5 类多模态适应场景（Multimodal DA、Multimodal TTA、Multimodal DG 及基础模型适应/迁移），配套仓库收录 ICML 2025、AAAI 2026、ICML 2026 等工作；**公开 HTML 定向检索未命中 `fault`/`sensor`/`industrial`/`time series` 相关条目**。 | 完整 PDF 中是否零星提及工业/时序应用；是否讨论逐类退化或 `Predict_then_Adapt` 时序。 |
| `REV-04` | Niu, S., et al. (2026). *A Survey on Self-Improving Test-Time Intelligence: Feedback-Driven Adapting, Learning, and Scaling at Inference*. *Machine Intelligence Research* (accepted); arXiv: [`2609.01679v1`](https://arxiv.org/abs/2609.01679); DOI: [`10.1007/s11633-026-1694-1`](https://doi.org/10.1007/s11633-026-1694-1) | `Verified_PartialHTML` | 系统梳理测试时自我改进智能（反馈驱动适应、学习与推理扩展），涉及多模态学习、生成模型、机器人与医疗，讨论类别先验偏移；**本轮经 HTML 定向检索确认包含工业状态监测（`industrial condition monitoring`）并直接引用了在线机械故障持续 TTA 论文（即本文 `S009`）**。 | 是否专章分析机械多物理传感异质性、逐类 $\Delta R_c$ 或窗口切分/泄漏风险审查。 |

---

## 2. 第 1 章“拟制表 1（已有综述对比表）”初稿（V1.2 第二轮）

> 标记说明：`✓` = 公开页面/HTML/元数据已明确确认覆盖；`Partial` = 仅部分覆盖、少量引用或通用背景；`✗` = 明确非核心对象；`?` = 公开信息不足，仍待完整 PDF 核验。

| 编号 | 综述（年份 / 期刊） | 研究对象 | DA | SFDA | DG | TTA / CTTA | 多物理模态异质性 | 类别级可靠性 / $\Delta R_c$ | 协议可比性与泄漏审查 | 与本综述（R01-MMFD）的核心差异 |
| --- | --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `REV-01` | Chen et al. (2025), *IEEE/CAA JAS* 12(10) | 机械故障诊断 | `?` | `?` | `✓` | `?` | `Partial`（引用多模态工作，专章待核） | `?` | `?` | 以 DG 学习机制为主线；本文进一步聚焦多物理模态、DG×TTA 协同及在线适应逐类退化。 |
| `REV-02` | Wang et al. (2025), *KBS* 327:114109 | 智能故障诊断 | `✓` | `✓` | `✓` | `?` | `?` | `?` | `?` | 已确认覆盖 DA/SFDA/DG（含部分域）；本文重点补齐在线 TTA/CTTA、真伪多模态筛选与泄漏审计。 |
| `REV-03` | Dong et al. (2026), *TPAMI* / arXiv:2501.18592 | 通用多模态（视觉/音视频/3D/VLM） | `✓` | `?` | `✓` | `✓` | `Partial`（通用模态，非工业物理信号） | `?` | `?` | 提供第 2/4/5 章通用方法学锚点，但未面向工业机械信号与故障机理。 |
| `REV-04` | Niu et al. (2026), *MIR* / arXiv:2609.01679v1 | 通用 AI 测试时自我改进 | `?` | `?` | `?` | `✓` | `Partial`（提及多模态学习；已引 `S009`） | `?` | `?` | 已确认涉及工业状态监测与持续 TTA；本文落地至多物理模态退化、双阈值门控与协议防泄漏。 |
| **本文** | **R01-MMFD (2026)** | **机械与工业设备故障诊断** | `Partial`（背景） | `✓`（对照） | `✓` | `✓` | `✓`（真伪核验） | `✓`（$\Delta R_c$ 审计） | `✓`（38 列风险评级） | 填补“工业多物理模态 × DG/TTA × 类别级可靠性 × 协议防泄漏”交叉空白。 |
