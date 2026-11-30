# Reconstruction execution checkpoint — NOT a final collection

## Saved progress

| Metric | Current value |
|---|---:|
| PDF pages inventoried | 187 |
| Source papers identified | 8 |
| Parent-question occurrences identified by source numbering | 264 |
| Questions fully extracted and source-checked | 43 |
| Questions verified against source images | 42 |
| Specific unresolved extracted questions | 1 |
| Inventory-only questions awaiting extraction/review | 221 |
| Scientific figure groups handled | 4 |
| Tables handled in reviewed questions | 0 |

The numbering inventory and all verification are fresh work. No earlier verification claims were imported. Eight source papers: 56/1/1 (PDF 1–24), 56/2/1 (25–48), 56/4/1 (49–71), 56/5/1 (72–94), 56/6/1 (95–117), 56/7/1 (118–140), 56/S/1 (141–163), 56(B) (164–187).

The 43 transcribed occurrences are P01 Q1–33 and P02 Q1–10. Of those, P01 Q33 remains unresolved; the other 42 are verified for source content. Every verified occurrence has a persistent review record, exact ledger-text hash and hashed source evidence. Verification does not mean that final DOCX/PDF pages have passed audit: no final files exist yet.

## One recorded source uncertainty

P01-Q033, PDF p23, OR B: the glyph after “But-” in the scanned word provisionally transcribed as “But-l-ene” resembles lowercase l. Full-page OCR and alternate 3.5-scale crop OCR both return l. This is not justification to silently substitute a numeral 1 based on chemical intent. Source crop and alternate OCR results are saved; the record is explicitly `unresolved`.

The complete rest of Q33 and both alternatives are saved and source-checked. No request for user re-verification is required to continue: retain the issue and work on other questions, then adjudicate using stronger glyph evidence/another recognizer. Do not promote it automatically.

## Scientific assets

Four verified figure groups have SVG redraws, inspected PNG renders and retained source crops:
1. P01 Q6: three labelled chemical structures.
2. P01 Q20: two reagent/condition-labelled reaction sequences.
3. P01 Q26: three ring/reaction schemes, including all bond/substituent positions and unsolved product question marks.
4. P02 Q7: one methyl/chloro-substituted benzene structure.

That is four groups with nine constituent structures/pathways, not a source-wide figure total. No table occurs in the reviewed 43 questions. Other papers' table/figure totals are still unknown. Formula/electrode/cell notation embedded as editable text is not included in this figure-group count.

## Persistence and integrity

Project: `CBSE_CHEMISTRY_REBUILD_2026-11-29/`.

Local recovery locations:
- Project `backups/`.
- Separate repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`.

Every saved question batch has a content commit, archive verification and persistence-receipt commit. Both recovery-copy locations are on this filesystem; they are not alone independent remote storage. Current-branch pushes to GitHub have succeeded and remote refs were explicitly compared. Repeatable `scripts/publish_checkpoint.py` records successful publication evidence on disk rather than relying only on conversation output.

The seven early archive pairs are full snapshots. Subsequent checkpoints use incremental ZIPs to avoid repeatedly storing every unchanged source crop. **Retain all parent archives named in `_recovery_manifest.json`.** Parent archive SHA-256 and all complete logical-snapshot file hashes are checked. Both local chains are reopened and compared. Existing archives are not overwritten or deleted. Original source files are not duplicated inside each ZIP: their identity manifests are included and originals remain tracked in the repository.

A full archive was actually restored into a new ignored `working/recovery_drill/` directory and all 407 members reread. This was a scratch restoration, not an overwrite or replacement of the active project. `scripts/check_resume.py` verifies ledger/compiled-text agreement, evidence hashes, SVG XML, source identities, all checkpoint archive pairs/chains, and counts. These are mechanical consistency checks, not independent source/final-page fidelity certification.

The original PDF and JPG still match their recorded SHA-256 values. Earlier forensic packages also match their original checksum manifests and have now been committed unchanged for preservation.

## How to resume exactly

1. Read `progress_manifest.json`, this report, `uncertainty_report.md`, and the latest `checkpoints/*/persistence_receipt.json`. The latest checkpoint pointer is in the manifest.
2. Run `python CBSE_CHEMISTRY_REBUILD_2026-11-29/scripts/check_resume.py` from the repository root. Capture its JSON output in memory or outside the project before writing a log; redirecting into a new in-project JSON before validation creates an empty file that the validator correctly rejects.
3. If needed, recreate dependencies with `sh CBSE_CHEMISTRY_REBUILD_2026-11-29/scripts/bootstrap.sh`. Source render caches/environments are intentionally omitted from recovery copies and can be regenerated without repeating verified transcription.
4. Continue **P02 Q11–20**, English source PDF **31, 33, 35**, while retaining P01-Q033 in the unresolved queue. Include the exact shared assertion/reason paragraph for P02 Q13–16 and every Q17 onward alternative, figure, mark and subpart. Inspect the source images; raw OCR must not be auto-certified.
5. Save one structured batch of at most 10 and its review evidence. Do not rerun `index_occurrences.py` over existing text; it intentionally refuses overwrite. `apply_reviewed_batch.py` records an actual completed manual comparison; it is not an automated visual reviewer.
6. Run `scripts/update_status.py`, then `scripts/persist.py checkpoint_paper02_questions_011-020` from the project directory, then `scripts/publish_checkpoint.py`. Each checkpoint name must be new. Reopen and validate the saved state before continuing.
7. After all 264 occurrences and scientific assets have been verified, produce two-column editable DOCX and actual PDF, inspect every exported page, and perform the separate independent-auditor-role pass. Do not publish an incomplete proof as final.

## Completion boundary

**This execution is a saved intermediate checkpoint, not completion of the reconstruction.** Mandatory `final_question_collection.docx` and `.pdf` are intentionally absent. Formatting/export, complete source audit, source-wide table/figure inventory, and final visual comparison to the reference remain outstanding. No further authorization is required to resume the authorized reconstruction. Do not represent raw OCR, successful backups, or a readable file as a final fidelity certificate.
