## Thread
- **ID:** 20261228_shared_audit_skill
- **Objective:** Give study-tools the full audit skill, name it `audit` in both repos, and make both skills follow one set of rules.

C = dpd-pali-courses, S = study-tools.

## Files Changed
- C `.claude/skills/audit/`, `.claude/agents/audit-*.md`: skill renamed, wording fits both repos
- C `kamma/edits/common.md`, `kamma/audit/audit-guide.md`: general rules moved in, maintenance step "Place of the rules"
- C `kamma/edits/guide.md`, `kamma/audit/guide.md`, `AGENTS.md`, `README.md`, `kamma/tech.md`, `improvements.md`: pointers, new name
- C `kamma/audit/decisions.md`: one file for both repos, eight decisions of 2026-12-28
- C `kamma/edits/scripts/decisions.py`, `tests/test_decisions.py`: unit files and names of S
- S `.claude/`, `.gitignore`, `kamma/audit/decisions.md`: skills tracked; agents and decisions linked
- S `kamma/audit/guide.md`, `units/index.md`, `units/per-52.md`: local guide, index, trial audit
- S `sbs-per-analysis-review-by-chant.md`: chant 52 moved out
- S `kamma/edits/guide.md`, `AGENTS.md`, `README.md`, `kamma/tech.md`, `kamma/drafts/`: new setup
- S `scripts/verify_key.py`, `scripts/generate_docx.py` and their tests: hyphen forms of parts

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | blocking | S `scripts/generate_docx.py`, `HYPHEN_RUN_RE` | It also escaped separator rows `\| :--- \|`: 499 rows, all 236 Pātimokkha pages, and no word part | pandoc then sees no table: 25 sampled pages went from 124 tables to 0 | `:` excluded in the pattern; test added |
| 2 | major | S `kamma/edits/guide.md` → Notation on old pages | It asked for hyphens in touched TSV part rows now, but `pat_for_anki.py` cannot read them yet (found by CodeRabbit, confirmed in dpd-db) | A changed `pali` cell deletes the Anki note and its review history; the decision of 2026-12-28 puts the adapter first | Exception for the TSV until the adapter exists |
| 3 | minor | `plan.md` → 3.3 | It did not say that C `kamma/tech.md` mixes this thread with another one | The commit could take in another session's work | Named in Leftovers |
| 4 | minor | C `scripts/generate_docx.py` | Same pattern as finding 1; no page in C has such a row | Harmless now | Not changed: sibling script, in use by another thread; in Leftovers |

CodeRabbit also asked whether `verify_key.py` accepts the new tags: it does (13 tags tried; a false one is reported).

## Fixes Applied
- Findings 1, 2 and 3. Finding 4 is a draft in C: `kamma/drafts/docx-separator-rows.md`.

## Test Evidence
- S `pytest` `test_verify_key.py`, `test_generate_docx.py`, `test_sbs_check.py` → 136 passed; the new test failed before the fix
- C `pytest tests/test_decisions.py` → 42 passed
- ruff, pyright, pyrefly on the changed Python files of both repos → pass
- `escape_part_hyphens` over all 466 pages of S → no line changes; the combined Markdown of the three DOCX folders is the same with and without the step
- Real DOCX build, whole Pātimokkha folder → 500 tables (one is a test table); small page → `brahma--`, `---samudaya` kept
- `verify_key.py` (default run, all material) → exit 0 in both; in S the same output as before the thread
- `decisions.py check` → exit 0 in both; `find natthi` works in S
- `verify_rows.py` on `per-52.md` → 46 OK, 0 FAIL; old rows 13 taken over + 1 dropped = 14 deleted
- Index of S: 133 links, none broken; only the three index pages have no unit
- No broken link in S; `course-audit` only in this thread's own files; no change in `docs/` or `data/`
- This new session lists the skill `audit` and both agents
- CodeRabbit: tracked changes of S → 2 findings (above); C `kamma/edits/scripts` → none

## Not Verified
- The apply modes and "Audit all" were never run in S (line in `improvements.md`).
- Whether the 27 rows of `per-52.md` are right in content was not judged; only excerpts and counts.
- Not seen by CodeRabbit: new files of S (one belongs to another session) and the guides of C. The agent read them, except the long rows of `decisions.md` and the rows of `per-52.md`.
- The `--dpd` run was not repeated.
- R1, R2, R4 to R6, R8, R9: met. R3 and R7: met for the rules and for per-52; the re-audit of the other units is its own work, as the spec says.

## Verdict
PASSED
- Review date: 2026-12-29
- Reviewer: Claude Code, new session, with CodeRabbit; model: Opus 5.6
- Independence: full (separate context); fixes 1 to 3 were made and checked by the reviewer
