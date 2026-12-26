## Thread
- **ID:** 20261111_patimokkha_local_source
- **Objective:** Replace the Google Sheet Pātimokkha source with one local TSV read by study-tools (pages) and dpd-db (Anki) — sasanarakkha/dpd-db-sbs#55.

## Files Changed
- `data/patimokkha_word_by_word.tsv` — new source of truth (6,767×21, `#` dropped, `<b>` kept); staged with content during review.
- `scripts/generate_patimokkha.py` — reads TSV, strips `<b>`, `""`→NA before ffill, refuses an empty page set, new `--output-dir`.
- `tests/test_patimokkha_generation.py` — TSV-based fixtures; bold/ffill, header, and empty-input tests.
- `.pre-commit-config.yaml` — `patimokkha-regen` hook (generate + fix tables + `git add` pages).
- `scripts/pat_preprocessing.sh`, `.github/workflows/regen_patimokkha.yaml` — download dropped; dispatch-only.
- `scripts/archive/download_patimokkha.sh` — retired downloader (git rename).
- `README.md`, `kamma/tech.md` — registry, editing note, data-source notes.
- `scripts/export_patimokkha_tsv.py` — one-time export (to be archived at finalize, plan 5.4).
- D: `tools/paths_dps.py`, `scripts/work_with_csv/pat_for_anki.py` (+tests), `scripts/bash/{update,move}_decks.sh`, `tests/test_deck_update_scripts.py`, `tests/test_sbs_anki_exporter.py`, `scripts/work_with_csv/README.md`.
- D: `scripts/dps_archive/{xlsx2csv.py,test_xlsx2csv.py,test_xlsx2csv_fixtures.json}` — archived via `git mv`.

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `scripts/generate_patimokkha.py` main | A header-only or invalid TSV yields 0 pages, then `prune_stale_pages` deletes all 236 pages and the hook stages the deletions. | One bad TSV edit becomes a committed mass deletion (data-preservation principle). | Added `if not pages: raise SystemExit(...)` before writing/pruning; test `test_empty_tsv_is_rejected_without_deleting_existing_pages`. **Fixed.** |
| 2 | minor | `README.md:86` | Editing note assumed the hook is installed. | Fresh clones get stale pages silently. | Added `uv run pre-commit install` once-per-clone note. **Fixed.** |
| 3 | minor | `.pre-commit-config.yaml:34` | `pre-commit run --all-files` regenerates from the worktree TSV and stages pages, so a later partial-staging commit can hold pages that disagree with the committed TSV. | Consistency of source vs output. | Not fixed: spec assumption A7 already excludes partial staging; normal `git add` + `git commit` verified. |
| 4 | minor | `.pre-commit-config.yaml:34` | `git add docs/6-pali-class/bhikkhu-patimokkha/` also stages unrelated untracked files there; prune deletes untracked `NNN-*.md`. | Could commit/delete a user's draft. | Not fixed: staging the directory is the spec's explicit mechanism; prune is pre-existing behaviour. |
| 5 | nit | `scripts/work_with_csv/pat_for_anki.py` | `pos` is assumed present (only a missing `meaning` column is tolerated). | Header drift raises a raw KeyError. | Left: the TSV header is pinned by `test_real_tsv_has_exactly_the_expected_columns`. |
| 6 | nit | `dpd-db scripts/dps_archive/test_xlsx2csv.py:11` | Still imports `scripts.work_with_csv.xlsx2csv`, which moved. | Archived test is unrunnable. | Left per plan 3.7 (archive is outside `testpaths`). |
| 7 | nit | `plan.md:69` (2.3 verify) | The stated check runs the generator only, which by design leaves tables unformatted. | A future agent would think parity is broken. | No action; the real check is `bash scripts/pat_preprocessing.sh` (verified clean). |

## Fixes Applied
- Empty-dataset guard in the generator + isolated output-dir option + regression test (30 tests pass).
- README `pre-commit install` note; `move_decks.sh` source path now `$HOME`-relative (CodeRabbit D finding).
- Staged `data/patimokkha_word_by_word.tsv` **with content** — it was intent-to-add (`git add -N`), so a plain `git commit` would have omitted the data file while the index still showed an empty blob.

## Test Evidence
- `uv run pytest tests/test_patimokkha_generation.py -q` (whole file, 30 tests) → pass.
- `bash scripts/pat_preprocessing.sh` then `git status --short docs/6-pali-class/bhikkhu-patimokkha` (all 237 outputs) → clean; page parity holds.
- `uv run pytest tests/scripts/work_with_csv/test_pat_for_anki.py tests/test_deck_update_scripts.py -q` (whole files, 14 tests) → pass.
- Anki parity vs `D/temp/pat_baseline/` (all 2,088 baseline rows, `order` column excluded) → 0 missing, +5 approved rows (`-dasa`, `nidānaṃ`, `cattāro`, `pārājikā`, `niṭṭhitā`), common-row order identical.
- Hook, in a throwaway clone: edit `namo` meaning + `git commit` → one commit containing the TSV and `001-ni.md`; a broken `source` header → commit blocked, HEAD unchanged.
- ruff check/format, pyright, pyrefly on every touched Python file (both repos) → clean; D's 2 pyrefly `redundant-cast` diagnostics reproduce identically on `HEAD` (pre-existing).
- CodeRabbit `coderabbit review --agent` (S: 9 files, 6 findings; D: 11 files, 1 finding) → 3 fixed, 4 documented above.
- `bash -n` on both changed shell scripts → pass.

## Not Verified
- GitHub Actions run of `regen_patimokkha.yaml` (manual dispatch) — YAML read only.
- Full Anki deck/apkg build — CSV parity only.
- `tests/test_sbs_anki_exporter.py`: 9 failures in collection setup ("Missing deck: Common Roots"), unrelated to Pātimokkha; **not** confirmed pre-existing because a clean `HEAD` worktree lacks the gitignored DB. Owner should re-run on their setup.
- Feasibility of restoring an unstaged page edit that the hook rewrites (CodeRabbit #6) — not exercised.

## Verdict
PASSED
- Review date: 2026-11-11
- Reviewer: independent OpenCode review session (DeepSeek V4.1 Flash 1017)
