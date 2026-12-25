# Literature Search Strategy (V1.2 — R01-MMFD)

- **Review scope**: Multimodal industrial/mechanical fault diagnosis under unseen operating conditions using Domain Generalization (DG) and Test-Time Adaptation (TTA/CTTA), with explicit contrast against Source-Free Domain Adaptation (SFDA).
- **Time window**: `2020-01-01` to present (checked on `2026-12-24`).
- **Languages**: English (`LA=(English)` / `LANGUAGE(English)`).
- **Document types**: Peer-reviewed journal articles, conference papers, and arXiv preprints (tracked separately for sensitivity analysis).

---

## 1. Concept Blocks (Blocks A–E)

### Block A — Mechanical / Industrial Equipment & Fault Diagnosis Task
`("fault diagnosis" OR "fault detection" OR "anomaly detection" OR "condition monitoring" OR "defect diagnosis" OR "health monitoring") AND ("bearing" OR "gearbox" OR "gear" OR "rotor" OR "rotating machinery" OR "motor" OR "PMSM" OR "induction motor" OR "pump" OR "compressor" OR "turbine" OR "wind turbine" OR "tool" OR "actuator" OR "machinery" OR "mechanical")`

### Block B — Multimodal / Multi-Physical Sensing
`("multimodal" OR "multi-modal" OR "multi-sensor" OR "multisensor" OR "multi-source" OR "cross-modal" OR "sensor fusion" OR "information fusion" OR "acoustic-vibration" OR "vibration-acoustic" OR "vibro-acoustic" OR ("vibration" AND ("acoustic" OR "sound" OR "current" OR "voltage" OR "temperature" OR "thermal" OR "infrared" OR "pressure" OR "torque" OR "electrical" OR "gyroscope" OR "speed")))`

### Block C — Domain Generalization (DG)
`("domain generalization" OR "domain generalisation" OR "single domain generalization" OR "multi-source domain generalization" OR "unseen domain" OR "unseen operating condition" OR "unknown working condition" OR "out-of-distribution generalization" OR "OOD generalization")`

### Block D — Test-Time Adaptation (TTA / CTTA / TTT)
`("test-time adaptation" OR "test time adaptation" OR "continual test-time adaptation" OR "continuous test-time adaptation" OR "online test-time adaptation" OR "fully test-time adaptation" OR "test-time training" OR "test-time domain adaptation" OR "CTTA" OR "OTTA" OR "TTDA" OR "online adaptive fault diagnosis")`

### Block E — Source-Free Domain Adaptation (SFDA Contrast Block)
`("source-free domain adaptation" OR "source free domain adaptation" OR "SFDA" OR "source-free transfer" OR "source-data-free" OR "without source data")`

### Core Combination Logic
- **Track 1 (Core DG)**: `Block A AND Block B AND Block C`
- **Track 2 (Core TTA/CTTA)**: `Block A AND Block B AND Block D`
- **Track 3 (SFDA Contrast)**: `Block A AND Block B AND Block E`
- **Full Union (Recommended Single-Pass Export)**: `Block A AND Block B AND (Block C OR Block D OR Block E)`

---

## 2. Ready-to-Copy Expanded Queries (2020–Present)

### 2.1 Web of Science (Core Collection — Advanced Search, `TS=`)
```text
TS=(("fault diagnosis" OR "fault detection" OR "anomaly detection" OR "condition monitoring" OR "defect diagnosis" OR "health monitoring") AND ("bearing" OR "gearbox" OR "gear" OR "rotor" OR "rotating machinery" OR "motor" OR "PMSM" OR "induction motor" OR "pump" OR "compressor" OR "turbine" OR "wind turbine" OR "tool" OR "actuator" OR "machinery" OR "mechanical")) AND TS=(("multimodal" OR "multi-modal" OR "multi-sensor" OR "multisensor" OR "cross-modal" OR "sensor fusion" OR "information fusion" OR "acoustic-vibration" OR "vibro-acoustic") OR ("vibration" AND ("acoustic" OR "sound" OR "current" OR "voltage" OR "temperature" OR "thermal" OR "infrared" OR "pressure" OR "torque" OR "electrical" OR "gyroscope"))) AND TS=(("domain generalization" OR "domain generalisation" OR "single domain generalization" OR "unseen domain" OR "unseen operating condition" OR "unknown working condition" OR "out-of-distribution generalization") OR ("test-time adaptation" OR "test time adaptation" OR "continual test-time adaptation" OR "continuous test-time adaptation" OR "online test-time adaptation" OR "fully test-time adaptation" OR "test-time training" OR "test-time domain adaptation" OR "CTTA" OR "OTTA" OR "TTDA") OR ("source-free domain adaptation" OR "source free domain adaptation" OR "SFDA" OR "source-data-free" OR "without source data")) AND PY=(2020-2026) AND LA=(English) AND DT=(Article OR Proceedings Paper)
```

### 2.2 Scopus (Advanced Document Search — `TITLE-ABS-KEY`)
```text
TITLE-ABS-KEY(("fault diagnosis" OR "fault detection" OR "anomaly detection" OR "condition monitoring" OR "defect diagnosis" OR "health monitoring") AND ("bearing" OR "gearbox" OR "gear" OR "rotor" OR "rotating machinery" OR "motor" OR "PMSM" OR "induction motor" OR "pump" OR "compressor" OR "turbine" OR "wind turbine" OR "tool" OR "actuator" OR "machinery" OR "mechanical")) AND TITLE-ABS-KEY(("multimodal" OR "multi-modal" OR "multi-sensor" OR "multisensor" OR "cross-modal" OR "sensor fusion" OR "information fusion" OR "acoustic-vibration" OR "vibro-acoustic") OR ("vibration" AND ("acoustic" OR "sound" OR "current" OR "voltage" OR "temperature" OR "thermal" OR "infrared" OR "pressure" OR "torque" OR "electrical" OR "gyroscope"))) AND TITLE-ABS-KEY(("domain generalization" OR "domain generalisation" OR "single domain generalization" OR "unseen domain" OR "unseen operating condition" OR "unknown working condition" OR "out-of-distribution generalization") OR ("test-time adaptation" OR "test time adaptation" OR "continual test-time adaptation" OR "continuous test-time adaptation" OR "online test-time adaptation" OR "fully test-time adaptation" OR "test-time training" OR "test-time domain adaptation" OR "CTTA" OR "OTTA" OR "TTDA") OR ("source-free domain adaptation" OR "source free domain adaptation" OR "SFDA" OR "source-data-free" OR "without source data")) AND PUBYEAR > 2019 AND LANGUAGE(English) AND (DOCTYPE(ar) OR DOCTYPE(cp))
```

### 2.3 IEEE Xplore (Command Search — `All Metadata` / `Abstract` compatible)
> Note: IEEE Xplore caps total wildcard/clause nesting in some modes. If the combined query hits term limits, run Track 1 (DG), Track 2 (TTA/CTTA), and Track 3 (SFDA) separately and deduplicate by DOI.
```text
(("All Metadata":"fault diagnosis" OR "All Metadata":"fault detection" OR "All Metadata":"condition monitoring" OR "All Metadata":"anomaly detection") AND ("All Metadata":"bearing" OR "All Metadata":"gearbox" OR "All Metadata":"rotor" OR "All Metadata":"motor" OR "All Metadata":"PMSM" OR "All Metadata":"pump" OR "All Metadata":"compressor" OR "All Metadata":"turbine" OR "All Metadata":"rotating machinery" OR "All Metadata":"machinery")) AND ("All Metadata":"multimodal" OR "All Metadata":"multi-modal" OR "All Metadata":"multi-sensor" OR "All Metadata":"cross-modal" OR "All Metadata":"sensor fusion" OR "All Metadata":"acoustic-vibration" OR "All Metadata":"vibro-acoustic") AND ("All Metadata":"domain generalization" OR "All Metadata":"unseen operating condition" OR "All Metadata":"unknown working condition" OR "All Metadata":"test-time adaptation" OR "All Metadata":"continual test-time adaptation" OR "All Metadata":"test-time training" OR "All Metadata":"test-time domain adaptation" OR "All Metadata":"source-free domain adaptation" OR "All Metadata":"SFDA")
```
Filter in IEEE Xplore UI: **Year Range**: `2020–2026`; **Content Type**: `Journals`, `Conferences`, `Early Access Articles`.

### 2.4 arXiv (API / Advanced Search — `eess.SP`, `cs.LG`, `cs.AI`, `eess.SY`, `2020–2026`)
> Use arXiv Advanced Search (`all:` field) or API URL query with `submittedDate:[202001010000 TO 202612312359]`.

**arXiv Track A (DG + Multimodal Fault Diagnosis):**
```text
(all:"fault diagnosis" OR all:"fault detection" OR all:"condition monitoring" OR all:"anomaly detection") AND (all:"bearing" OR all:"gearbox" OR all:"rotor" OR all:"motor" OR all:"rotating machinery" OR all:"mechanical" OR all:"industrial") AND (all:"multimodal" OR all:"multi-modal" OR all:"multi-sensor" OR all:"cross-modal" OR all:"sensor fusion") AND (all:"domain generalization" OR all:"unseen operating condition" OR all:"out-of-distribution")
```

**arXiv Track B (TTA/CTTA/SFDA + Fault Diagnosis — broader without forcing multimodal in title/abstract to avoid missing `S003`-style papers):**
```text
(all:"fault diagnosis" OR all:"fault detection" OR all:"condition monitoring") AND (all:"bearing" OR all:"gearbox" OR all:"rotor" OR all:"motor" OR all:"rotating machinery" OR all:"mechanical") AND (all:"test-time adaptation" OR all:"continual test-time adaptation" OR all:"test-time training" OR all:"source-free domain adaptation" OR all:"SFDA")
```

---

## 3. Auxiliary Tracking Repositories (Snowballing Only — Not Formal Citations)
- `CHAOZHAO-1/DG-PHM`: PHM Domain Generalization paper tracker
- `CHAOZHAO-1/Awsome-Multi-modal-based-PHM`: Multimodal PHM paper tracker
- `donghao51/Awesome-Multimodal-Adaptation`: General-domain multimodal DA/TTA/DG list (companion to `REV-03`)
