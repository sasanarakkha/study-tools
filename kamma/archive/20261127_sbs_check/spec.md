# Spec: read-only SBS check for per and sutta pages (`scripts/sbs_check.py`)

**Thread type:** feature · **Source handoff:** `kamma/draft/4-sbs-check-study-tools.md` · **Follow-up:** `kamma/draft/4.5-epub-check.md` (checks against the epub; runs before handoff 5)

## Overview

The SBS table in dpd-db (`/Users/deva/Documents/dpd-db/dpd.db`, or `$DPD_DB`) holds this repo's sentences:
- `sbs_1` / `sbs_2` groups (`sbs_source_N`, `sbs_sutta_N`, `sbs_example_N`, `sbs_chant_pali_N`, `sbs_chant_eng_N`, `sbs_chapter_N`) for the per pages in `docs/6-pali-class/sbs-per-analysis/`: 3 559 + 426 rows.
- the `discourses` group (`discourses_source`, `discourses_sutta`, `discourses_example`) for `docs/6-pali-class/suttas/**`: 3 773 rows, 162 sources.

Nothing tells whether the pages and SBS still agree. The four audit-apply commits (`a5a64aef`, `2b258083`, `c3abb294`, `082cd756`) certainly put them out of step. This thread adds a read-only checker. Its baseline counts are the input for handoff 5, the one-time sync.

Its pairing and issue logic are **not** new: they come from the shared `kamma.edits.scripts.sbs_sync` (`load_rows`, `compare`, `text_at`, `new_since`, `norm`, `connect`), which lives in dpd-pali-courses and is folder-linked here through `kamma/edits/scripts`. Page parsing comes from `scripts/verify_key.py`. New code covers only what is specific to this repo: grouping table rows into `Sentence`s, choosing which SBS rows a page is compared with, and `META`.

## What it should do

### CLI

```
uv run python scripts/sbs_check.py <path> [--since <rev>] [--only PALI POS META ORPHAN NO-SBS] [--index <sbs_index.csv>]
```

- `<path>` is a file or folder under `sbs-per-analysis/` (→ per mode) or `suttas/` (→ sutta mode). A folder runs every `*.md` in it, recursively.
- The TSV, `bhikkhu-patimokkha/` and any other path are refused with a message and exit 1. There is no SBS group for this repo's Pātimokkha data, and the script never reads `pat_*`.
- `--index` defaults to `<dpd-db dir>/shared_data/sbs_csvs/sbs_index.csv`, where `<dpd-db dir>` is the folder of `sbs_sync.DB`.
- `--since <rev>`: show only issues that are new compared with the page at that git rev (`sbs_sync.text_at` + `new_since`).
- `--only`: filter the issue kinds.
- Output: one line per issue (`KIND  message`, as `sbs_sync.py check` prints them). It ends with counts per kind and per group, and says the counts are lower bounds.
- Exit 0 whether or not issues are found (it is a report). Exit 1 only for a bad path, a missing DB/index, or a git rev that cannot be read.
- Read-only: `connect(write=False)`. There is no `--apply`.

### Building `Sentence`s (both modes)

- Read each page with `verify_key.page_rows` into `Row`s.
- Consecutive rows of one table form a `sbs_sync.Sentence(line, source, pali=row.sentence, translation="", table=[(word cell, f"{pos} {grammar}")])`.
- A table with an empty `sentence` continues the previous `Sentence`: its rows join that table. This is the split-verse case, a table right after a bold translation line, found 17 times in per and 4 in sutta. If there is no previous sentence, the table is skipped and counted.
- Rows with an empty POS, including stub rows (`verify_key.is_stub`), are left out of `table`. They have no POS to compare; otherwise `compare` would report a false POS issue for every one. The sentence itself still pairs, so PALI/ORPHAN still work for the five stub files.
- `translation=""` always: these groups have no translation column, so `compare` never gives TRANS.

### Which SBS rows a page is compared with

- **per:** `sbs_index.csv` (dpd-db's chant list; tab-separated: `index`, `pali_chant`, `english_chant`, `chapter`, `link`) gives each page's chant. The `link` ends with the page stem (`…/per-01-dedication-of-offerings/`, `…/post-patimokkha/#preliminary-homage`).
  - Rows = `load_rows` on `sbs_1` and `sbs_2` where `sbs_chant_pali_N` is one of the page's chants.
  - `post-patimokkha.md` has two chants (index rows 76, 77) and is compared with both.
  - A page that is not in the index (`word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md`) is skipped with a message.
  - `sbs_1` and `sbs_2` rows are passed to one `compare` call, so a word carded twice is checked in both.
- **sutta:** rows = `load_rows(con, "discourses", "s.discourses_source in (…)", sources)`. The sources are the normalised citations of the page's sentences (see `source_label` below).
  - Example: `# [SN 22.59](…) Anattalakkhaṇasutta` → `SN22.59`.
  - The five collection files cite per H2: `## [SN46.1](…) himavantasutta`.
  - A page with no citation is skipped with a message. These are the index pages `khandha-samyutta-sn-22.md`, `sacca-samyutta-sn-56.md` and `salayatana-samyutta-sn-35.md`.

### `verify_key.py` changes (owner approved, 2026-11-27)

1. **`Row.source_label: str`**: the nearest line above the table whose text starts with a markdown link to an `http(s)` URL, after leading `#`, `*` and list marks. Links are reduced to their labels and `*`/`#` are removed. Examples: `SN 22.59 Anattalakkhaṇasutta`, `SN 12.2 / VIBH 6.1 / VIBH 4.1.1`, `TH 8.195 dhammika-theragāthā`, `Snp 66 [v 949]`. Relative links (the `← previous chant` footer, the collection TOC lines) do not count. Sutta H1/H2 links are covered by the same rule.
2. **`block_above` stops at such a citation line.** Today, 86 of 754 per sentences contain the citation line, and sometimes the Pāli chant subtitle, e.g. `Buddha-paṭhama-bhāsita\n[Dhp 153](…)\naneka-jāti…`.
   - This changes the sentence that `--dpd` EXAMPLE-CONFLICT reads.
   - Proof: run `verify_key.py` and `verify_key.py --dpd --report temp/…` before and after, and report every changed line. The structural output must be byte-identical; only EXAMPLE-CONFLICT rows may change.
3. Tests for both in `tests/test_verify_key.py`.

`sbs_check.py` turns a `source_label` into citations with a small local `cites(label) -> list[str]`:
- split on ` / `;
- take each part's leading `Book number(.number)*(-number)?` token, uppercase, no spaces;
- a bare number inherits the book of the part before it: `MN 27 / 38 / 51` → `MN27`, `MN38`, `MN51`.

### Issue kinds

- `PALI`, `POS` (with ` | DPD example = this sentence: question the key`), `ORPHAN`, `NO-SBS`: from `sbs_sync.compare`, unchanged. The `scope` string is the chant (per) or the source list (sutta).
  - `NO-SBS` is shown unfiltered. A prototype gave moderate numbers (~180 per, ~80 sutta), and `--only` can hide it.
  - No change to `compare` is planned.
- `META` (new, report only):
  - per, chapter: the page H1 differs from the chant's `chapter` in `sbs_index` (casefold, punctuation folded). Example: per-42 `Thanksgiving Recitation` vs `Thanksgiving Recitations`. dpd-db sets `sbs_chapter_N` from the index, so this is page vs DB.
  - per, title: the page's chant title (line-3 bold for per-NN, H2 for post-patimokkha) matches neither `english_chant` nor `pali_chant` of its index row (same folding). Examples: per-35 `Five Subjects for Frequent Recollection` vs `… Reflection`; per-69 `Paṃsu-Kūla for the Dead` vs `Reflections on Death`.
  - per, citation (page level): paired rows (not ORPHAN) whose `sbs_source_N` is none of the page's citations (the union of `cites()` over its sentences). One line per such source, with a row count. Page level, because `compare` returns no row → sentence pairs, and rebuilding them would copy its pairing. Rows with tradition sources `Thai`, `Trad`, `MJG`, `Sri Lanka` are skipped. Example: per-22 page `DN22.18` vs SBS `SN45.8`, ~100 rows.
  - sutta, citation: a page source with no `discourses` rows. On a folder run, also one line per `discourses_source` in the DB that no page cites, with its row count (e.g. `SN56.11`, which the per chants hold).
  - Comparing citations with the epub is handoff 4.5, not this thread.

### Shared POS map (deferred here from handoff 2; dpd-pali-courses, owner gate)

`sbs_sync.pos_ok` has its own `NOUN_POS` / `VERB_POS`. `dpd_check` has `NOUN_POS`, a `VERB_POS` that also holds `imperf` and `cs`, and `headword_key_pos()`.
- Change: `sbs_sync.pos_ok` uses `dpd_check.headword_key_pos`, and its own two sets are deleted. It keeps `POS_ALIAS` (`ger` → `abs`), which `dpd_check` does not have.
- `dpd_check` imports nothing from `sbs_sync`, so this creates no import cycle.
- Effect: a DPD `imperf`/`cs` headword now counts as `verb`, so some POS issues in the courses `check` output disappear.
- Proof in dpd-pali-courses: `sbs_sync.py check` on all 29 key files and `verify_key.py --course all --dpd`, before and after. Report every changed line and get the owner's yes before accepting it. Also run that repo's `tests/test_sbs_sync.py` (it loads the file by path) and run the CLI from both repos.

## Assumptions & uncertainties

Verified this session (2026-11-27):
- Handoff 2 is implemented (courses `db06a7df`, study-tools `dd4c0a66`). `load_rows`, `compare`, `text_at` and `new_since` exist in `sbs_sync`. `Row.sentence` and `Row.headword_ids` exist in `verify_key.py`; `Row.source_label` does not.
- `sbs_index.csv` has 77 rows, and every `sbs_chant_pali_1/2` value in the DB is one of its `pali_chant` values. 76 per pages are in it; the anumodana page is not.
- The `kallaṃ` sanity pair works with this design. In a throwaway prototype (deleted), sbs 20715 (`kallaṃ`, SN22.59) was paired through a fragment match and gave no issue.
- Prototype issue sizes, for design only and **not the baseline**:
  - per: PALI 131, POS 200, ORPHAN 199, NO-SBS 177 (title-based scope; the index scope will differ);
  - sutta: PALI 25, POS 39, ORPHAN 274, NO-SBS 79;
  - whole run: ~6 s.
- **Sutta ORPHANs are mostly spelling-convention noise, not drift.** SBS writes `yaṅ'kiñci` / `tasmā't'iha` where the page has `yaṃ kiñci` / `tasmātiha`. SBS also cards fragments such as `evaṃ me sutaṃ, ekaṃ samayaṃ…` where the page drops `evaṃ me sutaṃ`. Owner decision: report them and leave the judging to handoff 5. `sbs_sync.norm` is not changed here.

Assumptions:
- Pages with a different layout (the `pubbakicca-analysis.md` H1 is not a chapter; `per-64` has a bold Pāli line, so its tables have no sentence) give some META or skipped-table lines. They are reported, not special-cased.
- The `cites()` rules cover the label shapes seen so far. Odd labels give citation META lines that the baseline report spot-checks.
- Known `compare` limits stay: the bold word is not always the text's form; `<b>`-split rows and spelling variants are not grouped; a word twice in a sentence is not handled; compound-part cells (`sammā-`) do not match a whole bold word. Hence lower bounds.

## Constraints

- No DB writes, no `docs/` or TSV changes.
- No `sys.path` hacks or `importlib` by path. Imports are `from kamma.edits.scripts.sbs_sync import …` and `from scripts.verify_key import …`.
- New file starts with a one-sentence docstring. Use `from tools.printer import printer as pr` for status lines.
- Shared-code changes (`pos_ok`) are made in `../../dpd-pali-courses` only, behind the owner gate. Run the Python gate on shared files from dpd-pali-courses only, and never run ruff on study-tools `scripts/` as a folder.
- Python gate on every touched file: `ruff check --fix`, `ruff format`, `pyright`, `pyrefly check --min-severity warn`. Tests run by path only: `uv run pytest tests/test_sbs_check.py -v` and `uv run pytest tests/test_verify_key.py -v`. Never a bare `pytest`.
- No commits by the agent; draft the commit messages, one per repo.

## How we'll know it's done

1. `tests/test_sbs_check.py` (fixture SQLite DB with a few `sbs` + `dpd_headwords` rows, a fixture `sbs_index.csv`, fixture pages in `tmp_path`). There is one test per kind and per format, and each fails for its own reason. One test proves the pairing comes from `sbs_sync.compare` by monkeypatching it.
2. `tests/test_verify_key.py` has new tests for `source_label` and for `block_above` stopping at a citation line, and all its tests pass.
3. The `verify_key.py` before/after proof is reported. The structural output is identical; every EXAMPLE-CONFLICT change is listed.
4. The `pos_ok` change has its courses before/after diff reported, and the owner has said yes.
5. The real-data run is done by the agent on all 77 per files and all 58 sutta files. It reports counts per kind and per group, plus 5 examples per kind spot-checked against the DB. For sutta ORPHANs, the examples are sorted into "convention" vs "real drift".
6. `uv run python scripts/sbs_check.py docs/6-pali-class/suttas/sn-22/22-59.md` reports no issue for sbs 20715.
7. The baseline counts are written into the thread's handoff and into `kamma/draft/5-sbs-sync-preexisting.md` → Inputs.
8. `scripts/sbs_check.py` is registered in README.md (Script Registry) and `kamma/tech.md` (Content Improvement & QA).

## What's not included

- Checks against the epub, for Pāli or citations (handoff 4.5).
- Any sync or DB write (handoff 5).
- Changing `sbs_sync.norm` or `compare`.
- A NO-SBS limit by sutta `ID`. `Row.headword_ids` is not used for pairing; `compare` pairs by sentence.
- The `pat_*` columns and the Pātimokkha TSV.
