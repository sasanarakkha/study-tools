## Thread
- **ID:** 20261114_patimokkha_english
- **Objective:** Export an English-only Bhikkhu Pātimokkha from `data/patimokkha_word_by_word.tsv` as Markdown and DOCX.

## Files Changed
- `scripts/extract_patimokkha_english.py` — new export script; reuses `load_data`, `get_pages`, `normalize_cell`, `strip_anki_number` from `generate_patimokkha.py`.
- `tests/test_patimokkha_english.py` — new 8-test suite (counts, labels, headings, full text cross-check, missing-abbrev error, CLI/DOCX, DOCX fidelity).
- `README.md` — script registry entry (usage + output paths).
- `kamma/threads/20261114_patimokkha_english/spec.md` — corrected the TSV row count (logical rows vs physical lines).
- `kamma/threads/20261114_patimokkha_english/plan.md` — recorded the review fix and updated test counts.

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `scripts/extract_patimokkha_english.py:105` | Pandoc's default `smart` extension rewrote straight quotes to curly quotes in the DOCX. 105 of 236 paragraphs differed from the Markdown (245 quote substitutions; `"`→`“”`, `'`→`‘’`), contradicting the spec's "text is reproduced verbatim" assumption. | The DOCX is the owner-facing deliverable; the Markdown/website use the TSV's straight quotes. | Passed `format="markdown-smart"` to `pypandoc.convert_file`; added `test_docx_text_matches_the_markdown`, which compares every DOCX paragraph to its Markdown block. |
| 2 | nit | `spec.md:11` | The spec called the TSV "6918 data rows"; that is the physical-line count. The file parses to 6,767 logical rows because 142 rows contain embedded newlines. | Future agents would mis-state the dataset size and could misjudge a parser change. | Corrected the spec to 6,767 logical rows / 6,918 physical lines. |

No other findings.

## Fixes Applied
- Disabled Pandoc smart punctuation; regenerated `output/docs/patimokkha_english.{md,docx}`. DOCX and Markdown text are now identical.
- Added the full-fidelity DOCX test (8th test) so future conversion changes cannot silently rewrite text.
- Corrected the row count in `spec.md` (6,767 logical rows; 6,918 physical lines).
- Updated `plan.md` Phase 2 to record the `markdown-smart` choice and the new counts.

## Test Evidence
- `uv run pytest tests/test_patimokkha_english.py -v` (scope: full real TSV — 6,767 parsed rows / 236 runs — and all 236 website pages) → 8 passed.
- `uv run pytest tests/ -q` (scope: whole project test suite) → 45 passed.
- `uv run ruff check --fix` + `uv run ruff format` on both changed files (scope: both files) → clean.
- `uv run pyright` on both changed files (scope: both files) → 0 errors, 0 warnings.
- `uv run --with pyrefly pyrefly check --min-severity warn` on both changed files (scope: both files) → 0 diagnostics.
- `uv run python scripts/extract_patimokkha_english.py` (real run) → 9 headings, 236 paragraphs, 220 labelled; DOCX has 246 paragraphs and lines up exactly with the Markdown.
- `git diff --quiet scripts/generate_patimokkha.py` → unchanged, as the plan required.
- `coderabbit review --agent` (scope: README.md + an unrelated deleted file only; untracked new files were not reviewed; retry reused the same review) → 0 findings, but no coverage of the implementation.

## Not Verified
- Owner's visual sign-off of `output/docs/patimokkha_english.docx` — plan Phase 2 still says pending. A `.~lock.patimokkha_english.docx#` file shows it was opened, but no confirmation is recorded.
- Word/LibreOffice rendering itself; only paragraph text and heading styles were checked via `python-docx`.
- No test asserts every paragraph body is non-empty; a manual check found all 236 non-empty.
- CodeRabbit did not inspect the new script or test because they are untracked.

## Verdict
PASSED
- Review date: 2026-11-14
- Reviewer: DeepSeek V4.1 Flash (fresh session; independent of implementation)
