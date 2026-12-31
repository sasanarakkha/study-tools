## Thread
- **ID:** 20261229_notation_conversion
- **Objective:** convert the old notation on the pali-class pages and in the Pātimokkha TSV by script, and remove the old `\#` support.

## Files Changed
study-tools
- `docs/6-pali-class/` — 143 pages converted, 168 pages in `bhikkhu-patimokkha/` regenerated
- `data/patimokkha_word_by_word.tsv` — converted
- `kamma/audit/units/index.md`, `patimokkha.md`, `per-52.md` — quotes in the new notation; two finished rows removed; order of the work updated
- `kamma/edits/guide.md` — TSV exception removed, old-notation rule updated
- `kamma/workflow.md` — decisions rule (R2)
- `kamma/drafts/old-page-leftovers.md` — new draft
- `scripts/fix_pali_tables.py`, `tests/test_fix_pali_tables.py` — header `Pāḷi`
- `scripts/verify_key.py`, `tests/test_verify_key.py` — `\#` support removed; old notation is reported
- `scripts/archive/convert_notation.py`, `tests/test_convert_notation.py` — the converter and its tests

dpd-pali-courses
- `kamma/audit/decisions.md` — four decisions, one exception noted
- `kamma/edits/common.md`, `kamma/workflow.md` — decisions rule (R2)
- `kamma/edits/improvements.md` — finished line removed, one line added
- `kamma/edits/scripts/sbs_sync.py`, `verify_key.py`, `tests/test_sbs_sync.py`, `tests/test_verify_key.py` — `\#` support removed
- `kamma/drafts/remove-hash-part-support.md` — deleted, done here

dpd-db
- `scripts/work_with_csv/pat_for_anki.py`, `tests/scripts/work_with_csv/test_pat_for_anki.py` — hyphens back to `- word` for the Anki key

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `apc-key-to-idioms.md`, AN 8.54 | middle part written `va-` | wrong side | `-va-`, fixed |
| 2 | minor | `per-39`, `cātummahārājikā` | a `\>` part stands outside its table (older than this thread) | not listed | in Leftovers |
| 3 | minor | `units/index.md`, `edits/guide.md` | still described the conversion as not done | misleads the next audit | fixed |
| 4 | nit | `units/patimokkha.md`, row 423 | proposal changed from depth 1 to depth 2 | the Anki key differs | in Leftovers |
| 5 | nit | `spec.md`, `plan.md` | R2 had no work item | traceability | fixed |
| 6 | nit | dpd-db `pat_for_anki.py` | returns True/False, exits 1 on failure; not in the plan | undocumented | in Leftovers |
| 7 | nit | several pages | two single quotes `''` in place of `"` | quotation rule | in Leftovers |
| 8 | minor | archived converter | three CodeRabbit points | one-off script; pages not affected | not fixed, in Leftovers |

## Fixes Applied
- Findings 1, 3 and 5.
- After the owner's answer: findings 2, 4 (note) and 7; seven typos; `verify_key.py` now reports `\>`, `\#`, `ins` and `3`. 18 lines on 9 pages differ from the pure conversion, all listed by `--check`.

## Test Evidence
- Reviewer's own comparison with HEAD, without the converter (all 311 pages and the TSV) → one difference beyond notation, the approved `theyya- 2`; it caught planted errors
- `convert_notation.py --check` after the fixes (146 files) → pass
- `sbs_check.py --since HEAD` (per pages and suttas, before the fixes) → no new issue
- `verify_key.py` (whole project) → exit 0
- Hyphen sides and depth: about 125 groups read, all 2,272 runs scanned → only finding 1
- Anki CSV before and after (2,089 lines) → only quote marks, and key and link of `theyya 2`
- `verify_rows.py` → patimokkha 774 OK, per-52 42 OK, 0 FAIL
- Affected test files → study-tools 167, courses 117, dpd-db 25 passed
- DOCX of one page (mn-107) → all 53 words with `--` kept

## Not Verified
- CodeRabbit did not run on the courses scripts (review limit) or on `docs/` and the tests.
- No full site, PDF or DOCX build; no full test suite (owner runs it).
- The real Anki update was not run.
- The fixes made after the review were checked by the implementing session only.

## Verdict
PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent, model: Opus; fixes by the implementing session
- Independence: full (separate context) for the review; the fixes were checked by the implementing session only
