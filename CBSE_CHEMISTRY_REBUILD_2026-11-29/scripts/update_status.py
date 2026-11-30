#!/usr/bin/env python3
"""Generate honest interim status from saved ledger, never infer source fidelity."""
from pathlib import Path
import csv,json
D=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((D/'question_ledger.csv').open()));assets=list(csv.DictReader((D/'diagram_and_asset_inventory.csv').open()));m=json.loads((D/'progress_manifest.json').read_text())
(D/'question_ledger.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
v=sum(r['reviewer_status']=='verified' for r in rows);pending=[r['record_id'] for r in rows if r['reviewer_status']=='needs_review'];unres=[r['record_id'] for r in rows if r['reviewer_status']=='unresolved'];n=sum(bool(r['extracted_text']) for r in rows);checked=sum(r['source_comparison_status']=='source_checked' for r in rows)
m.update(questions_extracted=n,questions_source_checked=checked,questions_fully_verified=v,questions_needing_review=len(pending),unresolved_questions=len(unres),scientific_figure_groups_handled=sum(r['kind']!='table' for r in assets),tables_handled=sum(r['kind']=='table' for r in assets),next_record=next((r['record_id'] for r in rows if r['reviewer_status']!='verified'),None),completion_claim=False)
m['next_unextracted_record']=next((r['record_id'] for r in rows if not r['extracted_text']),None)
m['unresolved_record_ids']=unres
(D/'progress_manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
(D/'README.md').write_text(f'''# CBSE Class 12 Chemistry — fresh reconstruction

## Current status (interim; not final)
Eight source papers; 264 parent occurrences in a fresh source-label inventory. Extracted: {n}. Source-checked: {checked}. Verified: {v}. Needs review: {len(pending)}. Specific unresolved records: {len(unres)}. Next record: **{m['next_record']}**.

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
2. Earliest nonverified record: **{m['next_record']}**. Keep unresolved items explicitly queued; next new extraction is **{m['next_unextracted_record']}**. Process at most 10 parent occurrences per batch. Render source pages using PyMuPDF; compare complete wording and all parts/ORs/marks/notation/assets directly. Raw OCR is only a draft.
3. Save structured batch JSON with source-comparison notes; use `scripts/apply_reviewed_batch.py extraction/BATCH.json` only AFTER actual image review. It does not perform review and must never be used to auto-certify OCR. Preserve shared instructions in batch JSON.
4. Run `scripts/update_status.py`, then `scripts/persist.py UNIQUE_CHECKPOINT_NAME`. The latter validates sources/review evidence, commits, writes two ZIP copies, reopens and compares every archive member, then commits receipts.
5. Run `scripts/publish_checkpoint.py` to push ONLY current branch `arena/c2c6fc2d-new`, confirm the remote ref, save publication evidence, and push its receipt. It fails rather than claiming success on a rejected push. Run `scripts/check_resume.py` for mechanical recovery checks; capture its JSON output outside the project or in memory before writing logs (an empty redirected in-project JSON is correctly rejected). The ledger commit_id is review-base context; checkpoint receipts record the later content commit.

## Recovery copies
Project backups: `backups/`; separate local copies: repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`. Both copies have been byte-compared and archives reopened at saved checkpoints. Early ZIPs are full snapshots; subsequent ZIPs are incremental to avoid quadratic storage growth. **Retain every referenced parent archive in each backup location.** `scripts/recovery_archive.py ARCHIVE.zip` validates a complete logical snapshot, and adding a NEW_DESTINATION argument restores exclusively there (never overwrite the active project). Every parent hash and logical file hash is checked, and both copy chains are reopened and compared. Archives omit recursive backups, environments, source render caches, and working proof caches. Source identity is included; original source bytes are already tracked in the repository. These local copies alone are NOT off-machine backups. Successful GitHub pushes are independently verified by remote ref and recorded separately; never infer a push succeeded from a local commit.

One agent performs all roles sequentially. No parallel agents or background autonomous verification. No final completion claim until every record and all exported pages pass audit.
''')
(D/'uncertainty_report.md').write_text(f'''# Uncertainty / remaining review — interim

Extracted {n}; verified {v}; needs review {len(pending)}; specific unresolved {len(unres)}. A zero unresolved count is NOT a claim that all remaining questions are clear: unprocessed inventory rows still require full extraction and review. No historical Verified statuses are inherited.

Next record: {m['next_record']}.

## Representation and publication risks
- Underscores encode source answer rules; render as blank rules, not a claim of literal underscore counts.
- Unicode sub/superscripts preserve source semantics in text storage. DOCX/PDF font coverage and baseline placement require visual export checks.
- Plain ledger text plus structured assets/shared-instruction metadata is required to render complete content. Do not discard batch-level assertion/reason codes, section descriptors, case-specific instructions, or printed marks placements.
- Raw OCR damages ionic indices/charges and option inequalities. Verified text uses direct image review, not chemistry-based correction. Keep all false distractors/statements as printed.
- SVG arrow markers failed in a preview; explicit arrowhead paths were substituted and rechecked. Future scientific assets need the same render-and-compare discipline.
- No final document locations assigned; full export and page-by-page visual audits pending.

Specific unresolved IDs: {', '.join(unres) if unres else 'none among reviewed content'}.
''')
(D/'quality_audit_report.md').write_text(f'''# Quality audit — interim, NOT a completion certificate

| Metric | Current saved value |
|---|---:|
| Source pages | 187 |
| Papers identified | 8 |
| Parent occurrence labels identified | 264 |
| Questions extracted | {n} |
| Questions source-checked | {checked} |
| Questions verified against source | {v} |
| Needs review | {len(pending)} |
| Specific unresolved records | {len(unres)} |
| Scientific figure groups handled | {m['scientific_figure_groups_handled']} |
| Tables handled | {m['tables_handled']} |

All counts are generated from saved records. Scientific groups may contain several structures/pathways; consult inventory notes rather than treating substructures as separate question figures. Source-wide total figure/table counts are not yet established.

Each Verified record has exact text hash and source evidence hashes with a recorded complete visual comparison. One agent performed content review sequentially; there was no independent second reviewer. Later the same agent must adopt an independent-auditor role for a separate pass. That full audit has NOT occurred.

Persistence validates unique IDs, supported statuses, source identities, review references, reopenable CSV/JSON, and every ZIP member. These are mechanical checks, not proof of unreviewed scientific fidelity. Source wording/subparts/choices/ORs/repeats are audited only for reviewed records. Final DOCX/PDF agreement, full collection completeness, reference-layout conformity and every output page remain unaudited. No final files have been created or published.
''')
with (D/'uncertainty_report.md').open('a') as f:
    f.write('\n## Specific saved source uncertainties\n\n')
    for r in rows:
        if r['extracted_text'] and r['uncertainty_notes']:
            f.write('### '+r['record_id']+'\n\n'+r['uncertainty_notes']+'\n\n')
print(json.dumps({k:m[k] for k in ['questions_extracted','questions_fully_verified','questions_needing_review','unresolved_questions','next_record','next_unextracted_record']},indent=2))
