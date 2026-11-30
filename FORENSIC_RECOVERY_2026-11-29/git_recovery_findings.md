# Git recovery findings

**Investigation date:** 2026-11-29 (session-authoritative UTC date). The sandbox clock returned 2026-11-30T02:27Z; that discrepancy is preserved, not silently reconciled. Repository: `/home/user/New-`; branch: `arena/c2c6fc2d-new`; HEAD: `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.

**Preservation:** New report/evidence files only, in this separate directory. No original source/project files altered; no extraction, ledger regeneration, proof generation, archive application, checkout, fetch, reset, cleanup, commit, or push. Historical conversation claims are not recovered artifacts.

## Local repository

- Current branch `arena/c2c6fc2d-new`; HEAD `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.
- Local main, current branch, and origin/main point to the same source-only commit. Clone is **shallow** at HEAD. Local log is therefore not the complete remote history.
- HEAD index/tree contains only the source PDF and JPG. No staged modifications, tracked deletions, ignored project artifacts, extra worktrees, submodules, stashes, or tags were found.
- Before report creation, the sole untracked project file was the later continuation-blocker report. Investigation files now add a separate untracked directory; they are not recovery discoveries.
- Reflogs expose no older reconstruction checkpoint. No Git object alternates were found in the earlier read-only metadata inspection.

## Unreachable object

`git fsck --full --no-reflogs --unreachable` found blob `c2c7a8600390dd649e51a0dd81eb86422318f3c4`, 4,365 bytes. Its bytes equal the existing continuation report. The report's SHA-256 is `8c640eef4943000c21f36733a07a93c19146cddb4f8bfb11d4ecafc0fcfd7940`. It does not contain the missing dataset, ledger, assets, proofs, or scripts. It must not be counted as historical reconstruction recovery.

## History beyond the shallow boundary

Read-only GitHub API inspection found exactly two commits. Both full recursive trees were returned with `truncated=false`:

| Commit | UTC commit date | Tree contents |
|---|---|---|
| `1d7289b30f7561c4da1742ebff3d8a28d70e7ddc` | 2026-11-29 15:56:40 | Source PDF only; root commit |
| `1e1edf13eb43f6399ba5b2f1eaac302551333da6` | 2026-11-29 16:08:57 | Same PDF plus source JPG; parent is the root commit |

All advertised branch/tag/PR refs were checked. Remote main is the only branch; no tags or PR refs were advertised. The active Arena branch is local, not an advertised remote recovery source. No fetch or checkout was needed.

## Conclusion and evidence

No original reconstruction content found in accessible local Git objects, reflogs/index, or complete currently exposed remote history. Prior untracked files would not necessarily appear in Git; this cannot establish their fate outside this checkout.

Evidence: `evidence/git_local.txt`, `evidence/git_remote.txt`, `evidence/commits.json`, `evidence/head_tree.json`, `evidence/root_tree.json`, `evidence/patch_blob_comparison.json`.
