# Screening & Verification Log (R01-MMFD)

## 1. PRISMA Stage Summary (Running Count)
| Stage | Count | Notes |
| --- | --- | --- |
| Records identified (Databases) | Pending batch export | Run WoS / Scopus / IEEE Xplore / arXiv queries from `search_strategy.md` |
| Pilot & targeted candidate records audited | 19 (`REV-01`~`REV-04`, `S001`~`S015`) | Updated `2026-12-25` (Round 3 full-text audit) |
| Core & contrast studies entered into matrix | 15 (`S001`–`S015`) | `S001`, `S002`, `S003`, `S012` full-text/HTML verified |
| Existing surveys verified for Table 1 | 4 (`REV-01`~`REV-04`) | `REV-02`, `REV-03`, `REV-04` full-text verified; `REV-01` partial HTML verified |
| Paywalled / no-public-OA items needing campus access | 2 (`S005`, `S013`) + `REV-01` full PDF | Listed explicitly below |

## 2. Verification Batch Log
| Batch Date | Source | Scope | Items | Status |
| --- | --- | --- | --- | --- |
| `2026-12-24` | Prior pilot audit | Pilot 38-col matrix | `S001`, `S002`, `S003` | `S001` partial HTML, `S002` full-text, `S003` partial HTML |
| `2026-12-24` | Public web / Crossref / DBLP (Rounds 1–2) | Survey & DOI backfill + `S004`–`S015` | `REV-01`~`REV-04`, `S003`–`S015` | Backfilled DOIs for `S005`, `S006`, `S009`, `S010`, `S011`; added `S012`–`S015` |
| `2026-12-25` | Direct full-text fetch in sandbox (Round 3) | Full-text PDF/HTML audit | `REV-02` (20p OA PDF), `REV-03` (166k HTML), `REV-04` (323k HTML), `S003` (180k HTML), `S012` (128k HTML), `REV-01` (47k HTML) | **Completed**: eliminated verified `?` cells in Table 1; extracted `S003` full 8-ch sensor list + Table I + `KC`/`UC` split + `M_off` init; extracted `S012` 10 datasets + `99.40%` acc / `99.16%` macro-F1 + `per-class` analysis |

## 3. Paywalled / Restricted Full-Text List (Need User / Campus Network)
- **`S005`** (`10.1016/j.aei.2026.104939`, *Adv. Eng. Inform.* 76:104939; SSRN preprint `10.2139/ssrn.6264500` verified on ORCID `0000-0003-0914-6746`): No open-access arXiv PDF/HTML found; behind Elsevier/SSRN access gate.
- **`S013`** (`10.1016/j.jii.2026.101237`, *J. Ind. Inf. Integr.* 101237): No open-access arXiv/institutional PDF found; behind Elsevier paywall.
- **`REV-01`** (`10.1109/JAS.2025.125120`, pp. 1963–1984): Landing/partial HTML (`47,434` chars) verified; full `2,637 KB` PDF on `ieee-jas.net` still recommended for final verification of `?` cells in Table 1.
- Pending full PDFs from earlier candidate pool: `S004` (`10.1088/1361-6501/ae6de4`), `S006` (`10.1016/j.engappai.2024.109550`), `S007` (SKKU Pure), `S008` (*IEEE TIE*), `S009` (`10.1016/j.neunet.2025.108192`, OA), `S010` (`10.1016/j.knosys.2025.114831`), `S011` (`10.1016/j.knosys.2026.117146`), `S014` (*IEEE TII*), `S015` (GitHub repo).
