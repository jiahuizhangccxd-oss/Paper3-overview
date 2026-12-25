# 已有综述核验与第 1 章“拟制表 1”（REV-01 ~ REV-04，第三轮全文精读版）

> **核验原则（2026-12-25 全文精读）**：本轮已直接下载并精读 `REV-02`（Brunel BURA OA PDF，20 页 / 120,300 字符）、`REV-03`（arXiv HTML，166,184 字符）、`REV-04`（arXiv HTML，323,327 字符）以及 `REV-01` 出版商公开 HTML（47,434 字符）。所有 `✓` / `✗` / `Partial` 均附明确全文检索证据；仍无法从当前公开文本确认的单元格保留 `?`，绝不猜测。

---

## 1. 全文精读核验结果

| 编号 | 核验等级与文本量 | 关键全文证据（精确命中统计） |
| --- | --- | --- |
| `REV-01` | `Verified_PartialHTML`（`ieee-jas.net` 47,434 字符；全文 PDF 2,637 KB 待核） | pp. 1963–1984；`DG` 为核心主线；HTML 正文命中 `multimodal` 1 次（参考文献 `Xu et al.`）；`test-time` / `source-free` / `SFDA` / `CTTA` / `per-class` 均为 0 次。 |
| `REV-02` | `Verified_FullText`（Brunel BURA OA PDF，20 页，120,300 字符） | **明确涵盖** `DA`、`SFDA`（12+13 次）、`DG`（20 次）以及专节 **`D. Online Test-Time Domain Adaptation (OTTDA)`**；**明确未涵盖** `CTTA`（0 次）与 **`multimodal`/`multi-modal`/`multi-sensor`（全部 0 次！）**；`per-class` 0 次（`class-wise` 1 次仅用于选择性适应，非 $\Delta R_c$ 评估）；`leakage` 1 次泛指防泄漏，无系统性 `window` 切分审计。 |
| `REV-03` | `Verified_FullText`（`arXiv:2501.18592` HTML，166,184 字符） | **明确涵盖** `MMDA`、**`source-free` MMDA（15 次）**、`MMDG`、**`TTA` 与 `Continual TTA`（9 次）**及基础模型；`fault diagnosis`/`machinery`/`bearing`/`vibration` **均为 0 次**（仅 `industrial inspection` 1 次、`time series` 1 次作为背景）；`class-wise` 1 次指动量队列机制，非机械 $\Delta R_c$ 审计。 |
| `REV-04` | `Verified_FullText`（`arXiv:2609.01679v1` HTML，323,327 字符） | **明确涵盖** **`Source-Free, Online, and Continual Adaptation`（14 次）**、`DG`（5 次）、`multimodal`/`multi-modal`（18 次）；**明确涉及工业状态监测**并直接引用 `S009` 与 `S010`（在线机械故障 TTA/CTTA）；无 `vibration` 物理信号分析（0 次）；`class-level` 1 次指原型汇总，无逐类 $\Delta R_c$ 或切分泄漏审计。 |

---

## 2. 第 1 章“拟制表 1（已有综述对比表）”定稿候选

> 标记说明：`✓` = 全文明确专章/实质覆盖；`Partial` = 仅少量引用、背景提及或非工业领域；`✗` = 全文已核实未覆盖（0 命中）；`?` = 公开全文尚不完整，待核完整 PDF。

| 编号 | 综述（年份 / 期刊） | 研究对象 | DA | SFDA | DG | TTA / CTTA | 多物理模态异质性 | 类别级可靠性 / $\Delta R_c$ | 协议可比性与泄漏审查 | 与本综述（R01-MMFD）的核心差异 |
| --- | --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `REV-01` | Chen et al. (2025), *IEEE/CAA JAS* 12(10):1963–1984 | 机械故障诊断 | `?` | `?` | `✓` | `?` | `Partial`（HTML 仅 1 处引用） | `?` | `?` | 以 DG 学习机制为主线；本文聚焦多物理模态、DG×TTA 与在线逐类退化。 |
| `REV-02` | Wang et al. (2025), *KBS* 327:114109（20 页 OA 全文已核） | 智能故障诊断 | `✓` | `✓` | `✓` | `Partial`（有 OTTDA 专节，无 CTTA） | `✗`（0 命中） | `Partial`（仅提选择性适应，无 $\Delta R_c$） | `Partial`（仅 1 次泛指防泄漏，无切分审计） | 已覆盖单模态 DA/SFDA/DG/OTTDA，但**完全未覆盖多物理模态与 CTTA/泄漏审计**。 |
| `REV-03` | Dong et al. (2026), *TPAMI* / `arXiv:2501.18592`（全文已核） | 通用多模态（视觉/音视频/3D/VLM） | `✓` | `✓` | `✓` | `✓`（含 Continual TTA） | `Partial`（通用模态，故障诊断 0 命中） | `✗`（无机械 $\Delta R_c$） | `✗`（仅 1 次提隐私泄漏） | 通用方法学锚点，但未面向机械多物理传感与诊断协议防泄漏。 |
| `REV-04` | Niu et al. (2026), *MIR* / `arXiv:2609.01679v1`（全文已核） | 通用 AI 测试时自我改进 | `Partial` | `✓` | `Partial`（5 次） | `✓`（含 Continual TTA，引 `S009`/`S010`） | `Partial`（提工业监测与多模态，无振动信号） | `Partial`（类先验/原型汇总，无 $\Delta R_c$） | `✗`（无窗口/切分泄漏审计） | 侧重反馈信号与推理扩展，未落地至工业多物理模态退化与协议审计。 |
| **本文** | **R01-MMFD (2026)** | **机械与工业设备故障诊断** | `Partial`（背景） | `✓`（对照） | `✓` | `✓` | `✓`（真伪核验） | `✓`（$\Delta R_c$ 审计） | `✓`（38 列风险评级） | 填补“工业多物理模态 × DG/TTA × $\Delta R_c$ × 协议防泄漏”交叉空白。 |
