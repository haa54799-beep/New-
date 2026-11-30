# Extraction and OCR report — in progress

## Fresh source inspection
- Source PDF: 187 pages; PDF 1.7, producer pypdf, no encryption.
- Four observed page sizes (points): 523.4400 × 693.3600; 552.7560 × 765.3540; 595.2756 × 841.8898; 595.3200 × 841.9200.
- Pages 1–48 have no selectable text. Pages 49–187 have nonempty text layers; nonempty is not a reliability certificate.
- Bilingual English/Hindi companion question pages and bilingual covers. English-only question records exclude Hindi duplicates. Custom-font Hindi in later papers includes private-use/control-code glyphs; script character counts alone cannot classify page language.
- First two papers are clean rendered scans but small scientific signs are vulnerable to OCR damage. Original scans remain authority.

## Methods and saved outputs
`inventory_pdf.py` writes per-page selectable text, page dimensions/character/image counts, metadata, and boundary signals. `ocr_scanned_pages.py` sequentially rendered all 48 scan-only pages at scale 2 (144 dpi) and ran package-bundled RapidOCR ONNX models; bounding boxes, confidence, raw OCR and render hashes are saved. This raw page OCR is NOT question extraction or verification. For scientific ambiguities use higher-resolution source crops and direct visual comparison.

No text/OCR agreement measurement is possible on pages 1–48 because selectable text is empty. Text-layer scientific OCR cross-checks for later pages remain pending. OCR of Hindi using these bundled models is unreliable and not used as English content. Raw OCR demonstrably damages P01 Q4 ionic charges and P01 Q6 option inequalities, and confuses 0/O and structure labels. These must not be accepted automatically.

## Tooling issue and resolution
The first OCR start failed because opencv-python required unavailable libGL.so.1. No extraction result from that failed start was counted. Replaced it with opencv-python-headless; the sequential OCR run then completed pages 1–48 successfully. Exact installed versions are in `logs/requirements.lock.txt`; `logs/scanned_page_ocr.log` records completed page processing.

## Layout image inspection
The reference depicts a textbook page: two justified columns, bold centered section headings spanning the page, an italic section descriptor, hanging question numbers, indented options/subparts, right-aligned marks, and figures within the column flow. It is not a Chemistry content authority. Preserve actual Chemistry section headings/labels and question-specific instructions rather than copying the reference's Mathematics wording or timing values. Layout measurements and final DOCX/PDF rendering remain pending.

## Remaining work
Extract and visually compare every question in batches of at most 10, including parts/ORs/case text/data/marks. Build and verify scientific assets. Complete alternate extraction checks for unreliable selectable text. Then publish and visually audit mandatory final DOCX/PDF. No final files exist now.

## Final phase closure (supersedes the earlier remaining-work paragraph)
All 264 parents across eight papers were freshly extracted/source-compared in sequential batches of at most ten; 263 Verified, one unresolved P01-Q033. Batch reviews include complete alternatives, instructions, marks, visuals/data and source spans; raw OCR was not auto-certified. The text layer was an extraction aid, not a source-fidelity certificate. There is no invented aggregate OCR accuracy percentage. All 8 tables and 30 source graphic occurrences are in the inventory. English questions only; general exam administration, Hindi companion copies and unrelated page furniture excluded.

The final exporter creates native DOCX prose/sub/sup/math/tables/marks plus reviewed scientific figures. Native LibreOffice kit 0.2.4 renders the same DOCX into the 32-page PDF. Full-page export inspection and 264-record reconciliation completed; see final quality/audit logs for exact checks and limitations. The reference two-column design is approximated, not claimed pixel-identical. Final source glyph uncertainty and layout/editability exceptions remain disclosed.
