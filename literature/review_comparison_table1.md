# 已有综述核验与第 1 章“拟制表 1”初稿（REV-01 ~ REV-04）

> **核验原则（2026-12-24）**：严格区分“已核验公开页面/元数据/局部正文”与“待完整 PDF 核验字段”。凡未在公开检索片段或页面直接确认的内容，均如实标注 `Pending_FullText` 或 `待PDF核验`，绝不推测或补造。

---

## 1. 核验状态总览

| 编号 | 引用与标识符 | 核验等级 | 已确认核心事实 | 待完整 PDF 核验项 |
| --- | --- | --- | --- | --- |
| `REV-01` | Chen, Y., Zhang, D., Yan, R., & Xie, M. (2025). *Applications of Domain Generalization to Machine Fault Diagnosis: A Survey*. *IEEE/CAA Journal of Automatica Sinica*, 12(10), Oct. 2025. DOI: [`10.1109/JAS.2025.125120`](https://www.ieee-jas.net/article/doi/10.1109/JAS.2025.125120?pageType=en) | `Verified_PartialHTML` | 从学习机制视角分类梳理机械故障诊断 DG 方法（含多源域对抗 MSDAL、GAN 数据增强等），并按时间脉络总结演进与开放挑战；正文中提及并引用了多模态特征融合相关文献。 | 全文是否单列“多物理模态异质性”章节；是否覆盖 TTA/CTTA/SFDA；是否讨论类别级可靠性或 $\Delta R_c$；总纳入篇数与检索协议。 |
| `REV-02` | Wang, C., Wang, Z., Liu, W., Liu, X., et al. (2025). *A comprehensive survey on domain adaptation for intelligent fault diagnosis*. *Knowledge-Based Systems*, 327, 114109 (pp. 1–16). Jul. 2025. DOI: [`10.1016/j.knosys.2025.114109`](https://bura.brunel.ac.uk/handle/2438/32019) | `Verified_Abstract_Meta`（机构库含 OA PDF） | 聚焦智能故障诊断中的传统域适应（DA），关键词涵盖 `domain adaptation; industrial fault diagnosis; small sample; distribution discrepancy; transfer learning`。 | 需下载 BURA OA PDF 确认是否涵盖 SFDA、在线 TTA/CTTA、多物理模态融合及协议泄漏审查。 |
| `REV-03` | Dong, H., et al. (2026). *Advances in Multimodal Adaptation and Generalization: From Traditional Approaches to Foundation Models*. *IEEE TPAMI* (accepted/2026); arXiv: [`2501.18592`](https://arxiv.org/abs/2501.18592); GitHub: [`donghao51/Awesome-Multimodal-Adaptation`](https://github.com/donghao51/awesome-multimodal-adaptation) | `Verified_Abstract_Repo` | 通用领域综述，系统定义 5 类多模态适应场景（含 Multimodal DA、Multimodal TTA、Multimodal DG 及基础模型适应/迁移），配套持续更新仓库已收录 ICML 2025、AAAI 2026、ICML 2026 等最新工作。 | 完整 PDF 中是否涉及工业机械/故障诊断案例；是否统计逐类退化或流式预测时序（`Predict_then_Adapt`）。 |
| `REV-04` | Niu, S., et al. (2026). *A Survey on Self-Improving Test-Time Intelligence: Feedback-Driven Adapting, Learning, and Scaling at Inference*. *Machine Intelligence Research* (accepted); arXiv: [`2609.01679v1`](https://arxiv.org/abs/2609.01679); DOI: [`10.1007/s11633-026-1694-1`](https://doi.org/10.1007/s11633-026-1694-1) | `Verified_PartialHTML` | 系统梳理测试时自我改进智能（反馈驱动的适应、学习与推理扩展），涉及多模态学习、生成模型、机器人与医疗等，讨论类别先验偏移与推理阶段信号。 | 全文是否包含工业机械故障诊断案例、多物理模态传感异质性及窗口切分/泄漏风险审查。 |

---

## 2. 第 1 章“拟制表 1（已有综述对比表）”初稿

> 标记说明：`✓` = 已在公开元数据/片段确认覆盖；`△` = 部分相关或仅作通用背景/少量引用；`✗` = 明确非核心对象；`?` = 公开页面信息不足，待完整 PDF 核验（禁止提前写 `✗`）。

| 编号 | 综述（年份 / 期刊） | 研究对象 | 覆盖范式（DA / SFDA / DG / TTA-CTTA） | 多物理模态异质性 | 类别级可靠性 / $\Delta R_c$ | 协议可比性与泄漏审查 | 与本综述（R01-MMFD）的核心差异 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `REV-01` | Chen et al. (2025), *IEEE/CAA JAS* 12(10) | 机械故障诊断 | DG ✓；DA/SFDA/TTA-CTTA `?` | △（引用多模态工作，专章待核） | `?`（待 PDF 核验） | `?`（待 PDF 核验） | 以 DG 学习机制为主线，本综述进一步聚焦多物理模态、DG×TTA 协同及在线适应逐类退化。 |
| `REV-02` | Wang et al. (2025), *KBS* 327:114109 | 智能故障诊断 | DA ✓；SFDA/DG/TTA-CTTA `?` | `?`（待 OA PDF 核验） | `?`（待 OA PDF 核验） | `?`（待 OA PDF 核验） | 聚焦传统 DA 与分布差异度量，本综述聚焦无源/未知目标域及严格在线评估协议。 |
| `REV-03` | Dong et al. (2026), *TPAMI* / arXiv:2501.18592 | 通用多模态（视觉/音视频/3D/VLMs 等） | DA ✓ / DG ✓ / TTA ✓（含基础模型） | △（通用模态，非工业机械物理信号） | `?`（待 PDF 核验） | `?`（待 PDF 核验） | 提供第 2/4/5 章通用方法学锚点，但未面向工业设备多物理模态信号与机械故障机理。 |
| `REV-04` | Niu et al. (2026), *MIR* / arXiv:2609.01679v1 | 通用 AI 测试时自我改进 | TTA/测试时学习 ✓（含类别先验偏移讨论） | △（提及多模态学习，非机械传感） | `?`（待 PDF 核验） | `?`（待 PDF 核验） | 侧重反馈信号与推理扩展，本综述落地至机械诊断中的模态退化、双阈值门控与泄漏审计。 |
| **本文** | **R01-MMFD (2026)** | **机械与工业设备故障诊断** | **DG ✓ / TTA-CTTA ✓（SFDA 显式对照 ✓）** | **✓（物理模态核验、拦截假多模态）** | **✓（逐类 $\Delta R_c$ 与局部坍塌）** | **✓（38 列协议审计 + 风险分级）** | 填补“工业多物理模态 × DG/TTA × 类别级可靠性 × 协议防泄漏”交叉空白。 |
