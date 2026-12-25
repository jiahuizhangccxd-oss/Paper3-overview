# Research Questions & Falsifiable Gaps (R01-MMFD, V1.2)

1. **RQ1 (Modality Heterogeneity)**: Under unseen operating conditions, does cross-modal fusion consistently outperform the strongest single physical modality, or does modality-specific degradation invert rankings across fault classes?
2. **RQ2 (DG Mechanism Transferability)**: Which DG mechanisms (adversarial, causal, evidential, geometric/hyperbolic, physics-informed) best preserve cross-modal complementarity without suppressing modality-unique fault cues?
3. **RQ3 (DG × TTA Interaction)**: Does combining offline DG source training with online TTA/CTTA yield additive gains in a controlled 2×2 design (`ERM/DG × Frozen/TTA`), or do replay/pseudo-label biases induce negative transfer?
4. **RQ4 (Class-Level Reliability $\Delta R_c$)**: Do aggregate accuracy/F1 metrics mask class-level degradation measured by $\Delta R_c = R_c^{\text{adapt}} - R_c^{\text{frozen}}$ (e.g., minority or hard fault classes collapsing under adaptation)?
5. **RQ5 (Protocol Comparability & Leakage Risk)**: How prevalent are evaluation confounders (random window splits, validation-set target tuning, hidden source replay, pseudo-multimodal labeling, and abstract–table metric mismatches) across 2020–2026 mechanical DG/TTA literature, and how do findings change when restricted to `Low`-risk protocols?
