## Thread
- **ID:** 20261231_root_marks
- **Objective:** write the root group as `√gam 1 a`, without DPD's marks, on the two pages that still had them, and write the rule down

## Files Changed
- `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md`: 224 marks to spaces, `ummaggaṃ` row corrected
- `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md`: 25 marks to spaces
- `kamma/audit/sutta-audit/sutta-audit.md`: two solved rows removed, counts and quoted roots corrected
- `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`: two rows on `√dis` that asked for a wrong change removed, counts corrected
- `kamma/tech.md`: note on the PDF workaround removed
- `scripts/generate_pdfs.py`: PDF workaround removed
- `tests/test_stacked_cells_output.py`: test of the workaround removed
- `tests/test_verify_key.py`: two examples in the new form
- `kamma/drafts/root-marks-old-pages.md`: deleted, used up
- `kamma/edits/common.md` (dpd-pali-courses): rule "No root marks"
- `kamma/edits/history/20261231_02_root_marks.md`: edit history (ignored by git)

## Request lines
- R1 met, R2 met, R3 met (the decision of 2026-11-29 already covers study-tools)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | nit | `tests/test_verify_key.py` | two examples in the old form | the form is now forbidden | write `√kar 7`, `√gam 1` |
| 2 | nit | `sbs-per-analysis-review-by-chant.md`, two `√dis` rows | ask for `√dis 2 a` | their own note says `1` is correct; older than this thread | remove both rows |
| 3 | nit | `decisions.md`, row 2026-11-29 "root cells" | rule now also in `common.md` | the header says such rules are not repeated | drop at the next maintenance |

CodeRabbit gave one finding (other POS and construction values changed). Rejected: compared with HEAD, only the marks and the `ummaggaṃ` row differ.

## Fixes Applied
- Findings 1 and 2, accepted by the owner. Finding 3: the row stays

## Test Evidence
- `scripts/verify_key.py` (scope: all word tables and the TSV) → pass
- `test_stacked_cells_output.py`, `test_generate_pdfs.py`, `test_verify_key.py` (scope: these three files, 124 tests) → pass
- `verify_roots.py` (scope: `suttas`, `sbs-per-analysis`) → no unknown root, 3 older false alarms
- `sbs_check.py --since bb41d3e8` (scope: both pages) → 0 issues
- `generate_pdfs.py suttas`, text read from the PDF → 224 roots as `√x 1`, no marks
- pre-commit hooks on the changed files → pass

## Not Verified
- The full test suite was not run (owner's rule).
- Readers of the marks outside this repo: only the `.py` and `.sh` files of dpd-db were searched; none reads these pages.
- The sbs-per-analysis PDF was not rebuilt; it uses the same code as the suttas PDF.

## Verdict
PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent, CodeRabbit
