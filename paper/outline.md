# R01-MMFD Survey Outline (V1.2)

- **Working Title**: Multimodal Mechanical Fault Diagnosis under Unseen Operating Conditions: A Critical Survey of Domain Generalization, Test-Time Adaptation, and Protocol Reliability
- **Version**: V1.2 (synced to GitHub `main` on `2026-12-24`)

## Planned Core Figures (4)
1. **Fig. 1** (Ch. 1): PRISMA literature search & screening flowchart.
2. **Fig. 2** (Ch. 2): Data-access & update-timing taxonomy diagram (DA / SFDA / DG / TTT / TTA / CTTA / DG+TTA).
3. **Fig. 3** (Ch. 3–5): Modality heterogeneity & adaptation intervention point overview architecture.
4. **Fig. 4** (Ch. 7): Distribution of included studies by year, equipment, modality pairs, and protocol quality risk (`Low`/`Medium`/`High`).

## Chapter Outline
1. **Introduction & Positioning** — Motivation, scope, **Table 1 (`literature/review_comparison_table1.md`)**, 5 research questions (`analysis/research_gaps.md`), Fig. 1.
2. **Problem Formulation & Naming-Confusion Taxonomy** — Formal definitions of DA/SFDA/DG/TTT/TTA/CTTA, **naming-confusion audit cases** (e.g. `S002` offline SFDA labeled as TTT; `S003` replay-guided TTA retaining `M_off`), Fig. 2.
3. **Modality Heterogeneity & Failure Modes** — Signal-level degradation vs. intrinsic modality–fault affinity; pseudo-multimodal screening rule (`S002` dual-axis X/Y vibration, `S007` 1D↔2D single-physics spectrogram).
4. **Multimodal Domain Generalization (DG)** — Adversarial, causal, evidential (`S005`), hyperbolic prototype (`S004`), and physics-informed mechanisms.
5. **Test-Time Adaptation & Continual Adaptation (Tiered Synthesis)** — Stratified analysis addressing the sparse strict `Tier1_Core` CTTA pool: (a) multimodal anomaly detection CTTA (`S001`), (b) multimodal SFDA (`S007`), (c) replay-guided DG+TTA (`S003`), and (d) unimodal mechanical CTTA mechanism benchmarks (`S009`–`S011`).
6. **Class-Level Reliability & Degradation Auditing** — Aggregate metric masking vs. per-class recall shift $\Delta R_c = R_c^{\text{adapt}} - R_c^{\text{frozen}}$; imbalance vs. shift degradation.
7. **Benchmark Datasets, DG×TTA 2×2 Framework & Future Directions** — KAIST/AMPERE/IMAD-DS benchmarking, protocol comparability & leakage risks (`Window_Random` vs. `Machine_Entity`), foundation model & physics-informed positioning, minimum reproducible reporting checklist, Fig. 4.
8. **Conclusion**

## Version History
- **V1.0** (`2026-12-18`): Initial outline and 30-column empty matrix.
- **V1.1** (`2026-12-23`): Added Block E (SFDA), 37-column matrix, RQ5, and `REV-01`~`REV-04` tracking.
- **V1.2** (`2026-12-24`): Added 4 core figures, `protocol_quality_risk` (38 cols), Ch. 2 naming-confusion cases, Ch. 5 tiered synthesis, expanded database queries, Table 1 draft, `S001`–`S003` pilot entries + `S004`–`S011` candidates.
