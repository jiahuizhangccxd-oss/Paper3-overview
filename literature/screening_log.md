# Screening & Verification Log (R01-MMFD)

## 1. PRISMA Stage Summary (Running Count)
| Stage | Count | Notes |
| --- | --- | --- |
| Records identified (Databases) | Pending batch export | Run WoS / Scopus / IEEE Xplore / arXiv queries from `search_strategy.md` |
| Pilot & targeted candidate records audited | 15 (`REV-01`~`REV-04`, `S001`~`S011`) | Updated `2026-12-24` |
| Core & contrast studies entered into matrix | 11 (`S001`–`S011`) | `S001`–`S003` pilot rows + `S004`–`S011` new 2024–2026 candidates |
| Existing surveys tracked for Table 1 | 4 (`REV-01`~`REV-04`) | See `literature/review_comparison_table1.md` |

## 2. Verification Batch Log
| Batch Date | Source | Scope | Items | Status |
| --- | --- | --- | --- | --- |
| `2026-12-24` | Prior pilot audit (`c_d2b1af7d35fff567`) | Pilot 38-col matrix entries | `S001`, `S002`, `S003` | `S001` full-text HTML verified; `S002` full-text verified; `S003` partial HTML/meta verified |
| `2026-12-24` | Public web / publisher / arXiv / DBLP | Survey verification | `REV-01`~`REV-04` | Partial HTML/abstract/metadata verified; full PDF check still pending for table checkmarks |
| `2026-12-24` | Public web / arXiv HTML search | `S003` follow-up audit | `S003` (`arXiv:2605.22028v1`) | Confirmed 8-ch DAQ -> 6-dim raw signals -> `128x6144` batch tensor, `6144-1024-512-256-128` encoder, dual memory (`M_off`+`M_on`), 5 trials; physical identity of the 6 channels & exact split overlap still `Pending_FullText` |
| `2026-12-24` | Public web / Crossref / DBLP / SKKU Pure | 2024–2026 candidate expansion | `S004`–`S011` | Entered into `tables/literature_matrix.csv` & `references/references.bib` as `Pending_FullText` / `Verified_Abstract_Meta` |

## 3. Candidate Tracking Notes (`S004`–`S011`)
- **`S004`** (Zhang & Zhao, 2026, *Meas. Sci. Technol.* 37(21):216206, DOI `10.1088/1361-6501/ae6de4`): Verified title, authors, dates, DOI, abstract (acoustic+vibration spectral fusion, dual-branch cross-attention, hyperbolic prototype triplet loss, conditional domain adversarial). Pending full PDF for split protocol, seeds, class-wise recall.
- **`S005`** (Wan et al., 2026, *Adv. Eng. Inform.* 76:104939): Verified title, authors, journal/article number, abstract (evidential deep learning multi-modal DG for PMSM, credibility-based adaptive fusion). Pending full PDF for exact signal modalities & DOI verification.
- **`S006`** (Wu et al., 2025, *EAAI*, DBLP `journals/eaai/WuXXHQPL25`): Verified title, authors, venue, vibration+acoustic DG focus. Pending full PDF/DOI for protocol & results.
- **`S007`** (Yoon et al., 2026, SKKU Pure): Verified title, authors, abstract (Bio-SFDA: physics-guided multimodal 1D<->2D vibration-spectrogram SFDA for bearing fault diagnosis). Pending journal/DOI & full PDF.
- **`S008`** (Bing et al., 2026, *IEEE TIE*): Verified title, authors, venue (PMSM ITSC multimodal DG). Pending DOI & full PDF.
- **`S009`** (Tian et al., 2026, *Neural Networks* 194:108192, DBLP `journals/nn/TianYKGL26`): Verified title, authors, venue (continual test-time domain adaptation for online machinery fault diagnosis, open access). Pending full PDF to confirm unimodal vs multimodal input.
- **`S010`** (Tian et al., 2025, *KBS* 331:114831, DBLP `journals/kbs/TianYKL25`): Verified title, authors, venue (evidential deep learning TTA for online machinery fault diagnosis). Pending full PDF.
- **`S011`** (Shi et al., 2026, *KBS*, Sep 2026): Verified title, authors, venue (subspace collaborative continual TTA in non-stationary data streams). Pending DOI & full PDF.
