# Reconstruction execution checkpoint — interim, NOT a final collection

## Saved progress

| Metric | Current value |
|---|---:|
| PDF pages inventoried | 187 |
| Source papers independently identified | 8 |
| Parent-question labels in fresh source inventory | 264 |
| Questions extracted and source-checked | 96 |
| Questions verified against source images | 95 |
| Specific unresolved extracted questions | 1 |
| Inventory-only questions awaiting extraction/review | 168 |
| Scientific figure groups/panels handled | 13 |
| Editable tables handled | 1 |

Saved occurrences: **P01 Q1–33; P02 Q1–33; P03 Q1–30.** Every occurrence was freshly compared with source images. P01 Q33 remains unresolved; the other 95 have initial source-content verification, not final-output audit approval. Eight source papers are 56/1/1, 56/2/1, 56/4/1, 56/5/1, 56/6/1, 56/7/1, 56/S/1 and 56(B). Inventory-only rows are not extracted or verified content.

This execution resumed the validated checkpoint after P02 Q10 and saved six sequential batches: P02 Q11–20, Q21–30, Q31–33; P03 Q1–10, Q11–20, Q21–30. **53 additional occurrences**, each batch no larger than ten parents. All alternatives remain part of their source parent, not extra counted questions. Each batch has its own source review, logs, content commit, verified dual recovery copies and GitHub publication evidence.

## Source uncertainty preserved, not guessed

**P01-Q033**, PDF p23 OR B: glyph after “But-” provisionally stored as “But-l-ene” resembles lowercase l; full-page and enlarged alternate OCR both returned l. No silent substitution to numeral1 was made. The complete ledger row and review JSON hash were compared with the pre-P02-Q11 baseline after every batch and again before this handoff: **unchanged and unresolved**. This issue remains queued while subsequent papers can proceed.

Other clear but scientifically/grammatically unusual source content was retained, not repaired: P02 Q30’s third aromatic structure is NO₂/CH₃; P02 Q32’s printed unbalanced equations retain their coefficients; P03 Q27 retains “precipitate. of” and “Tollen’s”; P03 Q30 retains “5 position” and “3·5”. These are transcription decisions based on the visible source, not supplied answers.

## Scientific assets and editable content

Thirteen figure groups/panels have SVG redraws, inspected PNG previews and original source fallbacks. Groups may contain several structures or reaction sequences; Q31’s five diagrams in P02 form two page-based panels. This is not a source-wide total of individual diagrams. Inline scientific formulas remain editable text/mathematical markup and are not counted as standalone figures.

P03 Q17’s two-column table is saved as **editable JSON**, with both headers/eight body cells, middle-dot decimals and trailing zeros compared individually against its source crop. It is counted separately from figures. The CSV and JSON ledgers contain the same 264 rows; validation checks exact mirror equality and table-to-ledger data agreement.

Shared assertion/reason codes, source-specific section descriptors, case instructions, full passages, printed marks and asset positions are saved in the batch JSONs. **Compiled text alone is not an export specification.** Respect `content_blocks`, asset placements, structured equations, subscript markup and emphasis metadata. Do not render ledger TSV and the table asset twice; do not replace structural options with invented chemical names.

Several initial SVG previews revealed placement defects. These were corrected and the new previews reopened before verification: notably P03 Q4’s path closure, Q20’s carbonyl/branch alignment, and P02 Q31(b)’s source plain condition line. No uninspected redraw is treated as verified merely because it renders.

## Persistence and reopenability

Project: `CBSE_CHEMISTRY_REBUILD_2026-11-29/`.

- `question_ledger.csv` and `.json`: complete occurrence ledger, including unprocessed rows.
- `extraction/compiled_questions.json`: 96 saved structured questions; all batch JSONs are required too.
- `reviews/`: per-question source evidence hashes and review notes.
- `diagram_and_asset_inventory.csv`: thirteen figure groups/panels and one table.
- `logs/`: pre/post-batch validations, review logs, recovery drills and remote publication receipts.
- `backups/` plus repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`: paired recovery archives.

All fourteen content/recovery checkpoints existing before the handoff checkpoint were mechanically reopened and both chains compared. A further resume-ready checkpoint incorporates this report, the ledger JSON mirror, recovery-drill log and transport hardening; its exact receipt/commit/archive hashes are in the manifest and checkpoint receipt rather than being guessed here.

The latest question checkpoint is `checkpoint_paper03_questions_021-030`, content commit `2fd82482dc6e1b792c2d2174374a3356b28f0350`, persistence receipt commit `7fb895363dfa77a08cf4fa3dff869297d5b95fc0`. Its dual ZIPs have SHA-256 `d64e67a161ad4d4d4782cc2a24034ef368e13e7cb356d4103e3bdbeae5ae92c4`, 567 logical snapshot members, and parent `checkpoint_paper03_questions_011-020.zip`. GitHub publication receipt `2844ab24069d494366ba877426af4602fa67df0f` was pushed and ref-compared.

An actual exclusive restoration of that full logical snapshot into ignored `working/recovery_drill_P03_Q030/` succeeded: all **567 files restored, reread and hash-checked**, then its 264-row ledger reopened with 96 extracted/95 verified/one unresolved. The active project was not overwritten. Evidence: `logs/recovery_drill_P03_Q030.json`.

Recovery archives are incremental: **retain every named parent in both locations**. Source identities are inside the archives; original PDF/JPG bytes remain tracked in Git, not redundantly copied into every ZIP. Caches/environments/working proofs are excluded. Both local copies share this filesystem and alone are not independent remote storage; successful GitHub publication is separately checked.

One remote push stalled after local recovery verification. The orphaned transport processes were explicitly stopped, the remote ref checked, and publication retried using HTTP/1.1 with a buffered request; it succeeded. Publication now uses bounded transport commands to avoid leaving another indefinitely blocked push. No authentication failure occurred; no credentials were requested or altered.

## Exact resume instructions

1. Read `progress_manifest.json`, latest checkpoint `persistence_receipt.json`, this report and `uncertainty_report.md`. Use the manifest’s latest pointer, not an older report’s checkpoint.
2. Run `python CBSE_CHEMISTRY_REBUILD_2026-11-29/scripts/check_resume.py`. Capture JSON in memory before saving it; do not redirect into an empty new in-project JSON that the validator will attempt to parse.
3. If the excluded environment is absent, run `sh CBSE_CHEMISTRY_REBUILD_2026-11-29/scripts/bootstrap.sh`. Source render caches can be regenerated; do not repeat verified transcription or rerun the occurrence initializer.
4. **Next new extraction: P03 Q31–33**, source English PDF **67, 69 and 71**. Page67 has already been viewed for the Q30 boundary and its durable image exists, but Q31–33 have **not** been transcribed/applied. View complete source continuations, preserve lowercase a/b OR labels, all reaction diagrams, marks and data. Keep P01 Q33 unresolved.
5. Save at most ten parents per batch. Only apply a reviewed batch after actual complete source-image comparison. Save review records/assets/logs, regenerate reports, persist under a unique checkpoint name, reopen both backups, then publish only the active branch `arena/c2c6fc2d-new` and compare the remote ref.
6. Continue P04 onward in source order after P03. Audit all source content and every eventual exported page in the later separate auditor-role pass.

## Work not completed

**No `final_question_collection.docx` or `.pdf` exists.** Remaining: 168 unprocessed occurrences, the preserved P01 Q33 ambiguity, source-wide final asset/table reconciliation, editable two-column reference-layout implementation, export-tooling validation, full DOCX/PDF page inspection and independent-auditor-role reconciliation. No completion/100% claim is made. This execution stops at a validated, recoverable checkpoint, not at final collection completion.
