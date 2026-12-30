## Thread
- **ID:** 20260520_pdf_docx_pali_class
- **Objective:** Generate PDF and DOCX files for three pali-class folders, with SBS branding, and publish them to the latest release.

## Files Changed
By the thread (2026-05 and 06, changed since by the loop thread and others):
- `scripts/generate_pdfs.py`, `scripts/generate_docx.py` — the generators
- `identity/sbs-pdf*.css`, `identity/fonts/` — print styles and the Inter font
- `.github/workflows/generate_documents.yaml` — builds the PDFs and uploads them

By this review (not committed): both generators, `identity/sbs-pdf-extra.css`, `tests/test_generate_pdfs.py`, `kamma/tech.md`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | blocking | `identity/sbs-pdf-extra.css` | Tables wider than portrait A4 | Text cut off on 299 of 502 pages (`bhikkhu-patimokkha`) and 26 of 903 (`suttas`) | Fixed: both landscape |
| 2 | major | `get_markdown_files()`, both scripts | A "next" link was read as a child page, then the chapter was added again | 8 chapter pages twice, 102 extra PDF pages | Fixed |
| 3 | minor | `generate_pdfs.py` `clean_markdown_content` | Website navigation line printed | Spec says removed; 329 dead "index" links | Fixed, PDF only |
| 4 | minor | `generate_docx.py` | `pr.warning` does not exist | Crash when Pandoc is missing | Fixed: `pr.amber` |
| 5 | nit | `generate_pdfs.py` | `SBS_FOLDERS` unused | Dead code | Removed |
| 6 | minor | `generate_docx.py` | Many table of contents links go nowhere | Broken navigation in DOCX | Deferred: DOCX is disabled in CI; in Leftovers |
| 7 | nit | `tests/test_generate_pdfs.py` | CodeRabbit: the import may download Pandoc | Only without Pandoc | Skipped: `test_generate_docx.py` already imports it |

## Fixes Applied
- Findings 1 to 5. The owner approved 1 (landscape) and 3 on 2026-12-30.

## Test Evidence
- `generate_pdfs.py` (all three folders, full build) → pass: 525, 484 and 1007 pages
- `generate_docx.py` (all three before the fixes; only `suttas` after) → pass
- Text beyond the page edge (every page of all three PDFs, page box widened) → 0 words; the same check finds the loss in the old PDFs
- `verify_pdf_content.py` (each PDF against its folder) → `suttas` ok; the other two report only the exceptions named in the README
- `uv run pytest tests/test_generate_pdfs.py tests/test_generate_docx.py tests/test_stacked_cells_output.py` → 13 passed; both new tests failed before their fix
- ruff, pyright, pyrefly on the 3 changed Python files → pass
- CodeRabbit: committed changes in `scripts/` since 4415f31c → 0 findings; uncommitted fixes → finding 7
- GitHub Action: manual run of 2026-07-02 passed; the three PDF downloads return 200

## Not Verified
- Waiting for the user: is the look of the three final PDFs in `output/pdf/` right? The owner approved landscape, but not these files. Required before finalize (`kamma/workflow.md` → Visual sign-off).
- The workflow has not run with these fixes. The release has the old PDFs until the push.
- Only about 10 PDF pages were looked at. No DOCX file was opened in Word or LibreOffice.
- The spec has no numbered request lines, so it was checked as a whole.

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: Claude Code, model: Claude Opus 5.6
- Independence: full for the thread (separate context); the fixes were checked by the same session that made them
