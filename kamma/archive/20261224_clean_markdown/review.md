## Thread
- **ID:** 20261224_clean_markdown (issue #27)
- **Objective:** write table line breaks as ` / ` instead of `<br>`, and share scripts with dpd-pali-courses.

## Files Changed
- `docs/` (32 files): table `<br>` → ` / `, plus the edits in spec decisions 3–6
- `tools/markup_hook.py`, `tools/clean_markup.py` (link), `mkdocs.yaml`, both workflows: web rendering
- `scripts/generate_pdfs.py`, `scripts/generate_docx.py`: PDF and DOCX line breaks
- `scripts/verify_pdf_content.py` (link), `pyproject.toml`, `uv.lock`: PDF word check
- `scripts/archive/convert_table_br.py`, `AGENTS.md`, `README.md`, `kamma/tech.md`, `kamma/edits/guide.md`, `kamma/draft/`
- dpd-pali-courses: `verify_roots.py`, `verify_pdf_content.py`, `tools/markup_hook.py`, `AGENTS.md`, `README.md`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `verify_pdf_content.py` | fuzzy fallback accepted any word in a long PDF | the check could not fail | fixed for one-PDF mode |
| 2 | minor | `generate_pdfs.py` | the stacking step had no test | removing it broke nothing | `read_source` helper and test |
| 3 | minor | `README.md` | setup did not mention the sibling repo | standalone build fails | setup note |
| 4 | minor | `kamma/edits/guide.md` | new rule not linked | AGENTS.md requires the link | bullet added |
| 5 | minor | courses `tools/markup_hook.py` | "change both" note on one side only | project rule | comment added |
| 6 | nit | `AGENTS.md` | rule says ` / or / `, sources also use ` / (or) / ` | wording | left |
| 7 | nit | `clean_markup.py` | also stacks rows inside code fences | no such row in scope | left |

## Fixes Applied
- Findings 1–5. Deviation for finding 1 recorded in plan 4.5 and spec.

## Test Evidence
- `uv run pytest tests/test_*.py` (all study-tools test files, after fixes) → 302 passed
- courses `tests/test_verify_pdf_content.py`, `tests/test_verify_roots.py` → 34 passed
- ruff, pyright, pyrefly on the files changed by the fixes → clean
- `uv run mkdocs build` → pass
- strict PDF check, fresh PDFs: `suttas` 0 missing; `sbs-per-analysis` 187 (all `pubbakicca-analysis.md`); Pātimokkha 1 (`index.md`)
- independent review (Opus): all changed docs files against HEAD, no words lost; web, PDF, DOCX and verifiers compared with HEAD
- CodeRabbit: ran once (tracked study-tools files only); its valid points are in findings 3 and 6

## Not Verified
- PDF and DOCX pages were not inspected by eye by the agent; the owner approved the look before these fixes, which do not change the output.
- The CI workflows were not run. CodeRabbit was not rerun after the fixes.
- The course volumes mode of `verify_pdf_content.py` is still lenient and can miss real losses.
- `pubbakicca-analysis.md` is absent from the `sbs-per-analysis` PDF and DOCX (older than this thread; owner to decide).

## Verdict
PASSED
- Review date: 2026-12-24
- Reviewer: independent Opus subagent; fixes by the implementing session (Sonnet 5.6)
