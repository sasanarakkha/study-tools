# Plan: notation conversion

## Architecture Decisions

- One converter, `scripts/convert_notation.py` (`--apply`, `--check`), for all notation changes. The part grouping is copied from courses `kamma/archive/20261202_sandhi-comp-parts-marking/convert_parts.py` and extended for `\>`, `x-` groups and the TSV. It moves to `scripts/archive/` at the end.
- The Anki adapter rewrites `pali` when the TSV is loaded, so the key and the feedback link stay as they are.
- The converter always works from the git HEAD text and leaves a file alone that was edited since, so a second run changes nothing.
- An `x-` group is compared with the words of the page text, a marked group with its whole word; what does not fit is doubtful. Doubtful groups settled by hand are in `SETTLED` in the script.
- `--check` normalises old (git HEAD) and new lines the same way and compares them, so any other change is found.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 | Fast | Sonnet | small, well-specified code changes |
| 2 | Pro | Opus | grouping rules that must not lose or misread data |
| 3 | Fast | Sonnet | run the script and the checks |
| 4 | Fast | Sonnet | mechanical removal and docs |

## Phase 1 — Prepare the readers — *Fast*

- [x] 1.1 dpd-db `scripts/work_with_csv/pat_for_anki.py`: turn `x-`, `-x`, `-x-` (and 2 or 3 hyphens; no `pali` cell has `<b>`) back into `- x`, `- - x`, `- - - x`. Test first.
  → verify: the new test fails before the change and passes after; `test_pat_for_anki.py` passes; the CSV built from the current TSV into the scratchpad is the same as before.
- [x] 1.2 `scripts/fix_pali_tables.py` writes and recognises `Pāḷi`.
  → verify: a new test shows a table with the header `Pāḷi` stays unchanged.
- [x] 1.3 Phase check.
  → verify: ruff, pyright, pyrefly and the touched tests pass in both repos.

## Phase 2 — Converter — *Pro*

- [x] 2.1 Save the baselines to the scratchpad: the Anki CSV, `sbs_check.py` and `verify_key.py` output.
  → verify: the files exist.
- [x] 2.2 Write `scripts/convert_notation.py` and `tests/test_convert_notation.py`.
  → verify: tests pass; `--check` fails on a copy with one changed word.
- [x] 2.3 Dry run; read samples of every change kind, and all doubtful groups.
  → verify: every old form is either converted or on the doubtful list.

## Phase 3 — Convert — *Fast*

- [x] 3.0 Record the owner's decisions of 2026-12-31 in `kamma/audit/decisions.md` (lives in courses): two rows in Many classes, two in patimokkha, and the exception in the Anki row of 2026-12-28.
  → verify: `decisions.py check` exits 0.
- [x] 3.1 Apply to `docs/6-pali-class/` (not `bhikkhu-patimokkha/`).
  → verify: `--check` passes; `sbs_check.py --since HEAD` shows no new issue.
- Approved by the owner on 2026-12-31: the groups in `SETTLED` and the numbering of `theyya`. TSV line 280 `-  theyya` (theft, nt) and line 4471 `- theyya` (thief, masc) are different words. Line 280 becomes `theyya- 2` (Anki key `- theyya 2`), line 4471 keeps its key.
- [x] 3.2 Apply to the TSV, then regenerate with `bash scripts/pat_preprocessing.sh`.
  → verify: `--check` passes; the Anki CSV differs from the baseline only in quote characters in `meaning` and `meaning_lit`, and in the key and feedback link of `theyya 2`; a DOCX build of one page keeps `--`.
- [x] 3.3 Update the open rows in `kamma/audit/units/` that quote a converted text or ask only for this conversion.
  → verify: `verify_rows.py data kamma/audit/units/patimokkha.md` and `verify_rows.py . kamma/audit/units/per-52.md` show no FAIL.
- [x] 3.4 Phase check.
  → verify: `verify_key.py` shows 0 findings; the converter dry run changes nothing.

## Phase 4 — Remove the old support — *Fast*

- [x] 4.1 Remove `\#` from `sbs_sync.py` and both `verify_key.py` (courses files are edited in courses).
  → verify: no `\#` part row in `docs/`; affected tests pass in both repos.
- [x] 4.2 Remove the courses draft, the line in `improvements.md` and the TSV exception in `kamma/edits/guide.md` → Notation on old pages.
  → verify: `grep -rn 'remove-hash-part-support' ` in both repos finds only archived threads.
- [x] 4.3 Move the converter and its test out of use (`scripts/archive/`).
  → verify: affected tests still pass.
- [x] 4.4 Record any further decision the owner makes in this thread in `kamma/audit/decisions.md`.
  → verify: `decisions.py check` exits 0.
- [x] 4.5 (R2) Add the decisions rule to `kamma/workflow.md` in both repos and to `kamma/edits/common.md`.
  → verify: both files have the three points; their lines are gone from `improvements.md`.
- [x] 4.6 Review fixes: `va-` → `-va-` in `apc-key-to-idioms.md`; stale text in `kamma/audit/units/index.md` and `kamma/edits/guide.md`.
  → verify: converter `--check` and `verify_key.py` pass.
- [x] 4.7 Leftover fixes accepted by the owner on 2026-12-31.
  → verify: converter `--check` lists only these places; `verify_key.py` and affected tests pass.

## Leftovers

The owner accepted every suggestion on 2026-12-31 ("sure agree").

- `per-39`, `cātummahārājikā`: part outside its table. Done: table row `-mahārājā + ikā`.
- `''` in place of `"`, 8 places. Done: per-24, per-25, per-40 (5), `apc-key-to-idioms.md`.
- `verify_key.py` accepted `\>`, `ins`, `3`. Done: each is now a finding.
- Typos. Done: per-45 missing space; `perfem.` → `perf.` (6), `nt.instr.s`, `f.instr.s` in the advanced keys and per-11.
- Audit row patimokkha-423. Done: note on depth and Anki key.
- `verify_rows.py` passes without a source file. Saved: `kamma/edits/improvements.md`. Task 3.3 used the root `docs/6-pali-class` for per-52.
- Borderless rows, garbled lines, single quotation marks, parts of `chand'āharaṇañ'ca`. Saved: `kamma/drafts/old-page-leftovers.md`.
- Consonants before a hyphen (`satañ-`). Dropped: "sure agree"; the decision of 2026-12-25 covers it.
- dpd-db `pat_for_anki.py` returns True/False and exits 1 on failure (not in task 1.1). Kept, tested.
- Pyrefly "redundant cast" warnings in that file, three CodeRabbit points on the archived converter, no CodeRabbit run on the courses scripts. Dropped: "sure agree".
