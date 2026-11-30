# Workspace recovery findings

**Investigation date:** 2026-11-29 (session-authoritative UTC date). The sandbox clock returned 2026-11-30T02:27Z; that discrepancy is preserved, not silently reconciled. Repository: `/home/user/New-`; branch: `arena/c2c6fc2d-new`; HEAD: `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.

**Preservation:** New report/evidence files only, in this separate directory. No original source/project files altered; no extraction, ledger regeneration, proof generation, archive application, checkout, fetch, reset, cleanup, commit, or push. Historical conversation claims are not recovered artifacts.

## Search method and boundaries

Recursively enumerated all visible and hidden file entries under `/home/user`, `/home/node`, `/tmp`, `/var/tmp`, `/mnt`, `/media`, `/code`, and `/srv`, without following symlinks. The repository has no symlinks. Exact expected basenames and case-insensitive partial names were checked: CBSE, Chemistry, question bank, extracted questions, question structure, ledger, audit, inventory, project state, extraction manifest, checkpoint, proof, deliverable, diagram, and recovery. Candidate extensions included DOCX, PDF, CSV, SVG, PNG/JPG, JSON, Markdown/logs, patches, archives, and backup suffixes. Relevant project text and platform patches were content-searched for project name, record count, extraction basename, and question-ID examples. Credential contents and unrelated user documents were not inspected.

The final filename scan examined 38 file entries under `/home/user`, three under `/home/node`, and three under `/tmp`; the remaining roots had no accessible files. Counts include Git and shell metadata, not only candidate deliverables. The newly created investigation directory was excluded to avoid self-matches.

## Physical inventory

| Path | Bytes | Interpretation |
|---|---:|---|
| `25_Chemistry (1).pdf` | 9,856,765 | Original content source, not an output proof |
| `1GUYd-CYM1vPQN71SUa4X2sPvKN9GpCkd4uGqpoqLl4.jpg` | 4,174,982 | Original design-reference photo |
| `CBSE_CHEMISTRY_RECONSTRUCTION/06_PROJECT_LOGS/continuation_recovery_report.md` | 4,365 | Later report documenting absence; not original work |
| `/tmp/arena-workspace/coding.patch` | 4,759 | Patch containing only that later report |
| `/tmp/arena-workspace/coding.diff` | 4,759 | Byte-identical patch copy |
| `/tmp/arena-workspace/coding-numstat.txt` | 83 | Single-file addition summary |

The original project directory currently contains only the later report. No extraction JSON, structured records, verification CSV, assets/crops, build scripts, DOCX, generated PDF, prior checksum manifest, checkpoint, or environment was found. Name matches inside the later report/patches are descriptions, not embedded recovered data.

## Limits and evidence

Four root-owned chrony service-private directories in `/tmp` and `/var/tmp` were inaccessible. No privilege escalation or filesystem-wide unrelated-data search was attempted. Accessible absence is not proof of global or permanent loss.

Evidence: `evidence/workspace_scan.json`, `evidence/environment.txt`, `evidence/patch_blob_comparison.json`; see environment and artifact reports for external limitations.
