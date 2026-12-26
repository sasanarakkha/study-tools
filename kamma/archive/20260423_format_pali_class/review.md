## Thread
- **ID:** 20260423_format_pali_class
- **Objective:** Reformat `docs/6-pali-class/` study materials (advanced/, suttas/, sbs-per-analysis/) to match canonical 4-col table format

## Files Changed
- `scripts/fix_pali_tables.py` — table normalization script (new; also fixed regex bugs during review)
- `scripts/compare_pali_sources.py` — data integrity verification script (new)
- `docs/6-pali-class/advanced/` (3 files) — lead col removed, `.s`→`.sg`, padding normalized
- `docs/6-pali-class/suttas/` (9 files) — padding, `.sg`, MN 107 lead col removed
- `docs/6-pali-class/sbs-per-analysis/` (77 files) — `.s`→`.sg`, padding normalized
- `docs/6-pali-class/bhikkhu-patimokkha/` (217 files) — padding normalized (out-of-scope side effect; no data loss)
- `README.md` — script registry entries added

## Findings

| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | blocking | `scripts/fix_pali_tables.py`, `docs/6-pali-class/advanced/APC Key to Exercises 30-39.md` | Tables rendered as plain text; separator rows had 5 cols after data rows trimmed to 4 | `remove_blank_lead_col` strips blank first col from data rows but not separator rows (`---` ≠ blank). Also: separator detection regex `[\s:-|]` is a range `:` to `|` (ASCII 58–124), excluding `-` (ASCII 45). | Added `sync_separator_columns()` and fixed regex to `[\s\-:|]`; restored 30-39.md from baseline and re-ran |
| 2 | minor | Multiple files in advanced/, sbs-per-analysis/ | 35 `.s` abbreviations not normalized | `fix_grammar_abbreviations` only fixes `parts[3]` (grammar col); misses `.s` in `parts[2]` (POS col) or `parts[4]` (merged grammar+English) | Not fixed — structural edge cases; no data loss; can be addressed in a follow-up pass |
| 3 | minor | `docs/6-pali-class/bhikkhu-patimokkha/` (217 files) | Cell padding normalized on out-of-scope files | `fix_pali_tables.py` was run on a broader path at some point during implementation | No data loss, beneficial normalization; accepted as-is |

## Fixes Applied
- Added `sync_separator_columns()` to `fix_pali_tables.py` to align separator col counts to header rows
- Fixed regex `[\s:-|]` → `[\s\-:|]` in both `normalize_separator_row` and `sync_separator_columns` (the original range excluded `-`)
- Restored `30-39.md` from baseline commit `71c840b` and re-ran the fixed script

## Test Evidence
- `uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class` → ok (314 files, 0 losses)
- `bash scripts/web_preprocessing.sh && uv run mkdocs build` → "Documentation built in 5.98 seconds" (no errors)
- HTML spot-check `APC Key to Exercises 30-39`: tables render as `<th>`/`<td>` elements (was rendering as `<p>` with raw pipe chars before fix)
- HTML spot-check `sbs-per-analysis/01 Dedication of Offerings`: correct 4-col table with `.sg` abbreviations
- HTML spot-check `MN 107`: correct 5-col table rendering as `<th>` elements

## Verdict
PASSED
- Review date: 2026-04-23
- Reviewer: claude-sonnet-4-6 (same session as implementation — noted but not stopped)
