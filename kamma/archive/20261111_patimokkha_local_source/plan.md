# Plan: Move Pātimokkha source locally (GitHub issue #55)

## GitHub issue
sasanarakkha/dpd-db-sbs#55 — https://github.com/sasanarakkha/dpd-db-sbs/issues/55
Thread: 20261111_patimokkha_local_source. Spec: ./spec.md (read it first).
Repos: S = ~/Documents/sasanarakkha/study-tools, D = ~/Documents/dpd-db (branch `sbs-ru`;
untracked `misc/pat-bi/` is not ours — never touch it). Use absolute paths; don't `cd` between
repos inside one command. Shell is fish (no heredocs in commit commands).

## Architecture Decisions
- Source of truth: `S/data/patimokkha_word_by_word.tsv` (21 cols, `#` dropped, `<b>` kept). Both repos
  read it; D reads it via sibling path like the existing `../sasanarakkha/study-tools/...` entries in
  `D/tools/paths_dps.py`.
- Initial export reuses D's `xlsx2csv.py` (already preserves bold) + a one-time trim script; no new
  converter logic.
- `#` replaced by computed "first occurrence" (rows with non-blank `pos`, key = `pali` stripped of
  whitespace and `<b>` tags). Known to differ from the sheet on 5 rows; owner reviews them in 3.4.
- Markdown generator strips `<b>` (clean-MD rule; keeps pages byte-identical).
- Regeneration on TSV change = local pre-commit hook (stages pages into the same commit). CI keeps
  `workflow_dispatch` only. Rejected: post-commit auto-commit (two commits, fragile).
- Not abstracted: no shared loader between repos (separate repos, a 3-line read each).
- Python checks per touched file F: `uv run ruff check --fix F`, `uv run ruff format F`,
  `uv run pyright F`, `uv run --with pyrefly pyrefly check --min-severity warn F`. Tests: named files
  only, never bare `uv run pytest`.
- Drafted commits only; the agent never commits/pushes. Issue #55 lives in sasanarakkha/dpd-db-sbs, so S commits must use the full ref `sasanarakkha/dpd-db-sbs#55` (a bare `#55` in S points at study-tools#55 and never links). D's remote is dpd-db-sbs, so `#55` works there. Final S message ends with "(closes sasanarakkha/dpd-db-sbs#55)".

## Phase 1 — Baseline (D + S)
- [~] 1.1 Build the CURRENT Anki output from a fresh Sheet download
  Steps: in S `bash scripts/download_patimokkha.sh`; in D
  `uv run python scripts/work_with_csv/xlsx2csv.py ~/Documents/sasanarakkha/study-tools/temp/patimokkha.xlsx temp/patimokkha_word_by_word.csv analysis`
  then `uv run python scripts/work_with_csv/pat_for_anki.py`.
  → verify: the output CSV exists (find the dir via `dpspth.anki_csvs_dir` in `D/tools/paths_dps.py`);
  copy it and `temp/patimokkha_word_by_word.csv` to `D/temp/pat_baseline/`; record row count and
  `shasum` here. Record `git -C S status --short docs/5-anki/field-lists` before/after (the script
  writes `field-list-pat.md` there).
- [x] 1.1 RESULT (2026-11-11): Sheet downloaded (xlsx sha1 b4f3d83c…), baseline saved in `D/temp/pat_baseline/`:
  `anki_patimokkha.csv` sha1 0786ef5f46374e5c155f5effeb39f89218a6641c (2168 lines),
  `patimokkha_word_by_word.csv` sha1 c386ece2125544024f38dddf202fef33e4110551 (7919 lines).
  `docs/5-anki/field-lists` in S: clean before and after.
- [x] 1.2 RESOLVED: owner approved committing the regenerated pages as baseline (commit 6bcc03d). Earlier finding (2026-11-11): regenerating from the fresh Sheet (generate + fix_pali_tables) changes
  161 of 236 pages (338+/360-), e.g. `004-pa-2.md` `“”` → `(end of the quotation)`. The Sheet was edited
  after the last regen (2026-11-10). Per plan: STOP and report. The modified pages are left in the working
  tree untouched (not mine to revert/stage).
- [x] 1.2-orig Confirm S pages are a clean baseline
  → verify: `uv run python scripts/generate_patimokkha.py` in S, then
  `git -C S status --short docs/6-pali-class/bhikkhu-patimokkha` is empty. If not, STOP and report
  (the Sheet changed since the last regen).
- [x] 1.3 Phase check → verify: baseline files present, hashes recorded in this plan.

## Phase 2 — Local TSV + study-tools generator (S)
> Phase 2 notes (2026-11-11): the xlsx has 6,767 rows (the spec's 6,776 was a typo); `xlsx2csv` pads with
> 1,000 blank rows, so the export script drops trailing all-blank rows -> TSV is (6767, 21). Parity check:
> 0 differing cells, 2,850 `<b>` tags (spec's 2,841 predates Sheet edits). `icecream` is not a dependency of S,
> so the export script has no `ic` calls. Pages regenerate byte-identical (git status clean). 29 tests pass;
> ruff/pyright/pyrefly clean on generator, test and export script.
- [x] 2.1 Write one-time `S/scripts/export_patimokkha_tsv.py` (first line: one-sentence purpose;
  `from tools.printer import printer as pr`, `icecream` for debug, `pr.bip()` before timed work).
  Reads D's `temp/patimokkha_word_by_word.csv`, drops `#`, trims each row to the 21 header columns,
  writes `S/data/patimokkha_word_by_word.tsv` (csv QUOTE_MINIMAL, UTF-8, `\n`).
  → verify: run it; read back with pandas (`sep="\t", dtype=str, keep_default_na=False`) → shape
  (6776, 21) and the header equals the 21 spec columns.
- [x] 2.2 Cell-for-cell parity (scratch script in `S/temp/`): load the xlsx with pandas
  (`dtype=str`, blanks → "") and the TSV with `<b>`/`</b>` stripped; compare all 21 columns,
  whitespace-stripped.
  → verify: zero differing cells; report the count of `<b>` pairs (expect 2,841).
- [x] 2.3 Update `S/scripts/generate_patimokkha.py`: `load_data` reads the TSV (default
  `S/data/patimokkha_word_by_word.tsv`, CLI arg renamed `tsv`), converts "" → NA for `source`/`abbrev`
  before `ffill`, strips `<b>` tags in all cells; drop xlsx/openpyxl use here.
  → verify: `uv run python scripts/generate_patimokkha.py` then
  `git status --short docs/6-pali-class/bhikkhu-patimokkha` is EMPTY.
- [x] 2.4 Update `S/tests/test_patimokkha_generation.py`: point `XLSX` → TSV, drop the `needs_xlsx` skip
  (file is committed), add (a) `load_data` strips `<b>` and forward-fills `abbrev`/`source` from a tiny
  TSV in `tmp_path`, (b) the real TSV has exactly the 21 expected columns. Each test must fail for a
  distinct reason.
  → verify: `uv run pytest tests/test_patimokkha_generation.py -v` passes; Python checks pass on both
  touched files.
- [x] 2.5 Phase check → verify: `git -C S status` lists only `data/`, the export script, generator,
  test; pages unchanged.

## Phase 3 — dpd-db Anki side (D)
> Phase 3 notes (2026-11-11): 3.4 owner APPROVED the 5 extra Anki rows (-dasa, nidānaṃ, cattāro, pārājikā,
> niṭṭhitā); baseline-only rows: 0; common-row order identical. `pat_for_anki.py` keeps the old
> "no meaning column" fallback (existing test). Pyrefly: 2 `redundant-cast` warnings in untouched code,
> identical on HEAD -> PRE-EXISTING — NOT CAUSED BY THIS THREAD. `tests/test_sbs_anki_exporter.py`: 9 tests
> fail (Anki note meaning/tag assertions, none touch Pātimokkha); `test_pipeline_regenerates_all_csvs`
> passes. Not confirmed pre-existing (a clean HEAD worktree lacks the gitignored DB) -> report to owner.
> 3.7: archived files left with their original imports (archive is outside testpaths, not importable-maintained).
- [x] 3.1 `D/tools/paths_dps.py`: add `pat_source_path` =
  `../sasanarakkha/study-tools/data/patimokkha_word_by_word.tsv` (match neighbouring style).
  → verify: `uv run python -c "from tools.paths_dps import DPSPaths; p=DPSPaths().pat_source_path; print(p, p.exists())"` prints True.
- [x] 3.2 `D/scripts/work_with_csv/pat_for_anki.py`: read `dpspth.pat_source_path` (tab, `dtype=str`,
  `keep_default_na=False`); replace `_filter_input_rows` with: non-blank `pos` AND first occurrence of
  the tag-stripped, whitespace-stripped `pali` AND non-empty `meaning`. `<b>` stays in output cells.
  Update the module docstring; keep the `pth` import only if still used.
  → verify: ruff/pyright/pyrefly clean on the file.
- [x] 3.3 Update `D/tests/scripts/work_with_csv/test_pat_for_anki.py` to the new path/columns (no `#`,
  with `pos`); add tests: second occurrence of the same `pali` dropped; the same word wrapped in `<b>`
  is the same key; `<b>` survives in the output; rows without `pos` dropped.
  → verify: `uv run pytest tests/scripts/work_with_csv/test_pat_for_anki.py -v` passes.
- [x] 3.4 Parity vs baseline: run `uv run python scripts/work_with_csv/pat_for_anki.py`, diff against
  `D/temp/pat_baseline/anki_patimokkha.csv`; also
  `git -C S status --short docs/5-anki/field-lists`.
  → verify: differences limited to `-dasa`, `nidānaṃ`, `cattāro`, `pārājikā`, `niṭṭhitā` or empty.
  List every differing row (baseline vs new) and **STOP for owner approval** before Phase 4.
- [x] 3.5 `D/scripts/bash/update_decks.sh`: in the "need to generate patimokkha.csv?" block remove the
  `cd study-tools`, download and `xlsx2csv` lines, keep `pat_for_anki.py`, fix the comment pointing at
  the Sheet. `D/scripts/bash/move_decks.sh:81`: copy
  `~/Documents/sasanarakkha/study-tools/data/patimokkha_word_by_word.tsv` to
  `$FILESRV_PAT_DIR/Pātimokkha Word by Word.tsv`.
  → verify: `bash -n` on both; grep shows no `download_patimokkha` or `patimokkha.xlsx` in D
  `scripts/` and `tools/`.
- [x] 3.6 Update `D/tests/test_deck_update_scripts.py` (line 26 asserts the removed download line):
  assert `update_decks.sh` calls `pat_for_anki.py` and has no `download_patimokkha`. Check
  `D/tests/test_sbs_anki_exporter.py:151` (guard on `temp/patimokkha_word_by_word.csv`) and point it at
  the new source or drop the guard.
  → verify: `uv run pytest tests/test_deck_update_scripts.py tests/test_sbs_anki_exporter.py -k "patimokkha or update_decks" -v` passes.
- [x] 3.7 `git mv` `D/scripts/work_with_csv/xlsx2csv.py`, `D/tests/scripts/work_with_csv/test_xlsx2csv.py`,
  `test_xlsx2csv_fixtures.json` into `D/scripts/dps_archive/` (check that folder's convention for tests
  first; fix or leave their imports consistent). Remove the `xlsx2csv.py` line from
  `D/scripts/work_with_csv/README.md` Interface and add a short "Pātimokkha deck source" paragraph
  modelled on the grammar one (TSV path, how to edit, first-occurrence rule).
  → verify: `git -C D status` shows renames, not delete+add; grep finds no import of
  `scripts.work_with_csv.xlsx2csv` outside the archive; touched tests pass.
- [x] 3.8 Phase check → verify: pytest on the D test files above passes; the 3.4 differences were
  approved by the owner.

## Phase 4 — Retire the Sheet path + local regen hook (S)
> Phase 4 notes (2026-11-11): 4.3 hook verified in a scratch clone (not in the owner's repo): editing one cell and
> `git commit` produced ONE commit containing the TSV + regenerated `001-ni.md`; a broken TSV header made the hook
> fail and no commit was created. I ran `git add -N data/patimokkha_word_by_word.tsv` (intent-to-add) in S for the hook run.
> 4.5: README done; `kamma/tech.md` updated (owner approved). Owner rule: any pre-commit hook block must be FIXED, never bypassed. Dry-run of all hooks (`pre-commit run --files <changed>`) passes in both S and D. `what_to_do.md:34` still links the
> Google Sheet as the place to translate sentences — owner's personal checklist, left untouched (NOTICED — NOT TOUCHING).
- [x] 4.1 `git mv S/scripts/download_patimokkha.sh S/scripts/archive/`.
  → verify: git shows a rename; grep `download_patimokkha` in S (excluding `kamma/archive` and old
  threads) finds nothing live.
- [x] 4.2 `S/.github/workflows/regen_patimokkha.yaml`: remove the Monday cron and the "Download
  Pātimokkha XLSX" step; keep `workflow_dispatch`, the generate/fix-tables/test steps and the commit
  step. The pages-match test stays as the guard for `--no-verify` commits.
  → verify: `uv run python -c "import yaml;d=yaml.safe_load(open('.github/workflows/regen_patimokkha.yaml'));print(d.get(True) or d.get('on'));print([s.get('name') for s in d['jobs']['regen']['steps']])"` shows only `workflow_dispatch` and no download step.
- [x] 4.3 Add a local hook to `S/.pre-commit-config.yaml`: id `patimokkha-regen`,
  `entry: bash scripts/pat_preprocessing.sh`-style command (generate + fix tables, then
  `git add docs/6-pali-class/bhikkhu-patimokkha/`), `language: system`,
  `files: ^data/patimokkha_word_by_word\.tsv$`, `pass_filenames: false`, `require_serial: true`.
  Keep the existing global `exclude`. Generation failure must exit non-zero.
  → verify: `uv run pre-commit run patimokkha-regen --files data/patimokkha_word_by_word.tsv` passes
  with a clean tree; then edit one `meaning` cell in a scratch copy flow: stage the TSV change, run
  `git commit` (message "test", then `git reset --soft HEAD~1` and revert) and confirm the commit
  contained the regenerated page; afterwards `git status` shows the TSV and pages restored.
  (Do this only after owner OK, since it makes a throwaway commit; otherwise verify with
  `uv run pre-commit run ... --files` after staging.)
- [x] 4.4 `S/scripts/pat_preprocessing.sh`: drop the download, keep generate + `fix_pali_tables.py`,
  update the header comment (this is also what the hook runs).
  → verify: `bash -n scripts/pat_preprocessing.sh`; running it leaves `docs/` clean.
- [x] 4.5 `S/README.md` script registry: remove the downloader entry, update `generate_patimokkha.py`
  ("from `data/patimokkha_word_by_word.tsv`"), update `pat_preprocessing.sh`, add a short
  "Editing the Pātimokkha data" note (columns, `<b>` bold, no `#`, the pre-commit hook regenerates
  pages on commit). `S/kamma/tech.md`: add the data-source constraint (confirm with the owner before
  saving per the finalize procedure). Check `S/tools/for_release.py` and `S/what_to_do.md` for stale
  xlsx mentions.
  → verify: grep `xlsx` in README.md, kamma/tech.md, what_to_do.md finds no stale reference.

## Phase 5 — End-to-end verification and handoff
- [x] 5.1 No-network flow: move `S/temp/patimokkha.xlsx` aside, run `bash scripts/pat_preprocessing.sh`
  in S and `uv run python scripts/work_with_csv/pat_for_anki.py` in D.
  → verify: S `docs/` clean; D output equals the approved 3.4 result; neither step touches the network
  or the xlsx.
- [x] 5.2 Pre-completion checks on every touched Python file in both repos (ruff check/format, pyright,
  pyrefly) + the targeted pytest files listed above.
  → verify: all clean; paste results into the review notes.
- [x] 5.3 Draft commit messages for both repos (S: `feat(patimokkha): move word-by-word source to a local TSV (closes sasanarakkha/dpd-db-sbs#55)`;
  D: `refactor(anki): read the Pātimokkha deck from the study-tools TSV (sasanarakkha/dpd-db-sbs#55)`). List files touched per
  repo, the approved 3.4 differences, and the owner's remaining manual step (freeze the Sheet).
  → verify: `git status` in both repos shows only intended files (excluding D `misc/pat-bi/`).
- [x] 5.4 At finalize, after owner confirmation: `git mv S/scripts/export_patimokkha_tsv.py S/scripts/archive/`. DONE 2026-11-11 at finalize (`git add` then `git mv` to `scripts/archive/export_patimokkha_tsv.py`; no live reference to the old path).
  → verify: the file exists in `S/scripts/archive/`.
