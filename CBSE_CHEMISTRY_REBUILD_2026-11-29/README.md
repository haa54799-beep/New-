# CBSE Class 12 Chemistry — source-based question collection

**COMPLETE WITH DISCLOSED EXCEPTIONS** — 264 occurrences / 8 papers; 263 verified, P01-Q033 unresolved. This is a fresh rebuild; no missing historical extraction was recovered or inherited.

## Continuous paper flow update
Five paper transitions now share the preceding paper’s final page; two advance naturally because the heading and opening question will not fit. All seven transitions and all 30 rendered pages were inspected. All 264 occurrences and 34 rendered figure images reconcile with the approved baseline. See [continuous_paper_flow_report.md](continuous_paper_flow_report.md). Previous finals are preserved in `backups/before_continuous_paper_flow/`. Prior `logs/final_*` reports concern the 32-page baseline; the current audit is `logs/continuous_flow_final_audit.json`.

## Open the collection
- **[final_question_collection.docx](final_question_collection.docx)** — editable prose, marks, 8 tables and 135 OMML objects; 264 bookmarks. Scientific figures are embedded images with source/editable SVG assets alongside.
- **[final_question_collection.pdf](final_question_collection.pdf)** — 30 audited pages, converted directly from the same DOCX. DOCX also renders to 30 pages in the recorded native renderer; other applications may repaginate.
- [quality_audit_report.md](quality_audit_report.md) and [uncertainty_report.md](uncertainty_report.md) — required reading for limitations, especially the retained `But-l-ene` glyph in P01-Q033 and non-identical reference pagination.

Original authorities: repository-root `25_Chemistry (1).pdf` (187 pages, content) and `1GUYd-CYM1vPQN71SUa4X2sPvKN9GpCkd4uGqpoqLl4.jpg` (two-column design). Names, sizes and unchanged SHA-256 values: `source_inventory.csv`. No answers or external question text added.

## Evidence and navigation
`question_ledger.csv/json` hold all 264 text/status/provenance rows; `source_to_question_mapping.csv` links source spans to final bookmarks and conservative PDF page ranges. `extraction/compiled_questions.json` plus batch-level headings/shared instructions are required to rebuild complete content. `reviews/` holds fresh source-image comparison receipts. `paper_boundary_report.md`, `extraction_and_ocr_report.md`, `diagram_and_asset_inventory.csv` and `logs/final_*audit.json` document scope and audits. Repeats remain separate; exact-text repeat audit is in `logs/repeat_audit.json`.

## Rebuild (repository root)
Use the project virtual environment with dependencies in `logs/final_export_requirements.lock.txt` (the earlier OCR lock remains separately preserved). Install the native renderer with `npm install --prefix .cache/office-tools @deepseek-ai/libreoffice-kit@0.2.4 --no-audit --no-fund`.

1. `.venv/bin/python scripts/build_collection.py` from this project directory creates `working/question_collection_candidate.docx` and its ordered IR.
2. From repository root: `node CBSE_CHEMISTRY_REBUILD_2026-11-29/scripts/render_docx.mjs INPUT.docx NEW_OUTPUT.pdf`. Existing PDF outputs are deliberately not overwritten.
3. Run `scripts/audit_exports.py ABSOLUTE_PDF_PATH` with the project Python; review every changed output page. Audit output alone does not perform visual review. For the continuous-flow final, run `scripts/audit_continuous_flow.py` to compare final paths with the preserved previous final (the earlier native-content auditor predates repeating table headers).
4. Do not rerun the interim `update_status.py` or initializer on this final state: they intentionally generate interim reports. Do not run `finalize_reports.py` on an unreviewed or changed candidate; its v7-specific assertions are for this reviewed publication.

## Recovery / persistence
All batches were saved in groups of at most 10 parents. `progress_manifest.json` names the latest checkpoint, paired backup archives and independently verified remote publication evidence. Local archives reside in `backups/` and repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`. **Both locations share a filesystem**; only a verified GitHub push supplies a separately hosted copy. ZIPs are incremental: retain every referenced parent. `scripts/recovery_archive.py ARCHIVE.zip [NEW_DESTINATION]` checks every parent/hash and only restores into a new destination. Final exports, reports, reviews and assets are included; environments, working proofs and recursive backups are excluded. Originals are already tracked in Git and source identity is included in archives.

The pre-final report state is preserved in `checkpoints/pre_final_reports/`; previous checkpoints/receipts and historical recovery artifacts remain untouched. One agent used sequential specialist roles; no delegated agents or cloud writes.
