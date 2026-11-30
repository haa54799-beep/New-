# Remote recovery findings

**Investigation date:** 2026-11-29 (session-authoritative UTC date). The sandbox clock returned 2026-11-30T02:27Z; that discrepancy is preserved, not silently reconciled. Repository: `/home/user/New-`; branch: `arena/c2c6fc2d-new`; HEAD: `1e1edf13eb43f6399ba5b2f1eaac302551333da6`.

**Preservation:** New report/evidence files only, in this separate directory. No original source/project files altered; no extraction, ledger regeneration, proof generation, archive application, checkout, fetch, reset, cleanup, commit, or push. Historical conversation claims are not recovered artifacts.

## Authorized remote and method

Configured origin: `https://github.com/haa54799-beep/New-.git`. Repository metadata identifies public repository `haa54799-beep/New-`, default branch main. Git and GitHub API access succeeded; the earlier current-branch-specific 404 is not repository authentication failure. Only read-only `git ls-remote` and `gh api` queries were used. No remote modifications were made.

## Refs and full exposed history

| Scope | Observed result |
|---|---|
| Branches | main only, at `1e1edf13eb43f6399ba5b2f1eaac302551333da6` |
| Tags | None |
| Advertised `refs/pull/*` | None |
| PR API, all states | Empty |
| Commits reachable from default main | Two; complete parent chain reaches root |
| Root tree `276a04f7d521fa92b1df4c18989396882975668c` | PDF only; not truncated |
| HEAD tree `61e977dfb3fb9c8cc1c5fff251c7e1a6fde8cf7a` | PDF and JPG only; not truncated |
| Releases and assets | Empty |
| Actions workflow runs | total_count 0 |
| Actions saved artifacts | total_count 0 |
| Issues, all states | Empty; no attachment leads |

Branches/tags/commits/PRs/releases/issues were queried with pagination in the discovery phase; saved evidence responses also contain all results because each collection is under the 100-item page limit. Actions totals are zero. The source PDF has the same Git blob in both commits; the JPG first appears at HEAD.

## Limits and conclusion

No original reconstruction file, recovery archive, checkpoint, or proof was found on the configured remote's exposed refs/history/artifact channels. This does not search GitHub's internal deleted-data retention, private platform backups, unknown forks, other repositories, or Google Drive. No presumed hidden ref or invented cloud identifier was used.

Evidence: `evidence/repository.json`, `evidence/git_remote.txt`, `evidence/branches.json`, `evidence/tags.json`, `evidence/commits.json`, both tree JSONs, `evidence/pulls.json`, `evidence/releases.json`, `evidence/actions_runs.json`, `evidence/actions_artifacts.json`, `evidence/issues.json`.
