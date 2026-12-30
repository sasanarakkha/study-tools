## Thread
- **ID:** 20261112_website_audit
- **Objective:** audit the website's English and structure (issue #19) and fix what the owner approves.

## Files Changed
- `docs/` (10 pages), `mkdocs.yaml`: approved findings, Tamil page renamed, `atth-hoti.md` removed
- `AGENTS.md`, dpd-db `AGENTS.md` and `kamma/upstream_sync/registry.json`: connection between the two repos
- `README.md`: `--report` option
- `kamma/audit/site-audit/site-audit.md`: closed, with a section on how to repeat the audit

## Findings
| # | Severity | Location | What | Why | Fix |
|---|---|---|---|---|---|
| 1 | major | both `AGENTS.md` | dpd-db `for_release.py` was said to hold the same release names | two names differ, and it belongs to an unused upload path | corrected |
| 2 | minor | both `AGENTS.md` | two decks are not copied by any script | reader would expect them to be | stated |
| 3 | minor | dpd-db `registry.json` | new section not listed | dpd-db rule | added |
| 4 | minor | plan 4.1 | no guide for repeating the site audit | lessons would be lost | written in `site-audit.md` |
| 5 | nit | `handoff.md` | stale next steps | misleading | replaced |
| 6 | nit | `site-audit.md` | "uncommitted" goes stale | misleading | removed |
| 7 | nit | `ru-test.md` | stray comma | grammar | removed |

CodeRabbit (17 files, before these fixes): no findings.

## Fixes Applied
- All seven.

## Test Evidence
- `uv run pytest tests/test_grammar_check.py -q` (this file only): 4 passed
- `uv run mkdocs build` (whole site): succeeds, 0 warnings
- Pāḷi word comparison (every changed page): only the new label "Pāli" added
- `grammar_check.py --report` (one test file): works without prompts
- dpd-db `validate_registry.py`: passes

## Not Verified
- No dpd-db script was run; the claims about them come from reading the source.
- The Internet Archive copy was downloaded in part (3 MB, a real PDF), not opened as a whole.

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: independent subagent, model: Sonnet; fixes checked by the implementing session
- Independence: full (separate context) for the review, reduced for the fixes
