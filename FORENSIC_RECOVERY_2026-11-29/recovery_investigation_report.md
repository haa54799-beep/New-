# Forensic project recovery investigation

**Investigation date:** 2026-11-29 (session-authoritative UTC date). The sandbox clock returned 2026-11-30T02:27Z; that discrepancy is preserved, not silently reconciled. Repository: `/home/user/New-`; branch: `arena/c2c6fc2d-new`; HEAD: `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.

**Preservation:** New report/evidence files only, in this separate directory. No original source/project files altered; no extraction, ledger regeneration, proof generation, archive application, checkout, fetch, reset, cleanup, commit, or push. Historical conversation claims are not recovered artifacts.

## Executive determination

**No original Chemistry reconstruction artifacts were recovered in the accessible search scope.** The original PDF and design JPG are intact and hash-matched. The project-named directory contains only a later continuation-blocker report. The dangling Git blob and platform patch exports are exact representations of that same later report, not the earlier extraction.

**Outcome C:** source-based reconstruction is technically possible from the intact sources but requires explicit authorization. It has not begun. Complete recovery (A) and partial recovery of original reconstruction work (B) are not supported by current evidence. Permanent loss is **not** established: Google Drive and platform-private prior snapshots remain outside the completed search.

## Scope, preservation, and environment

This investigation examined the current checkout, hidden files, accessible work/home/temp/mount paths, relevant open-file handles, Git refs/index/reflogs/unreachable objects, platform patch exports, full exposed configured-remote history, and GitHub artifact channels. New reports/evidence were created only after explicitly establishing `FORENSIC_RECOVERY_2026-11-29/` as a separate nonexisting destination. No source, existing report, or project artifact was overwritten. No extraction, project rebuild, verification record generation, commit/push, fetch/checkout/reset, cleanup, or history rewrite was performed.

Session date is 2026-11-29 UTC. The host clock returned 2026-11-30T02:27Z; see environment report for this documented discrepancy. Repository `/home/user/New-` is a shallow checkout on `arena/c2c6fc2d-new`, HEAD `1e1edf13eb43f6399ba5b2f1eaac302551333da6`. Linux, UID 1001, Python 3.11.2. No earlier environment or project backup volume was mounted at searched paths.

## Locations and inventory

Searched `/home/user`, `/home/node`, `/tmp`, `/var/tmp`, `/mnt`, `/media`, `/code`, `/srv`; checked missing conventional workspace/output locations and inspected `/opt` metadata. The only pre-investigation non-Git repository files are the 9,856,765-byte source PDF, 4,174,982-byte reference JPG, and 4,365-byte later report. No relevant archives, extracted records, ledgers, scripts, crops/assets, audits, checkpoints, checksum manifest, DOCX, or generated PDF were located. Four chrony-private directories and many process FD directories were inaccessible; these limits were not bypassed.

## Git and remote findings

Local Git exposes source-only HEAD, no reconstruction commit/stash/tag/extra worktree/submodule, and one unreachable blob. Blob `c2c7a8600390dd649e51a0dd81eb86422318f3c4` equals the later continuation report. Both platform patches add only that report and are byte-identical to each other.

Read-only configured remote inspection at `https://github.com/haa54799-beep/New-.git` overcame the local shallow-history limitation. Main is the only advertised branch. Its complete parent chain has exactly two commits: root `1d7289b30f7561c4da1742ebff3d8a28d70e7ddc` (PDF only) and HEAD (PDF + JPG). Both recursive trees are non-truncated and contain no project outputs. No tags, PRs/PR refs, releases/assets, issues/attachment leads, Actions runs, or Actions artifacts were found. The current Arena branch is not advertised remotely. API access succeeded; no repository authentication blocker occurred.

## Source integrity

| Source | Current SHA-256 | Historical comparison |
|---|---|---|
| `25_Chemistry (1).pdf` | `74fcbac655b4f6d6d259f9a215d2e02d5235e4738c52d7664091b7165d00f400` | Matches earlier reported hash and local tracked bytes |
| Reference JPG | `d4651877e098335bcf40def54946b85f6b0fbca37d1a90a4778b86aa9a2a2e5e` | Matches earlier reported hash and local tracked bytes |

Git blob identities also match remote historical trees. No recovered original extraction manifest exists; source hash agreement does not validate extraction content. No PDF extraction or page-count recheck was performed.

## Validation and recovery matrix

The full Artifact | Expected | Found | Validated | Status matrix is in [recovery_status_matrix.md](recovery_status_matrix.md). Summary:

| Artifact group | Found and validated now | Status |
|---|---|---|
| Two original sources | Identity-validated, already present | FULLY RECOVERED (source availability only) |
| Original extraction, structure, assets, scripts, checkpoint | None | MISSING within searched scope |
| Original ledger, audit, queue, checksums | None | MISSING within searched scope |
| Working DOCX/generated PDF and older proofs | None | MISSING within searched scope |
| Six historically verified questions / one verified diagram | No original supporting evidence | UNVERIFIABLE |
| Cloud / platform-private copy | Search not available/completed | UNVERIFIABLE |
| Later absence report | Present; blob/patch byte equality proven | FULLY RECOVERED (incident note only) |

No original reconstruction material qualifies as PARTIALLY RECOVERED, RECOVERED FROM HISTORY, or RECOVERED FROM BACKUP. The reported 264 parents, six verified, 258 pending, 187 pages, and eight papers remain historical claims, not reloaded project state. No current Verified status is substantiated by recovered provenance. Newly verified questions: **0**. No assertion is made that historical review itself was incorrect.

The conversation's 35 → 34 → 36-page chronology identifies only a latest *reported* 36-page candidate. No proof bytes or checksum manifest were found; neither actual page count nor version authority can be validated.

## Unsearched scope and remaining opportunities

Google Docs is enabled but has no filename-discovery tool; no known project document ID was available. Google Drive returned disabled: the user must turn it on before a targeted cloud search. No cloud existence/absence claim is made. No tool exposes Arena historical snapshot/download history or prior containers, and no such filesystem is mounted. A platform-provided prior artifact export or user-held archive remains a possible recovery source. These limitations prevent any claim of exhaustive global search or permanent destruction.

## Recommendation and stop boundary

Preserve any subsequently supplied original bundle untouched and back it up separately before validating a working copy. Prefer targeted cloud/platform restoration over redoing prior work. If those channels fail or are declined, obtain explicit authorization before source-based reconstruction. Do not recreate the 6/258 ledger from memory or silently call new work a continuation of recovered state.

**STOP: await explicit authorization. No extraction or project modification follows this report.**

## Report package

1. [workspace_recovery_findings.md](workspace_recovery_findings.md)
2. [git_recovery_findings.md](git_recovery_findings.md)
3. [workspace_environment_findings.md](workspace_environment_findings.md)
4. [artifact_recovery_findings.md](artifact_recovery_findings.md)
5. [remote_recovery_findings.md](remote_recovery_findings.md)
6. [source_integrity_report.md](source_integrity_report.md)
7. [recovered_project_validation.md](recovered_project_validation.md)
8. [recovery_status_matrix.md](recovery_status_matrix.md)
9. [recovery_recommendation.md](recovery_recommendation.md)
10. This main investigation report.

Supporting raw command/API outputs, scans, patch comparisons/copies, source hashes, connector-scope note, preservation checks, and a package SHA-256 manifest are in `evidence/`. Discovery outputs were captured after destination establishment; scans exclude the new report directory. The manifest validates package identity, not historical truth or extraction fidelity.
