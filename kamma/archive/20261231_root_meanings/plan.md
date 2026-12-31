# Plan: bring root meanings in line with DPD

## Architecture Decisions

- The checker's fresh report is the source, not the draft's table (counts have moved).
- Match by root + current meaning; use the word only for the pairs that need it.
- Replace the cell in the raw text: `csv.writer` would reformat the file.
- One-time script, archived after use. No new test for the script: `verify_roots.py` and the cell comparison check the result.
- Phases 1 and 2 are run by one Sonnet subagent (owner, 2026-12-31); the main session checks and reviews.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 Pātimokkha | Fast | Sonnet | Exact list, mechanical edit |
| 2 mn-107 and records | Fast | Sonnet | 10 exact edits |

## Phase 1 — Pātimokkha — *Fast*

- [x] 1.1 Write `scripts/fix_root_meanings.py`: read the checker's report, add the owner decisions, and stop if a pair or a count does not match. Dry run by default.
  → verify: dry run lists 651 changes; ruff, pyright and pyrefly pass.
  → done: 651 changes; matched by word + root + meaning with equal counts per key; run as `python -m`.
- [x] 1.2 Read the dry-run rows of every root with several DPD meanings against `dpd_lookup.py`.
  → verify: each word's DPD root number is the chosen one; doubtful rows go to the owner.
  → done: all words supported by DPD; no row left unchanged.
- [x] 1.3 Apply, then run `bash scripts/pat_preprocessing.sh`.
  → verify: cell comparison shows 651 changes, all in `root`; the page diff shows only root meanings.
  → done: 651 cells, all `root`; 1302 page lines, only root meanings differ.
- [x] 1.4 Phase check.
  → verify: `verify_roots.py --folder docs/6-pali-class/bhikkhu-patimokkha` reports only `kappiyaṃ-`; `uv run python scripts/verify_key.py` exits 0; `uv run pytest tests/test_patimokkha_generation.py tests/test_patimokkha_english.py tests/test_verify_key.py` passes.
  → done: only `kappiyaṃ-`; verify_key exit 0; 150 tests passed.

## Phase 2 — mn-107 and records — *Fast*

- [x] 2.1 Correct the 10 root meanings in mn-107 by hand.
  → verify: `verify_roots.py --folder docs/6-pali-class/suttas` reports only `√kar`, `√uj×1`, `√khi×1`; the diff shows 10 changed lines.
  → done: compared with a copy of the page from before the work (another session changed the same file): 10 lines.
- [x] 2.2 Move the script to `scripts/archive/`. Record the edit and the decisions as `edit-all` asks (`kamma/audit/decisions.md` lives in dpd-pali-courses: a separate commit there). Add one line to the #31 spec: root meanings now follow DPD.
  → verify: `verify_rows.py data kamma/audit/units/patimokkha.md` shows which open audit rows are resolved; those are removed. The counts in `units/index.md` stay: they record the audit of 2026-12-30.
  → done: 81 audit rows removed (774 to 693, 0 FAIL); patimokkha-050 kept, its current text updated. The counts in `units/index.md` are the audit record and are unchanged. `verify_rows.py` was run before and after.
- [x] 2.3 Delete the draft `patimokkha-root-meanings.md`; its content is in this thread.
  → verify: no live file links to it.
  → done: only archive and thread files still name it.
- [x] 2.4 Phase check: rerun the checks of 1.4 and 2.1, and the commit hooks on the changed files.
  → verify: all pass.
  → done: 1.4 and 2.1 rerun; ruff, pyright, pyrefly, verify-key passed. Not run: the hooks `shared-scripts` (may rewrite files) and `patimokkha-regen` (does `git add`; its script was run directly).

## Phase 3 — accepted leftovers — *Fast*

- [x] 3.1 `verify_roots.py`: compare the meanings "see" and "seek"; skip only `see` + another word. Test first; sentence in `common.md` updated (both in dpd-pali-courses).
  → verify: the new test fails before and passes after; the courses report has no new finding.
- [x] 3.2 TSV: 5 `√ikkh` cells and SA 2 `aṅgassa` (root, construction); pages regenerated; audit rows 050 and 626 removed; decision recorded.
  → verify: `verify_roots.py` reports only `kappiyaṃ-` on the Pātimokkha.
- [x] 3.3 Draft for the root marks.
  → verify: `kamma/drafts/root-marks-old-pages.md` exists.

## Leftovers

Owner's answer to all: "I agree with your" (2026-12-31).

- SA 2 `aṅgassa`, `√añc` for DPD `√añj`. Done: TSV, 3.2.
- 5 cells `√ikkh (see)`. Done: TSV, 3.2.
- `verify_roots.py` skipped glosses starting with "see". Done: 3.1.
- `kamma/audit/units/index.md`, "Last applied" for patimokkha empty. Dropped: "I agree with your"; this was not an audit run.
- Root marks `×` and `･` in mn-107. Saved: `kamma/drafts/root-marks-old-pages.md`.
