#!/usr/bin/env python3
"""Publish audited v7 as final with explicit exceptions; never change source statuses."""
from pathlib import Path
import csv,json,hashlib,shutil,collections,re
from zipfile import ZipFile
from docx import Document
import pymupdf
D=Path(__file__).resolve().parents[1];W=D/'working'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Preserve the pre-final project reports; historical recovery artifacts elsewhere
# are untouched. Refuse to overwrite this phase boundary.
old=D/'checkpoints/pre_final_reports'
if not old.exists():
 old.mkdir()
 for f in ['README.md','quality_audit_report.md','uncertainty_report.md','extraction_and_ocr_report.md','execution_checkpoint_report.md','progress_manifest.json']:
  shutil.copyfile(D/f,old/f)
a=json.loads((W/'export_structural_audit.json').read_text());assert a['pdf_reopened_pages']==32 and not a['pdf_mapping_failures'] and not a['source_ledger_IR_text_mismatches']
assert sha(D/'final_question_collection.docx')==sha(W/'question_collection_candidate.docx')
assert sha(D/'final_question_collection.pdf')==sha(W/'question_collection_candidate_v7.pdf')
a.update(docx='final_question_collection.docx',pdf='final_question_collection.pdf',all_final_pages_visual_review='32 of 32 opened; v7 pages 21/25 re-opened after final marks fix, remaining 30 pixel-identical to reviewed v6',docx_sha256=sha(D/'final_question_collection.docx'),pdf_sha256=sha(D/'final_question_collection.pdf'))
save(D/'logs/final_export_structural_audit.json',a)
rows=list(csv.DictReader((D/'question_ledger.csv').open()));fields=list(rows[0]);qmap={r['record_id']:r for r in a['records']}
for r in rows:
 ar=qmap[r['record_id']];r['final_document_location']=f"final_question_collection.docx#{r['record_id'].replace('-','_')}; final_question_collection.pdf pp{ar['export_start_page']}–{ar['export_end_page']} (end bound conservative)"
with (D/'question_ledger.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
save(D/'question_ledger.json',rows)
with (D/'source_to_question_mapping.csv').open('w',newline='') as f:
 names=['record_id','paper_id','source_pages','original_section','original_question_number','reviewer_status','export_start_page','export_end_page_conservative','docx_bookmark'];w=csv.DictWriter(f,fieldnames=names);w.writeheader()
 for r in rows:
  ar=qmap[r['record_id']];w.writerow({**{k:r[k] for k in names[:6]},'export_start_page':ar['export_start_page'],'export_end_page_conservative':ar['export_end_page'],'docx_bookmark':r['record_id'].replace('-','_')})
qs=json.loads((D/'extraction/compiled_questions.json').read_text());groups=collections.defaultdict(list)
for q in qs:groups[re.sub(r'\s+','',q['stem']+'\n'+q.get('body_text','')+str(q.get('choices',[])))].append(q['record_id'])
g=[v for v in groups.values() if len(v)>1]
save(D/'logs/repeat_audit.json',{'method':'Whitespace-insensitive equality of full stem, body_text and choices; scientific assets not used to infer identity; near repeats not numerically classified. No deduplication.','exact_text_repeat_groups':g,'exact_text_repeated_occurrences':sum(map(len,g)),'exact_text_repeats_beyond_first':sum(len(v)-1 for v in g),'all_parent_occurrences_retained':264})
page_notes={4:'Paper 01 ends in left column; substantial white space retained at paper boundary.',5:'P02-Q007 figure relatively large, readable.',10:'Intentional new-page start of P03 Section C to avoid stranded heading.',13:'Short Paper 03 tail leaves substantial white space; not a missing question.',21:'P05-Q033 branch-total mark moved after complete OR branch; source p117 re-opened.',25:'P06-Q032 OR-total mark moved after (v); source p140 re-opened.',29:'Paper 07 ends in left column; substantial boundary white space.'}
with pymupdf.open(D/'final_question_collection.pdf') as pdf:
 page_records=[]
 for i,p in enumerate(pdf,1):
  png=W/f'final_audit_page_{i:02}.png';assert png.exists()
  page_records.append({'page':i,'visual_review':'opened and inspected','render_png_sha256':sha(png),'pdf_page_raster_sha256':hashlib.sha256(p.get_pixmap().samples).hexdigest(),'note':page_notes.get(i,'Readable two-column text/science/marks; no observed overlap or clipping.'),'review_basis':'v7 reopened' if i in [21,25] else 'v6 opened; v7 pixel identity checked'})
save(D/'logs/final_page_visual_audit.json',{'reviewer':'same single agent, separate export-auditor pass; not independent second person','pdf_sha256':sha(D/'final_question_collection.pdf'),'pages_reviewed':32,'v6_to_v7_changed_pages_only':[21,25],'page_records':page_records})
# Reopen final paths, not just candidate paths.
with ZipFile(D/'final_question_collection.docx') as z:assert z.testzip() is None
assert len(Document(D/'final_question_collection.docx').tables)==8
with pymupdf.open(D/'final_question_collection.pdf') as p:assert len(p)==32
m=json.loads((D/'progress_manifest.json').read_text());m.update(phase='final_export_audited_with_disclosed_exceptions',final_docx=str((D/'final_question_collection.docx').relative_to(D.parent)),final_pdf=str((D/'final_question_collection.pdf').relative_to(D.parent)),final_pdf_page_count=32,final_docx_rendered_page_count=32,final_pages_visually_reviewed=32,completion_claim=True,all_acceptance_criteria_passed=False,completion_status='COMPLETE WITH DISCLOSED EXCEPTIONS',next_record='P01-Q033',final_export_audit='logs/final_export_structural_audit.json',final_native_content_audit='logs/final_native_content_audit.json',source_to_question_mapping='source_to_question_mapping.csv',disclosed_exceptions=['P01-Q033 But-l-ene glyph unresolved; no chemistry-driven correction','Reference-inspired rather than pixel-identical: ragged-right prose, some long questions split across columns/pages, varying figure scales and paper-ending whitespace','Scientific figures are embedded high-resolution images; editable source SVGs/fallbacks accompany them; document prose, tables, marks and 135 math objects editable','Dual ZIP locations share the sandbox filesystem; independently hosted GitHub copy requires verified publication'])
save(D/'progress_manifest.json',m)
(D/'uncertainty_report.md').write_text('''# Disclosed uncertainties and representation limits

## P01-Q033 — remains UNRESOLVED
The glyph after `But-` in OR B resembles lowercase l. Full-page OCR and higher-resolution crop OCR read `But-l-ene`. The provisional literal l is retained in the collection (PDF p4). It has NOT been silently changed to numeral 1 or promoted to Verified. All other wording and both alternatives were source-checked. See `reviews/P01-Q033.json`, its source evidence, ledger notes and the original PDF. Further adjudication requires reliable source evidence, not a chemical plausibility guess.

## Layout and editability exceptions
The reference is a design authority, not a pagination template. A4 two-column, section-spanning headings, indentation, serif typography and right-aligned marks are implemented. Prose is ragged-right rather than fully justified. Long parents/ORs can cross a column or page without repeating a number absent from the source. Paper boundaries start new pages; pages 4, 13 and 29 have appreciable white space. Figure sizes are not uniform (notably P02-Q007). Printed anomalies/false distractors are deliberately retained.

Prose, scientific sub/superscripts, 135 OMML objects, marks and 8 tables are editable. Scientific figures use 34 high-resolution embedded images derived from 30 reviewed graphic occurrences; the SVGs and original-source fallbacks are retained. A few large original panels were split only through blank bands to attach native editable marks. No chemical bonds/labels/products were invented. This is not a promise that every figure bond is a native Word drawing object.

## Audit and storage scope
One agent performed sequential source-review and later export-auditor roles; no second human or agent independently certified the work. Every source occurrence was compared in the fresh batch reviews; final export checks reconcile those reviewed records and examine every rendered page. Native DOCX/PDF text reconciliation is not image OCR or a chemical correctness test. Source errors are not corrected. The output is not represented as 100% verified.

Two reopened ZIP chains in different repository locations share one filesystem, so are not independently hosted backups. GitHub publication evidence separately records remote durability. No cloud documents were created or modified.
''')
(D/'quality_audit_report.md').write_text('''# Final quality audit — COMPLETE WITH DISCLOSED EXCEPTIONS

## Reconciled scope
- Original PDF: 187 pages, 8 papers, 33 parents each, **264 occurrences retained in source order**. English only. No deduplication, answer generation or historical verification inheritance.
- Fresh source-image comparison: 264; fully verified: **263**; unresolved: **1 (P01-Q033)**; unextracted: 0; needs_review: 0.
- 8 editable tables, 30 scientific graphic occurrences, 34 embedded images (two three-reaction panels split for six editable marks), 135 native OMML objects and 264 DOCX occurrence bookmarks.
- Exact full-text repeat group: P02-Q013 / P08-Q014 (2 occurrences, 1 beyond first). Related/near-repeat questions remain separate and were not assigned a speculative duplicate count.

## Separate export-auditor pass
All 32 final rendered pages were opened and inspected, including all 264 occurrences in context. Source fidelity is linked to the individually hashed complete batch comparisons; extraction statuses were not automatically upgraded by export checks. The same single agent performed both roles, not an independent second reviewer. `source_to_question_mapping.csv` maps source spans, original numbering/sections, final start pages and native bookmarks; end pages are conservative upper bounds.

Every one of the 264 structured source-record/IR text comparisons matches ignoring whitespace. Every one of the 264 PDF occurrence-start tokens maps in order. A second, native-text audit reconciles each bookmark-delimited DOCX occurrence against the same-order PDF range, including editable tables and marks: 261 normalized sequences are identical; two arrow-label records differ only in PDF extraction order (P02-Q024, P06-Q030); P08-Q007 adds the two radical signs generated by OMML. All native character inventories otherwise agree. Figures are handled by reviewed asset provenance and page inspection, not falsely reported as native text.

## Defects found and corrected before publication
- Literal math transport/oversized math fixed; no literal frac/overset/xrightarrow or replacement characters remain.
- A scientific Ni couple subscript produced red parser-error glyphs in a proof. OMML normal text fixed the renderer; final scan finds no colored error spans.
- Detached marks after column balancing replaced by native right-tab lines attached to their source paragraphs.
- Graphic blocks now inherit OR branch state; P05-Q033/P06-Q032 branch totals reattached after their complete alternatives, not mid-branch. Source pages 117/140 reopened; final pages 21/25 reopened. All other pages are pixel-identical to the fully reviewed preceding render.
- Table header italics and source rule patterns retained. A stranded P03 Section C heading avoided with an explicit page start.
- Missing font warning removed from unused style declarations. Final native conversion reports missingFonts=[]; font substitution was not used to conceal missing content.

## Integrity and final paths
`final_question_collection.docx` and `final_question_collection.pdf` reopened from their FINAL paths. DOCX ZIP CRC, every XML part and python-docx reopen pass; 8 tables/264 bookmarks. PDF reopened by PyMuPDF: **32 pages**. DOCX pagination is **32 pages in the supplied native LibreOffice rendering**, not an invariant in every Word version/font environment. PDF was converted from this same DOCX, not built from separate content. Hashes and per-page raster identities are in the final audit JSON logs. Original source size/SHA-256 checks are performed again at persistence.

## Disclosed exceptions, not an unconditional pass
P01-Q033 remains unresolved. The layout is reference-inspired, not pixel-identical: ragged-right prose, occasional column/page continuations, large individual figures, and boundary whitespace (notably p13). Figure bonds are embedded image content, with editable SVG/source evidence accompanying the editable main document. See `uncertainty_report.md`. These are expressly disclosed; **COMPLETE — ALL ACCEPTANCE CRITERIA PASSED is NOT claimed**. No source omissions or native text loss were detected in the completed checks, but these checks are not a guarantee of chemical correctness or a second independent source certification.

## Evidence
- `logs/final_export_structural_audit.json`
- `logs/final_native_content_audit.json`
- `logs/final_page_visual_audit.json`
- `logs/repeat_audit.json`
- `reviews/`, `assets/source_evidence/`, `diagram_and_asset_inventory.csv`
- Latest checkpoint persistence and remote publication receipts (see manifest).
''')
(D/'README.md').write_text('''# CBSE Class 12 Chemistry — source-based question collection

**COMPLETE WITH DISCLOSED EXCEPTIONS** — 264 occurrences / 8 papers; 263 verified, P01-Q033 unresolved. This is a fresh rebuild; no missing historical extraction was recovered or inherited.

## Open the collection
- **[final_question_collection.docx](final_question_collection.docx)** — editable prose, marks, 8 tables and 135 OMML objects; 264 bookmarks. Scientific figures are embedded images with source/editable SVG assets alongside.
- **[final_question_collection.pdf](final_question_collection.pdf)** — 32 audited pages, converted directly from the same DOCX. DOCX also renders to 32 pages in the recorded native renderer; other applications may repaginate.
- [quality_audit_report.md](quality_audit_report.md) and [uncertainty_report.md](uncertainty_report.md) — required reading for limitations, especially the retained `But-l-ene` glyph in P01-Q033 and non-identical reference pagination.

Original authorities: repository-root `25_Chemistry (1).pdf` (187 pages, content) and `1GUYd-CYM1vPQN71SUa4X2sPvKN9GpCkd4uGqpoqLl4.jpg` (two-column design). Names, sizes and unchanged SHA-256 values: `source_inventory.csv`. No answers or external question text added.

## Evidence and navigation
`question_ledger.csv/json` hold all 264 text/status/provenance rows; `source_to_question_mapping.csv` links source spans to final bookmarks and conservative PDF page ranges. `extraction/compiled_questions.json` plus batch-level headings/shared instructions are required to rebuild complete content. `reviews/` holds fresh source-image comparison receipts. `paper_boundary_report.md`, `extraction_and_ocr_report.md`, `diagram_and_asset_inventory.csv` and `logs/final_*audit.json` document scope and audits. Repeats remain separate; exact-text repeat audit is in `logs/repeat_audit.json`.

## Rebuild (repository root)
Use the project virtual environment with dependencies in `logs/final_export_requirements.lock.txt` (the earlier OCR lock remains separately preserved). Install the native renderer with `npm install --prefix .cache/office-tools @deepseek-ai/libreoffice-kit@0.2.4 --no-audit --no-fund`.

1. `.venv/bin/python scripts/build_collection.py` from this project directory creates `working/question_collection_candidate.docx` and its ordered IR.
2. From repository root: `node CBSE_CHEMISTRY_REBUILD_2026-11-29/scripts/render_docx.mjs INPUT.docx NEW_OUTPUT.pdf`. Existing PDF outputs are deliberately not overwritten.
3. Run `scripts/audit_exports.py ABSOLUTE_PDF_PATH` with the project Python; review every changed output page. Audit output alone does not perform visual review. Run `scripts/audit_native_content.py` to validate final-path text agreement.
4. Do not rerun the interim `update_status.py` or initializer on this final state: they intentionally generate interim reports. Do not run `finalize_reports.py` on an unreviewed or changed candidate; its v7-specific assertions are for this reviewed publication.

## Recovery / persistence
All batches were saved in groups of at most 10 parents. `progress_manifest.json` names the latest checkpoint, paired backup archives and independently verified remote publication evidence. Local archives reside in `backups/` and repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`. **Both locations share a filesystem**; only a verified GitHub push supplies a separately hosted copy. ZIPs are incremental: retain every referenced parent. `scripts/recovery_archive.py ARCHIVE.zip [NEW_DESTINATION]` checks every parent/hash and only restores into a new destination. Final exports, reports, reviews and assets are included; environments, working proofs and recursive backups are excluded. Originals are already tracked in Git and source identity is included in archives.

The pre-final report state is preserved in `checkpoints/pre_final_reports/`; previous checkpoints/receipts and historical recovery artifacts remain untouched. One agent used sequential specialist roles; no delegated agents or cloud writes.
''')
with (D/'extraction_and_ocr_report.md').open('a') as f:f.write('''
## Final phase closure (supersedes the earlier remaining-work paragraph)
All 264 parents across eight papers were freshly extracted/source-compared in sequential batches of at most ten; 263 Verified, one unresolved P01-Q033. Batch reviews include complete alternatives, instructions, marks, visuals/data and source spans; raw OCR was not auto-certified. The text layer was an extraction aid, not a source-fidelity certificate. There is no invented aggregate OCR accuracy percentage. All 8 tables and 30 source graphic occurrences are in the inventory. English questions only; general exam administration, Hindi companion copies and unrelated page furniture excluded.

The final exporter creates native DOCX prose/sub/sup/math/tables/marks plus reviewed scientific figures. Native LibreOffice kit 0.2.4 renders the same DOCX into the 32-page PDF. Full-page export inspection and 264-record reconciliation completed; see final quality/audit logs for exact checks and limitations. The reference two-column design is approximated, not claimed pixel-identical. Final source glyph uncertainty and layout/editability exceptions remain disclosed.
''')
(D/'execution_checkpoint_report.md').write_text('''# Final execution checkpoint

Status: **COMPLETE WITH DISCLOSED EXCEPTIONS**. Extraction/source comparison is complete: 264 / 263 verified / 1 unresolved P01-Q033. No next unextracted parent. Final DOCX/PDF exist at the project root; 32-page native rendering, 32 pages visually reviewed; final paths reopened. All 264 occurrence starts/order/native content reconciled. See quality_audit_report.md, uncertainty_report.md and final audit logs.

Unresolved glyph work may resume only on reliable original-source evidence. Do not silently change `But-l-ene` or mark it verified. Do not rerun extraction initialization or the interim status-report generator. All earlier batches/checkpoints/assets/reviews remain available. Latest paired ZIP chain and independently checked GitHub publication are identified by progress_manifest.json; remote evidence denotes the published content checkpoint before its self-referential receipt commit.

Storage caveat: two archive directories share one sandbox filesystem. Independent storage is GitHub only after the recorded ref check succeeds; no Google Drive/Docs modification has been performed. Final acceptance is not represented as 100% verified or an independent second-person certification.
''')
print('Final reports/ledger mapping written. Source review statuses unchanged.')
