# Recovery status matrix

**Investigation date:** 2026-11-29 (session-authoritative UTC date). The sandbox clock returned 2026-11-30T02:27Z; that discrepancy is preserved, not silently reconciled. Repository: `/home/user/New-`; branch: `arena/c2c6fc2d-new`; HEAD: `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.

**Preservation:** New report/evidence files only, in this separate directory. No original source/project files altered; no extraction, ledger regeneration, proof generation, archive application, checkout, fetch, reset, cleanup, commit, or push. Historical conversation claims are not recovered artifacts.

Status meanings: **FULLY RECOVERED** = physical expected artifact present and validated for the stated scope; **PARTIALLY RECOVERED** = only part of that artifact located; **RECOVERED FROM HISTORY** / **RECOVERED FROM BACKUP** = located there and validated, with provenance; **MISSING** = not found in searched accessible scope; **UNVERIFIABLE** = existence/status claim cannot be established with current evidence. MISSING does not mean permanently destroyed.

Source rows use FULLY RECOVERED to mean available and identity-validated originals; they were already present, not newly restored. There is **no original reconstruction artifact recovered from history or backup**.

| Artifact | Expected | Found | Validated | Status |
|---|---|---|---|---|
| Original source PDF | Original source bytes | Yes, original path | SHA-256, size, equality to tracked blob | FULLY RECOVERED |
| Original design JPG | Original reference bytes | Yes, original path | SHA-256, size, equality to tracked blob | FULLY RECOVERED |
| Original reconstruction directory contents | Full prior working project | Only later absence report | Not original contents | MISSING |
| `01_EXTRACTION/extracted_questions.json` | 264 parents and provenance | No | Not possible | MISSING |
| Raw extraction/corrections | Original OCR and correction trail | No | Not possible | MISSING |
| `02_QUESTION_STRUCTURE/` | Stable IDs, page/section/part/OR mapping | No | Not possible | MISSING |
| `03_ASSETS/` | Diagrams, tables, crops and links | No | Not possible | MISSING |
| `05_QUALITY_CONTROL/question_verification_ledger.csv` | Original 6 verified / 258 pending rows | No | No rows loaded | MISSING |
| Historical six Verified statuses | Actual source-review evidence | Summary claim only | Not substantiated now | UNVERIFIABLE |
| Historical one verified diagram | Asset and review evidence | Summary claim only | Not substantiated now | UNVERIFIABLE |
| Quality audit, stats, unresolved queue | Prior state and findings | No | Not possible | MISSING |
| `06_PROJECT_LOGS/checkpoint_log.md` | Last valid checkpoint | No | Not possible | MISSING |
| `deliverable_checksums.sha256` | Prior proof/version hashes | No | Not possible | MISSING |
| Prior scripts and environment | Extract/build/validate pipeline | No | Not possible | MISSING |
| Latest working DOCX | Editable question-bank proof | No | Not possible | MISSING |
| Latest working PDF | Latest reported 36-page candidate | No | Page count/hash/authority untestable | MISSING |
| Earlier 35-/34-page proof versions | Version reconciliation evidence | No | Historical chronology only | MISSING |
| Original project archive/backup | Complete recoverable bundle | None in accessible scope | Not possible | MISSING |
| Cloud/platform-private copy | Possible recovery source, not known to exist | Not searched/access unavailable | No existence finding | UNVERIFIABLE |
| Later continuation report | Incident note, NOT original project | Yes, 4,365 bytes | Blob/patch/working bytes match | FULLY RECOVERED |

No row is classified PARTIALLY RECOVERED, RECOVERED FROM HISTORY, or RECOVERED FROM BACKUP merely because duplicate copies of the later absence report exist. The source and incident-note rows must not be aggregated into a reconstruction completion percentage.
