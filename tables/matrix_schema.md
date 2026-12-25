# Literature Matrix Schema (38 Columns — V1.2)

This schema governs `tables/literature_matrix.csv`. Every unverified or unavailable field must be marked `Pending` or `NR` (Not Reported) — never guessed.

| # | Column Name | Allowed Values / Format | Description |
| --- | --- | --- | --- |
| 1 | `study_id` | `S001`, `S002`, ... | Unique study identifier matching `references/references.bib` notes |
| 2 | `tier` | `Tier1_Core`, `Tier2_Unimodal_FD`, `Tier3_DA_SFDA`, `Tier4_General_MM`, `Pending_FullText` | Evidence tier in the synthesis |
| 3 | `authors` | Free text | Author list |
| 4 | `year` | `YYYY` | Publication/preprint year |
| 5 | `title` | Verbatim title | Paper title |
| 6 | `venue` | Journal/conference/arXiv | Publication venue |
| 7 | `doi_or_arxiv` | DOI or `arXiv:XXXX.XXXXX` | Primary persistent identifier |
| 8 | `verification_status` | `Verified_FullText`, `Verified_PartialHTML`, `Verified_Abstract_Meta`, `Pending_FullText` | Current audit depth |
| 9 | `equipment_type` | e.g., Bearing, Gearbox, PMSM, Induction Motor | Mechanical asset |
| 10 | `fault_task` | `Detection`, `MultiClass_Diagnosis`, `RUL`, `Pending` | Downstream task |
| 11 | `fault_classes_count` | Integer or `Binary` / `Pending` | Number of target classes |
| 12 | `dataset_names` | Semicolon-separated names | Benchmarks used |
| 13 | `modalities_raw` | Explicit sensor/signal names | Physical modalities actually fed into model |
| 14 | `is_true_multiphysical` | `Yes`, `No_MultiChannel_SamePhysics`, `No_Unimodal`, `Pending` | Filters out "pseudo-multimodal" papers |
| 15 | `modality_count` | Integer or `Pending` | Number of distinct physical modalities |
| 16 | `sampling_sync_protocol` | Free text / `NR` / `Pending` | Sampling rate & synchronization handling |
| 17 | `shift_type` | Free text (e.g., load, speed, noise, cross-machine) | Domain shift evaluated |
| 18 | `adaptation_paradigm` | `DG`, `DA`, `SFDA`, `TTT`, `TTA`, `CTTA`, `DG+TTA`, `Pending` | Actual technical paradigm verified |
| 19 | `claimed_paradigm` | Free text | Paradigm claimed by authors (to flag naming confusion) |
| 20 | `source_training_type` | `ERM`, `DG_Adversarial`, `DG_Causal`, `DG_Evidential`, `DG_Physics`, `Pending` | Supports DG x TTA 2x2 matrix |
| 21 | `target_access_mode` | `Offline_Full`, `Online_Stream`, `Online_Batch`, `Zero_Target`, `Pending` | Target data availability at adaptation time |
| 22 | `prediction_timing` | `Predict_then_Adapt`, `Adapt_then_Predict`, `Offline_Iterative`, `Not_Applicable`, `Pending` | Whether prediction uses pre-update state |
| 23 | `target_label_use` | `None`, `Validation_Hyperparam_Leakage`, `FewShot`, `Pending` | Any target label leakage |
| 24 | `split_unit` | `Machine_Entity`, `Run_Recording`, `Window_Random`, `Condition_LeaveOneOut`, `Pending` | Data splitting granularity |
| 25 | `source_replay_buffer` | `No_SourceFree`, `Yes_Replay`, `Not_Applicable`, `Pending` | Whether source data is retained/replayed |
| 26 | `adaptation_target_module` | Free text / `NR` / `Pending` | Parameters/thresholds updated at test time |
| 27 | `modality_discrepancy_mechanism` | Free text / `NR` / `Pending` | How modality heterogeneity/conflict is handled |
| 28 | `target_stream_class_dist` | Free text / `NR` / `Pending` | Class balance or temporal order in target stream |
| 29 | `reliability_trigger_and_fallback` | Free text / `NR` / `Pending` | Gating, entropy/uncertainty filter, fallback rule |
| 30 | `inference_overhead_reported` | Free text / `NR` / `Pending` | Latency/memory/FLOPs |
| 31 | `classwise_result_reported` | `Yes`, `Partial`, `No`, `Pending` | Per-class metrics reported |
| 32 | `delta_r_c_computable` | `Yes`, `Partial`, `No`, `Pending` | Whether $\Delta R_c = R_c^{\text{adapt}} - R_c^{\text{frozen}}$ is computable |
| 33 | `seeds_or_trials` | e.g., `5 trials`, `seed=42`, `NR`, `Pending` | Statistical reliability |
| 34 | `headline_metric_summary` | Verbatim figures only | Reported main metric |
| 35 | `internal_consistency_notes` | Free text | Any discrepancies between abstract/text/tables |
| 36 | `protocol_quality_risk` | `Low`, `Medium`, `High`, `Pending` | Methodological / leakage risk rating |
| 37 | `limitations_and_gaps` | Free text | Key limitations relevant to R01-MMFD |
| 38 | `source_url` | Full verified URL | Traceable public link |
