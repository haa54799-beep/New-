# CBSE Class 12 Chemistry — fresh reconstruction

## Current status (interim; not final)
Eight source papers; 264 parent occurrences in a fresh source-label inventory. Extracted: 152. Source-checked: 152. Verified: 151. Needs review: 112. Specific unresolved records: 1. Next record: **P01-Q033**.

No final DOCX or PDF has been published. Final export and independent audit phases are pending; an incomplete proof must never be named final_question_collection.docx/pdf. The historical reconstruction was not recovered; none of its claims were imported as verification evidence.

## Source authorities and organization
- Original repository PDF is content authority, original repository JPG is visual-layout authority. `source_inventory.csv` records names, sizes and SHA-256; originals are unchanged.
- `extraction/paper_inventory.json` and `paper_boundary_report.md`: source boundaries/English page mapping.
- `extraction/occurrence_index.json`: 264 occurrence IDs and detected label locations, not complete extraction page spans.
- `question_ledger.csv`: every occurrence, persistent text/status/provenance; inventory-only rows have empty extracted text and need review.
- `extraction/compiled_questions.json`: structured extracted records, scientific asset positions and printed marks. `batch_*.json` also holds shared instruction paragraphs and section headings; these are required content, not disposable metadata.
- `reviews/`: individual source-comparison statements and hashed evidence. Verified refers to source-content review, NOT final exported-page approval.
- `assets/`: scientific redraws, source fallbacks and source evidence; `diagram_and_asset_inventory.csv` gives counts/provenance.
- `logs/requirements.lock.txt`: installed package versions. Environments/render caches are excluded from Git and backups.

## Resume without repeating reviewed work
1. Read `progress_manifest.json` and the latest checkpoint receipt. If the omitted environment is absent, run `sh scripts/bootstrap.sh` from this directory (installs the locked dependencies and enforces headless OpenCV). Validate source hashes and reopen the ledger. Do not rerun the occurrence-index initializer: it refuses to overwrite extracted content.
2. Earliest nonverified record: **P01-Q033**. Keep unresolved items explicitly queued; next new extraction is **P05-Q021**. Process at most 10 parent occurrences per batch. Render source pages using PyMuPDF; compare complete wording and all parts/ORs/marks/notation/assets directly. Raw OCR is only a draft.
3. Save structured batch JSON with source-comparison notes; use `scripts/apply_reviewed_batch.py extraction/BATCH.json` only AFTER actual image review. It does not perform review and must never be used to auto-certify OCR. Preserve shared instructions in batch JSON.
4. Run `scripts/update_status.py`, then `scripts/persist.py UNIQUE_CHECKPOINT_NAME`. The latter validates sources/review evidence, commits, writes two ZIP copies, reopens and compares every archive member, then commits receipts.
5. Run `scripts/publish_checkpoint.py` to push ONLY current branch `arena/c2c6fc2d-new`, confirm the remote ref, save publication evidence, and push its receipt. It fails rather than claiming success on a rejected push. Run `scripts/check_resume.py` for mechanical recovery checks; capture its JSON output outside the project or in memory before writing logs (an empty redirected in-project JSON is correctly rejected). The ledger commit_id is review-base context; checkpoint receipts record the later content commit.

## Recovery copies
Project backups: `backups/`; separate local copies: repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`. Both copies have been byte-compared and archives reopened at saved checkpoints. Early ZIPs are full snapshots; subsequent ZIPs are incremental to avoid quadratic storage growth. **Retain every referenced parent archive in each backup location.** `scripts/recovery_archive.py ARCHIVE.zip` validates a complete logical snapshot, and adding a NEW_DESTINATION argument restores exclusively there (never overwrite the active project). Every parent hash and logical file hash is checked, and both copy chains are reopened and compared. Archives omit recursive backups, environments, source render caches, and working proof caches. Source identity is included; original source bytes are already tracked in the repository. These local copies alone are NOT off-machine backups. Successful GitHub pushes are independently verified by remote ref and recorded separately; never infer a push succeeded from a local commit.

One agent performs all roles sequentially. No parallel agents or background autonomous verification. No final completion claim until every record and all exported pages pass audit.
