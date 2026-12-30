# Spec: PDF and DOCX leftovers

> **Approved 2026-12-30:** fix items 1 and 3; item 2 is dropped by the owner.

Open items from `20260520_pdf_docx_pali_class` (review of 2026-12-30) and `20260619_pdf_docx_improvement_loop`, both archived in `kamma/archive/`. Found by that review; not re-checked at finalize.

1. **Clipped text is not detected.** `scripts/verify_pdf_content.py` also reads text outside the page, so it passes a PDF whose tables are cut off. Confidence 9/10: the loss in the old PDFs was found only with a widened page box.
2. **DOCX navigation is broken.** `scripts/generate_docx.py`: 315 different table of contents links in `bhikkhu-patimokkha.docx` and 37 link texts in `suttas.docx` go nowhere, and the website navigation line is still printed. No DOCX was opened in Word or LibreOffice. DOCX is disabled in CI since 2026-06-27, so this matters only if it is switched on again. Confidence 8/10: counted before the last fixes to the generator.
3. **One dead PDF link.** `sbs-per-analysis.pdf`: the link to the index page `sbs-per-analysis.md` goes nowhere. Source page: `docs/2-sbs-book.md`. Confidence 8/10.
