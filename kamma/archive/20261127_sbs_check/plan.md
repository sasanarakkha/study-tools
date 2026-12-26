# Plan: read-only SBS check for per and sutta pages

Spec: `spec.md` (same folder). Source handoff: `kamma/draft/4-sbs-check-study-tools.md`. Follow-up: `kamma/draft/4.5-epub-check.md`.

## Architecture Decisions

- **The front end is local; pairing is shared.** `scripts/sbs_check.py` imports `Sentence`, `compare`, `load_rows`, `connect`, `norm`, `text_at`, `new_since` and `DB` from `kamma.edits.scripts.sbs_sync`, and `page_rows`, `Doc`, `Row`, `is_stub` and `ROOT_DIR` from `scripts.verify_key`. It must not copy `check_key`/`parse_key` logic. If `compare` or `load_rows` looks wrong, stop and ask; never wrap or re-implement it.
- **The per scope comes from `sbs_index.csv`, not from titles or pairing.** dpd-db keys chants by `pali_chant` and derives `sbs_chant_eng_*`/`sbs_chapter_*` from this file (`dpd-db/scripts/change_in_db/update_sbs_chants_in_db.py`). Its `link` column names the per page. This is deterministic and needs no fuzzy matching.
- **The citation line is parsed once, in `verify_key.py`** (`Row.source_label`). It is the parser's job, and handoff 4.5 reuses it. Turning the label into citation tokens (`cites()`) is SBS-specific and stays in `sbs_check.py`.
- **`block_above` stops at a citation line.** The owner approved this. It cleans 86 per sentences. The change is proved by a before/after diff of `verify_key.py` output.
- **The `pos_ok` unification is done early (Phase 2)**, so the baseline in Phase 5 reflects the final POS map. The owner's yes on the courses diff is collected at `/kamma:3-review`. If the owner says no, revert Phase 2 in dpd-pali-courses and re-run Task 5.1.
- **Not abstracted:**
  - no shared `Sentence`-builder for both repos (formats differ);
  - no NO-SBS limit;
  - no `norm` change (the owner deferred sutta spelling noise to handoff 5);
  - no epub reading (handoff 4.5).
- **One script file, one test file.** About 250 lines expected. `tests/test_sbs_check.py` builds its fixture DB, index and pages in `tmp_path`, and points `sbs_sync.DB` at the fixture with `monkeypatch.setattr`.

## Constants and paths used throughout

- DB: `kamma.edits.scripts.sbs_sync.DB` (`$DPD_DB` or `/Users/deva/Documents/dpd-db/dpd.db`).
- Index default: `Path(DB).parent / "shared_data/sbs_csvs/sbs_index.csv"`.
- Proof folder: `temp/sbs_check/` (gitignored `temp/`). Courses proof folder: `../../dpd-pali-courses/temp/sbs_check/`.
- Console lines end with a timing. Mask it before diffing: `sed -E 's/[[:space:]]+[0-9]+\.[0-9]{3}$//'`.
- Shell for agent commands: zsh or bash through the Bash tool. The owner's shell is fish, so give the owner fish-safe commands only.

## Phase 1 — `verify_key.py`: citation label and sentence boundary

- [x] 1.1 Record the "before" outputs (no code change yet).
  - `mkdir -p temp/sbs_check`
  - `uv run python scripts/verify_key.py > temp/sbs_check/vk_before.txt 2>&1; echo "exit $?" >> temp/sbs_check/vk_before.txt`
  - `uv run python scripts/verify_key.py --dpd --report temp/sbs_check/vk_before_dpd.tsv > temp/sbs_check/vk_before_dpd.txt 2>&1`
  → verify: both `.txt` files exist; `vk_before.txt` ends with `exit 0`; `temp/sbs_check/vk_before_dpd.tsv` has more than 1 line (`wc -l`).

- [x] 1.2 Write failing tests first in `tests/test_verify_key.py` (follow its existing import style, `from scripts.verify_key import …`):
  - `test_source_label_per_link_line`: a page with `[SN 2.8](https://s.dhamma.gift/…)` on a line, then a Pāli line, then a table → every row's `source_label == "SN 2.8"`, and `sentence` equals the Pāli line only.
  - `test_source_label_heading_and_multi`: `# [SN 22.59](https://…) Anattalakkhaṇasutta` gives `"SN 22.59 Anattalakkhaṇasutta"`; `**[MN 27](https://…) / [38](https://…)**` gives `"MN 27 / 38"`.
  - `test_source_label_ignores_relative_links`: a `[← previous chant](per-01.md)` line and a TOC line `[SN 22.12 Aniccasutta](sn-22/22-12.md)` do not set the label, and do not stop `block_above`.
  - `test_block_above_stops_at_citation`: `Buddha-paṭhama-bhāsita\n[Dhp 153](https://…)\naneka-jāti…` above a table gives `sentence == "aneka-jāti…"`.
  → verify: `uv run pytest tests/test_verify_key.py -v -k "source_label or block_above_stops"` fails, and the failures are AttributeError for `source_label` / an assertion on `sentence`. Paste the failure lines into this task.

- [x] 1.3 Implement in `scripts/verify_key.py`:
  - `CITATION_LINE = re.compile(r"^[#*\s\d.\\]*\[[^\]]+\]\(https?://")`, applied to the stripped line.
  - `citation_label(line) -> str`: replace each `[label](url)` with `label`, remove `*` and leading `#`, collapse spaces, strip.
  - `block_above`: break when `CITATION_LINE.match(s)`. Update its docstring.
  - `page_rows`: keep `label = ""`, updated on every line (table or not) that matches `CITATION_LINE`; pass `source_label=label` to `Row`. Add the field `source_label: str = ""` to `Row`.
  - Do not touch `tsv_rows` or the DPD layer.
  → verify: `uv run pytest tests/test_verify_key.py -v` all pass.

- [x] 1.4 Prove the effect on `verify_key.py` output.
  - Re-run both commands from 1.1 into `vk_after.txt`, `vk_after_dpd.txt` and `vk_after_dpd.tsv`.
  - `diff <(sed -E 's/[[:space:]]+[0-9]+\.[0-9]{3}$//' temp/sbs_check/vk_before.txt) <(sed -E 's/[[:space:]]+[0-9]+\.[0-9]{3}$//' temp/sbs_check/vk_after.txt)` → must be empty.
  - `diff temp/sbs_check/vk_before_dpd.tsv temp/sbs_check/vk_after_dpd.tsv` → every changed line must have bucket `EXAMPLE-CONFLICT` (check with `awk -F'\t'` on the `bucket` column).
  - Write the count of added and removed EXAMPLE-CONFLICT rows per source, with up to 5 examples each, into the "Proof" section below. If a non-EXAMPLE-CONFLICT line changes, stop and fix the parser; never accept it.
  → verify: the structural diff is empty, and the Proof section lists the TSV diff (or "no change").

- [x] 1.5 Phase gate: `uv run ruff check --fix scripts/verify_key.py tests/test_verify_key.py`, `uv run ruff format scripts/verify_key.py tests/test_verify_key.py`, `uv run pyright scripts/verify_key.py tests/test_verify_key.py`, `uv run --with pyrefly pyrefly check --min-severity warn scripts/verify_key.py`, `uv run pytest tests/test_verify_key.py -v`.
  → verify: all five commands are clean or pass.

## Phase 2 — one DPD-POS map (dpd-pali-courses, shared file)

Work in `/Users/deva/Documents/dpd-pali-courses`. First run `git status --short` there; if anything is dirty, report it and do not touch it.

- [x] 2.1 Record the courses "before" outputs into `temp/sbs_check/`:
  - `uv run python kamma/edits/scripts/verify_key.py --course all --dpd --report temp/sbs_check/before_dpd.tsv > temp/sbs_check/before_dpd.txt 2>&1`
  - `for f in docs/bpc_key/*_class.md docs/ipc_key/*_class.md; do echo "== $f"; uv run python kamma/edits/scripts/sbs_sync.py check "$f"; echo "exit $?"; done > temp/sbs_check/before_check.txt 2>&1`
  → verify: 29 `== ` headers in `before_check.txt` (`grep -c '^== '`), and every `exit` line is `exit 0`.

- [x] 2.2 Write a failing test in the courses `tests/test_sbs_sync.py` (gitignored there; keep its by-path loading):
  - `test_pos_ok_imperf_and_cs_are_verbs`: `pos_ok("imperf", "verb")` and `pos_ok("cs", "verb pr.3rd.sg")` are True;
  - `pos_ok("ger", "abs")` stays True;
  - `pos_ok("masc", "adj")` stays False.
  → verify: `uv run pytest tests/test_sbs_sync.py -v -k pos_ok` fails on the imperf/cs asserts. Paste the failure.

- [x] 2.3 In `kamma/edits/scripts/sbs_sync.py`:
  - add `from kamma.edits.scripts.dpd_check import headword_key_pos`;
  - delete its `NOUN_POS` and `VERB_POS`, after a `grep -rn "NOUN_POS\|VERB_POS"` in both repos shows no other user of the `sbs_sync` copies;
  - `pos_ok` uses `mapped = headword_key_pos(dpd_pos)`; keep `POS_ALIAS`.
  → verify: `uv run pytest tests/test_sbs_sync.py -v` all pass, and `uv run python kamma/edits/scripts/sbs_sync.py show dhamma --group class` runs from the courses root. From study-tools, `uv run python kamma/edits/scripts/sbs_sync.py show dhamma --group sbs_1` also runs. If the import fails when the script is run directly, stop and report (handoff 2 settled the import style; do not add path hacks).

- [x] 2.4 Courses proof and gate.
  - Re-run 2.1 into `after_*`.
  - `diff temp/sbs_check/before_check.txt temp/sbs_check/after_check.txt`: every changed line must be a removed `POS` issue whose dpd pos is `imperf` or `cs`.
  - The masked diff of `before_dpd.txt`/`after_dpd.txt` and the diff of the TSVs must be empty (`verify_key` does not use `pos_ok`).
  - Write every changed line into the Proof section, marked **owner gate: needs yes at review**.
  - Then run the gate on the shared file from the courses repo only: `uv run ruff check --fix kamma/edits/scripts/sbs_sync.py`, `uv run ruff format kamma/edits/scripts/sbs_sync.py`, `uv run pyright kamma/edits/scripts/sbs_sync.py`, `uv run --with pyrefly pyrefly check --min-severity warn kamma/edits/scripts/sbs_sync.py`.
  → verify: the diffs match the rule above, the Proof section lists the lines, and the gate is clean.

## Phase 3 — `sbs_check.py` sutta mode, end to end

- [x] 3.1 Write the test scaffold and failing sutta tests in `tests/test_sbs_check.py`:
  - Fixture `db(tmp_path, monkeypatch)`: SQLite with `dpd_headwords(id, lemma_1, pos, example_1, example_2)` and an `sbs` table with all the columns that `load_rows` and META read (`sbs_source_1..sbs_chapter_2`, `discourses_*`). Set `monkeypatch.setattr(sbs_sync, "DB", str(path))`.
  - Fixture pages are written under `tmp_path/docs/6-pali-class/suttas/` and `…/sbs-per-analysis/`. `sbs_check` must take its docs root as a parameter or derive the mode from the path parts `suttas` / `sbs-per-analysis`, so it does not depend on `ROOT_DIR`.
  - Tests (each fails for its own reason):
    - `test_sutta_clean_pair`: a `kallaṃ` row (id 20715, `ind`, SN22.59) whose example is a fragment of the page sentence, with the page POS `ind` → no issues.
    - `test_sutta_pos`: same, with the page POS `adj` → one POS issue for 20715.
    - `test_sutta_pos_dpd_example_flag`: the headword's `example_1` = the page sentence → the POS message ends with `DPD example = this sentence: question the key`.
    - `test_sutta_pali`: the SBS example differs by one letter → PALI.
    - `test_sutta_orphan`: an SBS row for SN22.59 whose text is not on the page → ORPHAN.
    - `test_sutta_no_sbs`: a page sentence with no row → NO-SBS.
    - `test_sutta_stub_rows_skipped`: a row with empty POS/Grammar/English plus an SBS row on that word with POS `masc` → no POS issue.
    - `test_sutta_continuation_table`: a table after a bold line, with no sentence, joins the previous sentence (its word's POS is compared).
    - `test_sutta_collection_h2_sources`: two `## [SN46.1](https://…)` / `## [SN46.2](https://…)` sections load rows of both sources and each sentence carries its own source.
    - `test_pairing_uses_shared_compare`: monkeypatch `sbs_check.compare` (the imported name) with a spy that records its arguments → called once per page, with `Sentence`s whose `translation == ""`.
    - `test_refuses_pat_and_tsv`: `main([".../bhikkhu-patimokkha/x.md"])` and `main(["data/patimokkha_word_by_word.tsv"])` return 1 and print a message.
  → verify: `uv run pytest tests/test_sbs_check.py -v` fails with ImportError (`scripts.sbs_check` missing). Paste it.

- [x] 3.2 Create `scripts/sbs_check.py` (one-sentence docstring first) with:
  - `build_sentences(text: str, file: str, source: str) -> tuple[list[Sentence], int]`: rows from `verify_key.page_rows(Doc(source, file), text)`; a new table starts when `row.line != previous + 1`; an empty `sentence` continues the previous `Sentence`; skipped tables are counted. `table` gets `(row.word_cell, f"{row.pos} {row.grammar}")` only when `row.pos.strip()` and `not is_stub(row)`. `Sentence.source` = `" ".join(cites(row.source_label))`.
  - `cites(label: str) -> list[str]`: the rules from the spec (split ` / `, leading `Book num(.num)*(-num)?` token, uppercase, no spaces, bare number inherits book).
  - `check_sutta(con, path) -> tuple[list[Issue], str, list[str]]`: sources = the union of the sentences' cites. No sources → skip message. `load_rows(con, "discourses", "s.discourses_source in (?,…)", tuple(sources))`, then `compare(sentences, rows, str(path), "discourses " + ",".join(sources))`.
  - `main(argv)`: argparse as in the spec. Resolve the mode from the path parts; refuse others; expand folders with `sorted(p.rglob("*.md"))`; print issues as `f"{i.kind:<7} {i.msg}"`; print the totals with `pr.summary`. Exit codes as in the spec.
  → verify: `uv run pytest tests/test_sbs_check.py -v -k "sutta or shared_compare or refuses"` all pass.

- [x] 3.3 Add a test for `cites`: `cites("SN 12.2 / VIBH 6.1 / VIBH 4.1.1") == ["SN12.2", "VIBH6.1", "VIBH4.1.1"]`, `cites("MN 27 / 38 / 51") == ["MN27", "MN38", "MN51"]`, `cites("TH 8.195 dhammika-theragāthā") == ["TH8.195"]`, `cites("SN 43.14 - 43 anatasutta etc") == ["SN43.14-43"]`, `cites("") == []`.
  → verify: `uv run pytest tests/test_sbs_check.py -v -k cites` passes. Also check the real data: `sqlite3 "file:/Users/deva/Documents/dpd-db/dpd.db?mode=ro" "select count(*) from sbs where discourses_source='SN43.14-43'"` returns 47, matching the token shape.

- [x] 3.4 Real sanity check: `uv run python scripts/sbs_check.py docs/6-pali-class/suttas/sn-22/22-59.md`.
  → verify: no output line contains `20715`; the exit code is 0.

## Phase 4 — per mode, META, `--since` / `--only`

- [x] 4.1 Write failing per tests:
  - `test_per_scope_from_index`: index row `1  Buddh'ādi-āmisa-pūjā  Dedication of Offerings  Homage to the Triple Gem  …/per-01-x/`; SBS rows in that chant and in another chant → only the first chant's rows are compared (the other's unpaired row gives no ORPHAN).
  - `test_per_sbs2_rows_compared`: a word carded in `sbs_*_2` of the same chant with a wrong POS → POS issue.
  - `test_per_two_chants_one_page`: a post-patimokkha-style page with two index rows (`…/post-patimokkha/#a`, `#b`) loads both chants.
  - `test_per_not_in_index_skipped`: a page with no index row → skip message, no issues, exit 0.
  - `test_meta_chapter`: page H1 `Thanksgiving Recitation` vs index `Thanksgiving Recitations` → META; `Sharing Of Merits` vs `Sharing of Merits` → no META.
  - `test_meta_title`: line-3 bold `Five Subjects for Frequent Recollection` vs index `Five Subjects for Frequent Reflection` → META; `DhammacakkappavattanaSutta` vs `pali_chant` `Dhammacakkappavattana-sutta` → no META.
  - `test_meta_citation_grouped`: 3 paired rows with `sbs_source_1 = "SN45.8"` under a page citation `DN 22.18` → exactly one META line containing `DN22.18`, `SN45.8` and `3 rows`; a `Thai` row → no META.
  - `test_meta_sutta_source_without_rows`: a sutta page citing SN56.27 with no rows → META.
  - `test_meta_sutta_db_source_without_page`: a folder run where the DB has `SN56.11` rows that no page cites → one META line with the count; a single-file run → no such line.
  - `test_since`: in a `git init` repo in `tmp_path`, commit a page, then edit one word's POS → `--since HEAD` shows only the new POS issue. A bad rev → exit 1 with a message.
  - `test_only`: `--only META` prints only META lines.
  → verify: `uv run pytest tests/test_sbs_check.py -v` fails only on the new tests. Paste the failure summary line.

- [x] 4.2 Implement:
  - `load_index(path) -> list[dict[str, str]]` (`csv.DictReader`, tab-delimited; missing file → message, exit 1).
  - `page_chants(index, page_path)`: index rows whose `link`, with any `#…` cut off and `/` stripped, ends with the page stem.
  - `check_per(con, path, index)`: rows from `load_rows` on `sbs_1` and `sbs_2`, `where = "s.sbs_chant_pali_N in (?,…)"`, concatenated → one `compare` call.
  - META helpers (`fold(s)` = NFC, casefold, drop non-letters/digits):
    - `meta_chapter_title(path, chants)`: H1 vs `chapter`; line-3 bold or each H2 vs `english_chant`/`pali_chant`. Report only when no page title matches its chant.
    - `meta_citation(sentences, rows, issues)`: `compare` returns no row → sentence pairs, and rebuilding them would copy its pairing. So the check is page-level. Page cites = the union of `cites()` over all sentences of the page. Paired rows = rows whose id is not in any ORPHAN issue. For each paired row whose source (`load_rows` column 3; split on whitespace, first token, uppercased) is not a page cite and not in `TRADITIONS = {"THAI", "TRAD", "MJG", "SRI"}`, count it per source. Emit one META line per source: `{path} page cites {…} | sbs_source {src}: {n} rows`.
    - `meta_sutta_sources(con, pages_sources, folder_run)`: a page source with no row → META; on a folder run, `select discourses_source, count(*) … group by 1` for sources no page cites → one META line each.
  - `--since`: `build_sentences` takes the page text, not a path. Parse `text_at(path, rev)` the same way, run the same check, and keep `new_since(now, then)`.
  - `--only`: filter after `--since`.
  → verify: `uv run pytest tests/test_sbs_check.py -v` all pass.

- [x] 4.3 Phase gate on `scripts/sbs_check.py tests/test_sbs_check.py`: ruff check --fix, ruff format, pyright, `pyrefly check --min-severity warn`, `uv run pytest tests/test_sbs_check.py -v`, `uv run pytest tests/test_verify_key.py -v`.
  → verify: all clean or pass.

## Phase 5 — real-data baseline and docs

- [x] 5.1 Run over all the data:
  - `uv run python scripts/sbs_check.py docs/6-pali-class/sbs-per-analysis > temp/sbs_check/baseline_per.txt 2>&1`
  - `uv run python scripts/sbs_check.py docs/6-pali-class/suttas > temp/sbs_check/baseline_sutta.txt 2>&1`
  - Time both with `time`.
  → verify: both exit 0; the files end with the count lines; the per file mentions 77 files (76 checked + 1 skipped as not in the index); the sutta file mentions 58 files (3 skipped as having no citation).

- [x] 5.2 Spot-check 5 examples per kind per group against the DB, with `uv run python kamma/edits/scripts/sbs_sync.py show <id> --group <g>` and the page line.
  - Sort sutta ORPHANs into "convention" (ṃ/ṅ, apostrophe, fragment) vs "real drift".
  - Record any false positive that shows a bug in this script's code (not a known `compare` limit), and fix it before going on.
  → verify: the Baseline section below has the counts table (kind × group), 5 checked examples per kind with their verdicts, and the run times.

- [x] 5.3 Write the baseline where handoff 5 reads it.
  - In `kamma/draft/5-sbs-sync-preexisting.md` → Inputs, add under the existing first bullet: the date, the commands, and the counts table from 5.1, marked "lower bounds; sutta ORPHAN mostly spelling convention (see thread `20261127_sbs_check`)".
  - Do not edit anything else in that file.
  → verify: `git diff kamma/draft/5-sbs-sync-preexisting.md` shows only that addition. (The file is untracked: `git status` shows `??`. Diff it against a copy saved before the edit, `temp/sbs_check/h5_before.md`.)

- [x] 5.4 Register the script.
  - README.md → Script Registry: one entry for `scripts/sbs_check.py` with usage, in the style of the `verify_key.py` entry.
  - `kamma/tech.md` → Content Improvement & Quality Assurance: one bullet saying it is read-only, says what it compares, and that its pairing is shared `sbs_sync.compare` (edit in dpd-pali-courses).
  - In the same tech.md section, update the `verify_key.py` bullet with one clause on `source_label`.
  → verify: `grep -n "sbs_check" README.md kamma/tech.md` shows both entries; `grep -n "source_label" kamma/tech.md` shows the clause.

- [x] 5.5 Final gate.
  - Re-run the 1.5 and 4.3 gates.
  - `git status --short` in both repos: only the expected files are changed:
    - study-tools: `scripts/sbs_check.py`, `scripts/verify_key.py`, `tests/test_sbs_check.py`, `tests/test_verify_key.py`, `README.md`, `kamma/tech.md`, `kamma/draft/5-…`, the thread folder;
    - courses: `kamma/edits/scripts/sbs_sync.py` (+ its gitignored test).
  - Draft one commit message per repo in the Proof section.
  → verify: all gates pass; the status lists match; the commit messages are drafted.

## At `/kamma:4-finalize` (owner request, 2026-11-27)

- [ ] F.1 After the commit(s), add a completion note at the very top of `kamma/draft/4-sbs-check-study-tools.md`, in the style of `kamma/draft/2-courses-shared-core.md`: `**Implemented:** study-tools \`<hash>\`, dpd-pali-courses \`<hash>\` (thread \`20261127_sbs_check\`, <date>).` Use the real hashes from `git log -1 --format=%h` in each repo; if a repo has no commit, leave it out.
  → verify: line 1 or 2 of the draft holds the note, and `git cat-file -t <hash>` prints `commit` for each hash.

## Proof

(Filled in during execution: the 1.2/2.2/3.1/4.1 failure output, the 1.4 verify_key diff, the 2.4 courses diff marked **owner gate**.)

### 1.2 failing tests (before implementation)
`4 failed`: three `AttributeError: 'Row' object has no attribute 'source_label'`, one `AssertionError: assert 'Buddha-paṭha...jāti saṃsāraṃ' == 'aneka-jāti saṃsāraṃ'`.

### 1.4 verify_key before/after (2026-11-27)
- Structural output (`verify_key.py`, timing masked): **identical**.
- `--dpd` console output: identical except the report filename line.
- `--dpd` TSV: 2 changed lines, both bucket `EXAMPLE-CONFLICT`: 1 removed (`per-25-the-dhamma-in-brief.md` line 12 `mahāpajāpatī`), 1 added (`per-42-yatha-vari-vaha.md` line 12 `vahā`). Total EXAMPLE-CONFLICT rows before: 401.
- `tests/test_verify_key.py`: 98 passed; ruff, pyright, pyrefly clean.

### 2.2 failing test
`assert m.pos_ok("imperf", "verb")` → `AssertionError: assert False`.

### 2.4 courses before/after (**owner gate: needs yes at review**)
- `sbs_sync.py check` on all 29 key files: **no changed line** (diff empty), so no POS issue in the courses output depended on `imperf`/`cs`.
- `verify_key.py --course all --dpd`: console and TSV unchanged.
- `tests/test_sbs_sync.py`: 38 passed. `sbs_sync.py show dhamma` runs from courses and from study-tools. ruff, pyright, pyrefly clean.
- Change: `sbs_sync.py` imports `headword_key_pos` from `dpd_check`; its `NOUN_POS`/`VERB_POS` deleted (no other user in either repo); `pos_ok` keeps `POS_ALIAS`.

## Baseline

(Filled in at 5.2: counts per kind × group, examples, run times.)

Run 2026-11-27 (all exit 0; `baseline_per.txt` / `baseline_sutta.txt` in `temp/sbs_check/`):
- `uv run python scripts/sbs_check.py docs/6-pali-class/sbs-per-analysis`: 0.66 s, 76 of 77 pages checked (anumodana not in `sbs_index.csv`), 2 tables without a sentence skipped.
- `uv run python scripts/sbs_check.py docs/6-pali-class/suttas`: 0.52 s, 55 of 58 pages checked (3 index pages have no citation).

| group | PALI | POS | ORPHAN | NO-SBS | META | total |
| --- | --- | --- | --- | --- | --- | --- |
| per | 170 | 214 | 200 | 119 | 37 (chapter 2, title 5, citation 30) | 740 |
| sutta | 25 | 39 | 274 | 79 | 77 (page source without rows 1, DB source cited by no page 76) | 494 |

Sutta counts equal the prototype (PALI 25, POS 39, ORPHAN 274, NO-SBS 79). Per differs from the prototype as expected (index scope instead of titles).

Spot checks (against the DB with `sbs_sync.py show`, `sqlite3`, and the page text). No bug in `sbs_check.py` found, except one layout artefact (below).
- per POS: `cattāri` card vs page `adj` (real); `nāmarūpapaccayā` DPD `ind` vs page noun, flagged "question the key" (real); `appamatta` DPD `pp` vs `adj`, `nu kho` `idiom` vs `ind` (classification, a "no conflict" candidate for handoff 5).
- per ORPHAN: id 28922 (`so... aparena samayena...`: SBS keeps an ellipsis, page has the full text: convention); id 14392 (`karaṇīyam'atthakusalena…`: no page contains it: real drift or page gap); the `Thai` chant row for per-01 (a tradition row with no page text).
- per NO-SBS: per-06:402 `sabbe saṅkhārā aniccā` (DB has it only in the `Ti-lakkhaṇā` chant: real); per-49:76 `buddha-dassana-kālo…` (no DB row: real).
- per PALI: per-44:34 `paṭibhānado` (page) vs `paṭibhāṇado` (DB): real spelling difference; per-06:422 `otiṇṇ'āmha` vs `otiṇṇā-amha`: convention.
- per META: chapter `Thanksgiving Recitation(s)` (per-42), title `Recollection`/`Reflection` (per-35, per-36), `Paṃsu-Kūla for the Dead` (per-69): as the spec predicted; 30 citation lines are mostly pages without a citation line (`page cites []`) and the SBS-side `TH195` vs page `TH8.195` (real format difference).
- sutta ORPHAN, 5 checked, all convention/fragment: SN43.1,43.14-43 `acchariyaṃ…` (ellipsis); SN45.5 `sāvatthinidānaṃ. atha kho sambahulā…` (SBS keeps the opening the page drops); SN12.15 `upāy'upādān'ābhinivesa-vinibandho` (sandhi marks); SN22.82 and SN35.246 (`vedanā…` ellipsis expansions). Real drift is in PALI, e.g. MN107 `viharati` (page) vs `vihāsiṃ` (DB, first-person repetition).
- sutta NO-SBS: 5 of the 79 are layout artefacts: the five collection files have a TOC link line and an instruction line above the "example:" table, so they become one junk sentence (e.g. `asankhata-samyutta-sn-43.md:13`). Reported, not special-cased (spec assumption).
- sutta META: `SN56.27` page source has no rows; 76 DB sources (e.g. `SN56.11`, `SN56.48` 14 rows) are cited by no page; this is the mirror of the per chants holding them.

## Implementation notes (deviations from the spec, 2026-11-27)

- META messages are `<page> | chapter|title|citation | detail`, so tests and `grep` can tell the kinds apart (a bare word would match the file path).
- Citation META (per) compares each SBS `sbs_source` through `cites()` first (so `Dhp 153` equals `DHP153`), and falls back to its first token; the tradition rule applies to that token.
- `Sentence.table` uses `Row.word_cell`, as specified; no `ṁ` folding is added.
- The DB-sources-without-page META runs on any sutta folder run (as specified), not only on the whole `suttas/` folder; it is skipped with `--since`.
- `tests/` is gitignored in study-tools (commit `4a351492`): `tests/test_sbs_check.py` needs `git add -f` if it should be committed; `tests/test_verify_key.py` is already tracked.
- Smoke gate: no full-suite run (project memory); ran the three affected test files `tests/test_dpd_example_rule.py`, `tests/test_sbs_check.py`, `tests/test_verify_key.py` (136 passed) and courses `tests/test_sbs_sync.py` (38 passed).

## Draft commit messages

study-tools:

```
feat: add sbs_check.py, a read-only per/sutta check against the SBS table

verify_key.py gains Row.source_label and block_above stops at the citation
line (86 per sentences cleaned; only 2 EXAMPLE-CONFLICT rows change).
sbs_check.py reports PALI, POS, ORPHAN, NO-SBS and META using the shared
sbs_sync.compare. Registered in README and kamma/tech.md; baseline counts
added to handoff 5.
```

dpd-pali-courses:

```
refactor: sbs_sync.pos_ok uses dpd_check.headword_key_pos

One DPD-POS map; imperf now counts as verb. cs (conjugational sign) is
removed from dpd_check.VERB_POS: it is a grammar term, not a verb. The 29
key files give the same sbs_sync check and verify_key output as before.
```

### Review: `cs` removed from `dpd_check.VERB_POS` (owner request, 2026-11-27)
- Owner: cs is a conjugational sign, a grammar-book term, never a POS in our materials. 28 DPD headwords have `pos = cs`; 3 have SBS rows, none with an example, so no checker compares them.
- Before/after (`temp/sbs_check/cs/` in both repos): courses `sbs_sync.py check` on 29 key files, courses `verify_key --course all --dpd` (console + TSV), study-tools `verify_key --dpd` (console + TSV) and `sbs_check.py` on per and suttas: **all identical**.
- Courses test renamed `test_pos_ok_imperf_is_verb_cs_is_not` (failed before the change, passes after); courses `test_sbs_sync.py` + `test_verify_key.py` 106 passed; study-tools three test files 137 passed.
