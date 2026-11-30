# Uncertainty and remaining-review report

10 of 264 parent occurrences have been completely compared with source images in this fresh reconstruction (P01 Q1–10). The other 254 ledger rows are inventory-only and need full extraction/review; they are not presumed correct from raw OCR or previous conversation claims. No specific unresolved source ambiguity is currently recorded in the ten reviewed questions. This is not zero remaining work.

## Explicit representation decisions
- Printed answer lines in Q3/Q10 are encoded by underscores in ledger text; final typesetting must render blank rules rather than treat underscore count as literal wording.
- Unicode subscript/superscript characters preserve formula semantics in stored text. Final DOCX/PDF must be checked for font coverage and converted to proper character-position runs as necessary.
- Q6 includes a structured in-flow asset between its stem and “The correct order is”; the plain ledger text alone is not a complete rendering. Use compiled_questions.json/batch JSON plus asset references.
- Raw OCR of Q4 ionic formulas and Q6 inequalities was rejected and corrected by direct source comparison, not chemical inference. Raw results remain preserved.
- No final document locations exist; no exported DOCX/PDF visual checks have occurred.
