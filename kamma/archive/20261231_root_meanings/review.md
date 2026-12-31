## Thread

- **ID:** 20261231_root_meanings
- **Objective:** bring the root meanings in the Pātimokkha table and mn-107 in line with DPD

## Files Changed

- `data/patimokkha_word_by_word.tsv` — 656 `root` cells, 1 `construction` cell (SA 2 `aṅgassa`)
- `docs/6-pali-class/bhikkhu-patimokkha/` — 210 pages, regenerated from the TSV
- `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md` — 10 root meanings
- `kamma/audit/units/patimokkha.md` — 83 resolved rows removed
- `kamma/drafts/patimokkha-root-meanings.md` — deleted, used up
- `kamma/drafts/root-marks-old-pages.md` — new draft
- `kamma/threads/20261222_sheet_comments/spec.md` — note for #31
- `scripts/archive/fix_root_meanings.py` — one-time script
- dpd-pali-courses: `kamma/audit/decisions.md` (7 rows), `kamma/edits/common.md`, `kamma/edits/scripts/verify_roots.py`, `tests/test_verify_roots.py`

## Findings

| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `spec.md` | scope sections did not mention the R3 work | a later reader gets a wrong scope | R3 items and the exception added |
| 2 | minor | #31 `spec.md`, "Root meanings" | 656 given as the difference from the frozen TSV; it is 676 | #31 could chase the gap | both numbers given |
| 3 | nit | `plan.md` 2.2 | verify line says counts are corrected; they were left on purpose | contradiction | wording fixed |

## Fixes Applied

- All three findings.
- Accepted leftovers: `√ikkh`, `aṅgassa`, the "see" gap in `verify_roots.py` (plan, Phase 3).

## Test Evidence

- Comparison of the old and new TSV, all 6,768 records → only the 657 cells above changed
- All 2,424 filled `root` cells against `dpd_roots` → no mismatch; 858 rows with homonym roots checked by word → all supported
- `verify_roots.py` (three pali-class folders) → only the false alarms named in `spec.md`
- `scripts/verify_key.py` (whole repo) → exit 0
- pytest, three named files here → 150 passed; `tests/test_verify_roots.py` in dpd-pali-courses → 35 passed, the new "see" test seen failing before the fix
- `verify_rows.py data kamma/audit/units/patimokkha.md` → OK 691, FAIL 0
- ruff, pyright, pyrefly on the archived script, the checker and its test → clean
- CodeRabbit: the four files in dpd-pali-courses and the archived script → no findings

## Not Verified

- CodeRabbit did not review the TSV, the pages and the `kamma/` texts here (file limit, then rate limit).
- Commit hooks `shared-scripts` and `patimokkha-regen` were not run as hooks; the regeneration script was run directly.
- PDF, DOCX and the Anki deck: they change at their next build.
- The full test suite was not run (owner's rule).
- `verify_roots.py` in dpd-pali-courses still reports ipc_key class 18 `-soto` (√su, hear): a false alarm from before this thread.

## Verdict

PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent, findings checked by the main session
