## Thread
- **ID:** 20260425_rewrite_english
- **Objective:** Create interactive CLI scripts for AI-assisted English rewriting (`rewrite_english.py`) and offline grammar checking (`grammar_check.py`) for markdown files, with full Pāḷi term preservation.

## Files Changed
- `scripts/rewrite_english.py` — New: interactive OpenRouter-backed rewriter with single-key UX, session state, model fallback
- `scripts/grammar_check.py` — New: offline LanguageTool grammar/spelling checker with Pāḷi filtering and exception list
- `pyproject.toml` — Added `python-dotenv` and `language-tool-python` dependencies
- `README.md` — Script Registry entries + External Requirements section for Java/OpenRouter
- `AGENTS.md` — Python Coding Standards section added (was corrupted; fixed in this review)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `AGENTS.md:28` | Python Coding Standards appended as single line with literal `\n` escape chars | Corrupts agent instructions; section rendered as flat text | Fixed: replaced with real newlines |
| 2 | minor | `README.md:72` | Wrong note "Requires OPENROUTER_API_KEY … Use --test" placed under `grammar_check.py` | grammar_check is offline; note belongs only to rewrite_english | Fixed: note removed from grammar_check entry |
| 3 | minor | `grammar_check.py:202` | `[s]kip` added to in-memory `exceptions` set; subsequent `[e]xception` press persists all session skips to disk | Session skips silently become permanent exceptions | Fixed: separate `session_skips` set; not written to disk |
| 4 | nit | `rewrite_english.py:273` | `sys.argv[-1]` as target fails if `--test`/`-t` is last arg | UX edge case | Not fixed (deferred — low likelihood, easy to document) |

## Fixes Applied
- AGENTS.md: restored Python Coding Standards as proper markdown section
- README.md: removed erroneous OpenRouter note from grammar_check.py entry
- grammar_check.py: `[s]kip` now uses isolated `session_skips` set; never written to disk

## Test Evidence
- `python3 -m py_compile scripts/rewrite_english.py` → OK
- `python3 -m py_compile scripts/grammar_check.py` → OK (post-fix)
- `ls -la scripts/rewrite_english.py scripts/grammar_check.py` → `-rwxr-xr-x` both ✓
- `grep "python-dotenv\|language-tool-python" pyproject.toml` → both dependencies present ✓
- AGENTS.md line 29: `## Python Coding Standards` renders as proper heading ✓
- README.md: grammar_check entry no longer references OpenRouter ✓
- Prior Haiku self-review (handoff.md): E2E test on `docs/1-pre-pali-study.md` passed; Pāḷi terms preserved; headings/code blocks skipped; state persistence confirmed

## Verdict
PASSED
- Review date: 2026-04-25
- Reviewer: Claude Sonnet 4.6 (independent of implementation agent)
- Notes: All blocking/major findings fixed. Nit (arg parsing edge case) deferred.
