## Thread
- **ID:** 20261127_dpd_example_rule
- **Objective:** Apply the DPD example-sentence rule to the per/sutta/Pātimokkha tables: calibrate, re-evaluate applied fixes and pending audit rows, apply owner-approved verdicts, align the three audits.

## Files Changed
- `scripts/verify_key.py` — `is_stub` + stub filter before `classify_rows` in `run_dpd` (approved decision 2.2/3)
- `tests/test_verify_key.py` — `is_stub` tests (page row; pat page added at review)
- `README.md`, `kamma/tech.md` — `--dpd` text: stub rows skipped
- `data/patimokkha_word_by_word.tsv` + regenerated `bhikkhu-patimokkha/099-pc-40.md` — b51 `adinnaṃ`
- per-16/19/22/63, sutta 22-12, 35-93 (×2), 35-241, 35-247 (×2) — 10 table lines, b22 b24 b26 b33 b40 c1 c2 c3
- three audits — rows removed (keep/drop), partial/out-of-scope notes, same-cell rewrites, counts

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `scripts/verify_key.py` `is_stub` | Gloss read at `word_index + 3`; on pat pages (`pāḷi \| pos \| grammar \| case \| meaning`) that is `case`, not `meaning` | A hand-edited pat row with only `meaning` filled would be called a stub and dropped from every DPD bucket. Latent: 0 such rows today (generator drops empty-pos rows) | `GLOSS_OFFSET = {"pat": 4}`; test `test_is_stub_pat_page_reads_meaning_not_case` (failed before, passes after) |
| 2 | minor | `handoff.md` | `--dpd` tsv quoted as 208; actual 207 | 208 was taken at 6.1, before 6.2 fixed `adinnaṃ` (a conflict) | Handoff line corrected |
| 3 | nit | `scripts/verify_key.py` `TSV_MEANING_INDEX` branch | Unreachable: `tsv_rows` skips every row with empty pos, so a TSV row is never a stub | Harmless; documents intent | Left as is (noted) |
| 4 | nit | `tests/test_verify_key.py` | Filter wiring in `run_dpd` is not unit-tested (predicate only) | Covered empirically by the `--dpd` run (137/1393/0/0 stub rows skipped) | None |

## Fixes Applied
- Findings 1 and 2 (above). Output counts unchanged after fix 1.

## Test Evidence
- `uv run ruff check` / `ruff format` (scope: verify_key.py, test_verify_key.py, scratch script, its test) → pass
- `uv run pyright` same 4 files → 0 errors; `pyrefly check --min-severity warn` → 0 diagnostics
- `uv run pytest tests/test_verify_key.py tests/test_dpd_example_rule.py` (targeted, not full suite) → 107 passed
- `uv run python scripts/verify_key.py` (all four sources, whole repo) → exit 0
- `verify_key.py --dpd` (whole repo) → EXAMPLE-CONFLICT per 113, sutta 81, pat 0, tsv 207; stubs skipped 137/1393/0/0
- `check_sutta_links.py` (network, all 178 links / 42 pages) → ok
- Diff vs Phase 5 table: all 11 changed table lines equal their approved replacement text; +n/−n balanced
- DPD db lookup of all 12 ids cited by applied verdicts (15575, 15571, 41585, 17823, 65665, 2890, 53767, 20466, 68343, 1553, 4650, 4652) → lemma/pos match the verdicts
- Audit counts re-derived: sutta A 59→51, H 60→58, Total 254→244 (22-12:74 sat in the uncounted re-check block); per Fresh A 98→95, Total 421→418; per-63 4→3; pat summary covers Fresh look only, unaffected
- SBS JSON: 6 records (b26, b33, b40, c1, c3 ×2), matches Phase 5 list
- CodeRabbit `review --agent --type uncommitted --base main` (17 files) → 0 findings

## Not Verified
- Pāli judgments of the 60 verdicts were not re-litigated; owner approved them at gate 5.2. Spot-read: b22, b24, b26, b51, c1, c2, c3.
- Calibration labels: 892 of 1151 A/B/C entries are `T/P (auto)`, not hand-read (stated in plan 2.1).
- Section a is a lower bound (unpaired rows not evaluated; per spec).
- Bare full `pytest` not run (memory rule); scratch script/test are git-ignored, local only.
- Rendered site not checked; change is table cell text only, no CSS/layout.

## Verdict
PASSED
- Review date: 2026-11-27
- Reviewer: Claude Opus 5.5 (fresh session, /kamma:3-review)
