# Artifact, archive, and backup recovery findings

**Investigation date:** 2026-11-29 (session-authoritative UTC date). The sandbox clock returned 2026-11-30T02:27Z; that discrepancy is preserved, not silently reconciled. Repository: `/home/user/New-`; branch: `arena/c2c6fc2d-new`; HEAD: `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.

**Preservation:** New report/evidence files only, in this separate directory. No original source/project files altered; no extraction, ledger regeneration, proof generation, archive application, checkout, fetch, reset, cleanup, commit, or push. Historical conversation claims are not recovered artifacts.

## Candidate search

Searched accessible work/home/temp/mount directories for project names, output extensions, hidden paths, `.zip`, `.tar`, `.tgz`, `.tar.gz`, `.tar.xz`, `.tar.bz2`, `.tar.zst`, `.7z`, `.bak`, and `.backup`. No archive/backup candidates were found. No archive extraction was therefore performed. No DOCX or generated proof PDF was found; the sole PDF is the original source.

## Platform exports: validated false lead

| File | Bytes | SHA-256 |
|---|---:|---|
| `coding.patch` | 4,759 | `e51a7d4c06579e5e55fa1cd49353121d19c3fd5bf40522e0f9c5f9cecba003ac` |
| `coding.diff` | 4,759 | Same as coding.patch |
| `coding-numstat.txt` | 83 | `b207aa8682d4338bdacde8ffb7600a28648730f30d008bc09ee19a5100634003` |

Both patches add exactly one file: `CBSE_CHEMISTRY_RECONSTRUCTION/06_PROJECT_LOGS/continuation_recovery_report.md`, 64 added lines. The added patch body was compared in memory and equals the existing 4,365-byte report byte-for-byte. The unreachable Git blob equals it too. These are duplicate representations of **one later report**, not three independent backups of original work.

Small patch exports were preserved as evidence copies in `evidence/` with exclusive creation. They were not applied, and no project file was overwritten.

## Other backup channels

GitHub releases, issue attachment leads, PRs, Actions runs, and Actions artifacts were checked; all returned empty for this repository. Cloud and platform-private backups remain unsearched due to access/tool limitations; see environment and remote reports. No external bucket, unrelated repository, or personal drive was guessed or searched.

## Result

Original reconstruction artifacts recovered from backup: **none in the accessible search scope**. Existing source originals are intact, but that is not recovery of extraction work.

Evidence: `evidence/workspace_scan.json`, `evidence/patch_blob_comparison.json`, preserved patch files, `evidence/releases.json`, `evidence/actions_artifacts.json`, `evidence/issues.json`.
