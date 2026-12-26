## Thread
- **ID:** 20260425_rewrite_english
- **Objective:** Create an interactive CLI script that improves English prose in `docs/` markdown files using OpenRouter AI, while preserving all Pāḷi terms and Buddhist vocabulary exactly as-is.

## Files Changed
- `scripts/rewrite_english.py` — Interactive AI-assisted English rewriting script using OpenRouter with Pāḷi term preservation and single-key UX.
- `pyproject.toml` — Added python-dotenv dependency.
- `README.md` — Registered script in Script Registry section.
- `AGENTS.md` — Added coding standard for `tools.printer` usage.

## Findings

| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | bug | `scripts/rewrite_english.py` | `TypeError: Printer.cyan_tmr()` missing argument | Imported class instead of instance | Fixed to use `from tools.printer import printer as pr` |
| 2 | tweak | `scripts/rewrite_english.py` | Prompt required `Enter` for every choice | Slow for high-volume editing | Implemented `get_key()` for single-key immediate reaction |

## Verdict
**PASSED** — UI is fine-tuned for high-speed use.

## Test Evidence
- `python3 -m py_compile scripts/rewrite_english.py` → ✓ No syntax errors
- `ls -la scripts/rewrite_english.py` → `-rwxr-xr-x` (executable) ✓
- `uv run scripts/rewrite_english.py --help` → Usage displayed ✓
- `grep python-dotenv pyproject.toml` → ✓ Dependency present
- E2E test on `docs/1-pre-pali-study.md` → ✓ Headings skipped, code blocks skipped, Pāḷi terms preserved, changes persisted correctly
- `git diff docs/1-pre-pali-study.md` → ✓ Only accepted paragraph differed

## Verdict
**PASSED** — Thread is ready for `/kamma:4-finalize`.

- Review date: 2026-04-25
- Reviewer: Claude Code (Haiku 4.5)
- Status: All spec requirements met. Interactive flow, Pāḷi preservation, file persistence, and model selection all working correctly.
