# Screening & Verification Log (R01-MMFD)

## 1. PRISMA Stage Summary (Running Count)
| Stage | Count | Notes |
| --- | --- | --- |
| Records identified (Databases) | Pending batch export | Run WoS / Scopus / IEEE Xplore / arXiv queries from `search_strategy.md` |
| Pilot & targeted candidate records audited | 19 (`REV-01`~`REV-04`, `S001`~`S015`) | Updated `2026-12-24` (round 2) |
| Core & contrast studies entered into matrix | 15 (`S001`–`S015`) | `S001`–`S003` pilot + `S004`–`S011` round 1 + `S012`–`S015` round 2 |
| Existing surveys tracked for Table 1 | 4 (`REV-01`~`REV-04`) | See `literature/review_comparison_table1.md` |

## 2. Verification Batch Log
| Batch Date | Source | Scope | Items | Status |
| --- | --- | --- | --- | --- |
| `2026-12-24` | Prior pilot audit (`c_d2b1af7d35fff567`) | Pilot 38-col matrix entries | `S001`, `S002`, `S003` | `S001` partial HTML verified; `S002` full-text verified; `S003` partial HTML/meta verified |
| `2026-12-24` | Public web / publisher / arXiv / DBLP (Round 1) | Survey & candidate verification | `REV-01`~`REV-04`, `S004`–`S011` | Initial Table 1 draft & 8 candidates logged |
| `2026-12-24` | Public web / arXiv HTML / BURA / Crossref (Round 2) | Deeper verification + DOI backfill + `S012`–`S015` | `REV-01`~`REV-04`, `S003`, `S005`–`S011`, `S012`–`S015` | `REV-02` confirmed SFDA+DG coverage; `REV-04` confirmed industrial CM & cites `S009`; `S003` confirmed `TES001V` triaxial accel + sliding window 1024 / step 64 (93.75% overlap); backfilled DOIs for `S005`, `S006`, `S009`, `S010`, `S011`; added `S012`–`S015` |

## 3. Candidate Tracking Notes (`S004`–`S015`)
- **`S004`** (Zhang & Zhao, 2026, *Meas. Sci. Technol.* 37(21):216206, DOI `10.1088/1361-6501/ae6de4`): Acoustic+vibration spectral fusion, dual-branch cross-attention, hyperbolic prototype triplet loss, conditional domain adversarial. Pending full PDF.
- **`S005`** (Wan et al., 2026, *Adv. Eng. Inform.* 76:104939, **DOI `10.1016/j.aei.2026.104939`**): Evidential deep learning multi-modal DG for PMSM. Pending full PDF for exact signal modalities.
- **`S006`** (Wu et al., 2024/2025, *EAAI*, **DOI `10.1016/j.engappai.2024.109550`**): Vibration+acoustic adversarial-causal representation DG. Pending full PDF.
- **`S007`** (Yoon et al., 2026, SKKU Pure): *Bio–SFDA* physics-guided multimodal 1D<->2D vibration-spectrogram SFDA. Single-sensor derived views; pending journal/DOI & full PDF.
- **`S008`** (Bing et al., 2026, *IEEE TIE*): PMSM ITSC multimodal DG. Pending IEEE DOI & full PDF.
- **`S009`** (Tian et al., 2025/2026, *Neural Networks* 194:108192, **DOI `10.1016/j.neunet.2025.108192`**): Continual TTA for online machinery fault diagnosis (OA; cited by `REV-04`). Pending full PDF.
- **`S010`** (Tian et al., 2025, *KBS* 331:114831, **DOI `10.1016/j.knosys.2025.114831`**): Evidential deep learning TTA for online machinery fault diagnosis. Pending full PDF.
- **`S011`** (Shi et al., 2026, *KBS*, **DOI `10.1016/j.knosys.2026.117146`**): Subspace collaborative continual TTA in non-stationary streams. Pending full PDF.
- **`S012`** (Zou et al., 2026, `arXiv:2611.15051v1`, DOI `10.48550/arXiv.2611.15051`): *TFC-MMFD* multimodal fusion foundation model (LLaMA + LoRA + Q-Former) integrating context, vibration seq, time-domain features, time-frequency images, audio, and fault-mode text; outperforms strongest of 8 DG baselines by 10.57 pp. **High relevance to Ch. 4/7 Foundation Model positioning.**
- **`S013`** (Wang, Yang, & Zhang, 2026, *J. Ind. Inf. Integr.* 101237, DOI `10.1016/j.jii.2026.101237`): Prototype-guided DG + **imbalance-aware TTA**. **Direct anchor for Ch. 5 DG×TTA & Ch. 6 imbalance vs. shift degradation.** Pending full PDF to confirm modalities.
- **`S014`** (2024/2025, *IEEE TII* 21(1):107–117): *Online Adaptive Fault Diagnosis With Test-Time Domain Adaptation*. ResearchGate verified; pending authors/DOI/full PDF.
- **`S015`** (Zhu, M. et al., 2024, GitHub `ZhuMengliang/DtCC_TTA_MFD`): *Cloud-Edge Test-Time Adaptation for Cross-Domain Online Machinery Fault Diagnosis via Customized Contrastive Learning* (submitted to *AEI* per repo). Pending publication status/DOI/full PDF.
