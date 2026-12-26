# Spec: Move Pātimokkha source locally (GitHub issue #55)

## GitHub issue
sasanarakkha/dpd-db-sbs#55 — "move Pātimokkha source locally"
https://github.com/sasanarakkha/dpd-db-sbs/issues/55
(Preserve "#55" in the thread title, plan, commit messages and finalize comment.)

Repos used below: **S** = `~/Documents/sasanarakkha/study-tools`, **D** = `~/Documents/dpd-db`
(remote `sasanarakkha/dpd-db-sbs`, branch `sbs-ru`). Repos always sit side by side locally;
the owner is the only committer.

## Overview
The Pātimokkha word-by-word data lives in a Google Sheet (tab `analysis`, 6,776 rows × 22 columns).
Two consumers download it:
1. S: `scripts/download_patimokkha.sh` → `temp/patimokkha.xlsx` → `scripts/generate_patimokkha.py`
   → `docs/6-pali-class/bhikkhu-patimokkha/*.md` (237 files). Run weekly by
   `.github/workflows/regen_patimokkha.yaml` and locally by `scripts/pat_preprocessing.sh`.
2. D: `scripts/bash/update_decks.sh` calls S's downloader, then `scripts/work_with_csv/xlsx2csv.py`
   (→ `temp/patimokkha_word_by_word.csv`, bold kept as `<b>`), then
   `scripts/work_with_csv/pat_for_anki.py` (→ `anki_patimokkha.csv` → deck).

Maintaining the Sheet online is hard for an agent. Replace it with ONE local TSV that both consumers read.

## Decisions already made (owner)
- Format: single TSV in S, one row per word.
- Scope: both repos in one thread.
- `#` column is dropped; Anki uses a computed "first occurrence" instead (see below).
- Sheet freeze is done by the owner manually after the switch is verified. Not part of this thread.
- File-server copy changes from xlsx to the TSV (A5 confirmed).
- `xlsx2csv.py` (+ its test and fixtures) is archived in D's `scripts/dps_archive/`
  (the owner wrote "archive_dps/"; that folder does not exist, `scripts/dps_archive/` does and is
  already used for retired downloaders — use it).
- Regeneration of the Markdown happens via a **local pre-commit hook** when the TSV is staged
  (hook stages the regenerated pages into the same commit). CI regen becomes manual-only.

## What it should do
1. Add `S/data/patimokkha_word_by_word.tsv` (new top-level `data/`, outside `docs/` and mkdocs).
   21 columns: `x pali pos grammar case native meaning meaning_lit root root_gp root_sign base
   construction compound_type compound_construction variant abbrev source sentence commentary comments`
   (the Sheet's `#` column is dropped). Bold is kept as `<b>…</b>` (Anki needs it).
2. S `generate_patimokkha.py` reads the TSV by default instead of the xlsx. Output pages must be
   byte-identical to today's, so `<b>` tags are stripped for Markdown (clean-MD rule; today's pages
   are unbolded because pandas drops bold).
3. D `pat_for_anki.py` reads the TSV via a new `DPSPaths.pat_source_path`
   (`../sasanarakkha/study-tools/data/patimokkha_word_by_word.tsv`, sibling-repo pattern already used
   in `tools/paths_dps.py`). Rows kept: non-blank `pos`, first occurrence of the `pali` cell
   (compared after stripping whitespace and `<b>` tags), and non-empty `meaning`. Output keeps `<b>` tags.
4. D `update_decks.sh`: the "need to generate patimokkha.csv?" block drops the download and
   `xlsx2csv` calls and only runs `pat_for_anki.py`. D `move_decks.sh:81` copies the TSV (as
   `Pātimokkha Word by Word.tsv`) instead of the xlsx.
5. Retire the Sheet path in S: archive `scripts/download_patimokkha.sh`; reduce
   `regen_patimokkha.yaml` to `workflow_dispatch` (no cron, no download, keep the pages-match test
   step); simplify `scripts/pat_preprocessing.sh`; update README script registry and `kamma/tech.md`.
6. Add a local pre-commit hook in S `.pre-commit-config.yaml`: when
   `data/patimokkha_word_by_word.tsv` is staged, run `generate_patimokkha.py` + `fix_pali_tables.py`
   and `git add docs/6-pali-class/bhikkhu-patimokkha/`, so TSV change and regenerated pages land in
   one commit. Generation failure blocks the commit.
7. Archive in D: `xlsx2csv.py`, `tests/scripts/work_with_csv/test_xlsx2csv.py`,
   `test_xlsx2csv_fixtures.json` → `scripts/dps_archive/` via `git mv`.

## Verified facts (read from source/data)
- xlsx: sheet `analysis`, 6,776 rows, 22 columns; `abbrev`/`source` are forward-filled by the generator
  (`load_data`); 723 rows have blank abbrev/source.
- `#` (col 1) is a spreadsheet formula: 2,152 rows = "1"; `pat_for_anki` keeps `#`=="1" and non-empty
  `meaning` (2,086 rows). Rule "first row with non-blank `pos` for this `pali` cell" reproduces the
  `#`==1 set except for **5 rows**: `-dasa` (sheet blank), `nidānaṃ` (2), `cattāro` (3), `pārājikā` (3),
  `niṭṭhitā` (3). Those 5 are the expected Anki-output differences.
- Existing `D/temp/patimokkha_word_by_word.csv`: tab-separated, ragged row widths (0–42 fields,
  trailing empty tabs), 2,841 `<b>`/`</b>` pairs and no other tags, multi-line cells exist.
- `xlsx2csv.py` uses `openpyxl(rich_text=True, data_only=True)`, QUOTE_MINIMAL tab-separated.
- Markdown pages show 11 of the 22 columns; they drop `native`, `root_gp`, `root_sign`, `variant`,
  `commentary`, `comments`, fold multi-line cells and strip Anki " 2" suffixes, so Markdown cannot
  be the source.
- D tests touching this: `tests/scripts/work_with_csv/test_pat_for_anki.py` (golden master, reads
  `pth.temp_dir/patimokkha_word_by_word.csv`), `tests/test_deck_update_scripts.py:26` (asserts the
  download line in `update_decks.sh`), `tests/test_sbs_anki_exporter.py:151`.
- S tests: `tests/test_patimokkha_generation.py` (`XLSX` path, `needs_xlsx` skips, `load_data(xlsx)`).
- S already uses the `pre-commit` framework (`.pre-commit-config.yaml`: ruff, ruff-format, pyright,
  pyrefly; hook installed in `.git/hooks/pre-commit`).
- `D/scripts/work_with_csv/README.md` documents an existing precedent: the grammar deck moved to
  agent-maintained local TSVs under `D/shared_data/pali_class/grammar/`.

## Assumptions & uncertainties
- A1: Initial export runs D's existing `xlsx2csv.py` on a fresh Sheet download, then a one-time script
  in S drops `#` and trims ragged rows to 21 columns. NOT verified yet: that every cell re-reads
  identically in pandas (plan task 2.2 checks it).
- A2: The first-occurrence rule intentionally differs from the Sheet on the 5 rows above. The owner
  reviews those rows (plan 3.4) before the thread proceeds; if unacceptable the rule changes.
- A4: Sibling-repo path (`../sasanarakkha/study-tools`) is fine for D (owner confirmed).
- A6: Reading the TSV with `keep_default_na=False` makes blanks `""`, so the generator's `ffill` on
  `source`/`abbrev` would silently stop working; the loader must convert `""` to NA first.
- A7: `pre-commit` hook that stages files during commit behaves with a plain `git add` + `git commit`;
  partial-staging commands (`git commit -a`, `git commit -- <path>`) are not guaranteed.
- A8: No other caller of `xlsx2csv.py` exists in D (grep found only the Pātimokkha call).

## Constraints
- CLAUDE.md data preservation: no data loss; nothing under `docs/` is removed.
  Regenerated Markdown must be byte-identical (`git status` clean for the pages folder).
- D has an untracked `misc/pat-bi/` that is not ours: never touch it.
- Commits in both repos are drafted for the owner, never made by the agent. The hook only stages
  files inside a commit the owner runs.
- Python checks per project rules (ruff check/format, pyright, pyrefly, targeted pytest — never bare
  `uv run pytest`) in each repo. Fish shell commands; `uv run python`, no PYTHONPATH.
- One-time export script lives in `S/scripts/` during development and moves to `S/scripts/archive/`
  at finalize (after owner confirmation). Scratch files in `temp/`.
- README script registry updated; `kamma/tech.md` updated before implementation of the affected part.

## How we'll know it's done
- Anki parity: `anki_patimokkha.csv` generated from the TSV equals the pre-change baseline except
  possibly the 5 rows above, each reviewed and approved by the owner.
- Page parity: regenerating pages from the TSV leaves `git status` clean for
  `docs/6-pali-class/bhikkhu-patimokkha/`.
- Changing one cell in the TSV and running `git commit` yields a commit that already contains the
  regenerated page.
- Updated tests pass in both repos; no test or script depends on `temp/patimokkha.xlsx` or the Sheet;
  no network call remains in either flow.
- Issue #55 referenced in drafted commit messages.

## What's not included
- Editing Pātimokkha content; making Markdown the source; per-rule TSVs.
- Freezing/changing the Google Sheet; deleting the feedback form.
- Deleting `xlsx2csv.py` (it is archived, not removed).
- Changing Anki templates/fields or the `pat_links.tsv` mechanism.
- A post-commit auto-commit hook (rejected: two commits, fragile on failure).
