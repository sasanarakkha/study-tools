# Draft: mark sandhi/compound parts with hyphens instead of `\#` in study-tools

**Created:** 2026-12-02 · **Run with:** kamma thread in study-tools (`/kamma:1-plan`) · **Model to copy:** `../../dpd-pali-courses` → `kamma/archive/20261202_sandhi-comp-parts-marking/` (spec, plan, `convert_parts.py`) and the rule "Parts of sandhi and compounds" in `kamma/edits/common.md` (shared, symlinked here)

## Problem

- **The courses repo has changed the notation.** In its keys a part of a sandhi or compound is now written with hyphens next to the Pāḷi word (`na-` / `-ahaṃ`; depth = number of hyphens: `brahma--`, `---samudaya`), no longer with a `\#` prefix (`\#na`, `\#\#brahma`). The rule is in `common.md`.
- **Study-tools still uses `\#`** in its tables, and `- ` in the Pātimokkha data (see below).
- **Shared tooling already knows both.** `kamma/edits/scripts/sbs_sync.py` (linked into study-tools) strips leading and trailing hyphens as well as `\#`; `verify_key.py` in the courses repo accepts both. Study-tools' own `scripts/verify_key.py` still reads `\#` only (`clean_word` strips a leading `#`).

## Survey (2026-12-02, `docs/`)

- 54 files with `\#`, mostly `docs/6-pali-class/`: 618 `\#` parts, 57 `\#\#`, 2 `\#\#\#` (first-cell counts as in the courses repo).
- `data/patimokkha_word_by_word.tsv`: parts are marked in the `pali` column with a `- ` prefix: 1,024 rows `- word`, 88 rows `- - word`, 4 rows `- - - word` (for example `- sammā`, `- sambuddhassa`). The pages in `docs/6-pali-class/bhikkhu-patimokkha/` are generated from it by `scripts/generate_patimokkha.py`, so the TSV and the script change, not the generated pages.

**Recount of first cells in tables (2026-12-28, `docs/6-pali-class/`):** `\#` alone does not cover the per pages.

| Folder | `\#` / `\#\#` / `\#\#\#` | `x-` | `\>` / `\>\>` |
| --- | --- | --- | --- |
| `sbs-per-analysis` | 128 / 8 / 0, only `pubbakicca-analysis` | 842 in 73 files | 74 / 12 |
| `suttas` | 347 / 49 / 2 | 1 | none |
| `advanced` | 151 / 0 / 0 | 267 in 3 files | 2 / 0 |

In the `x-` rows of the per pages the last part has no mark: `sammā-`, then `sambuddhassa`.

## Design (same conversion as the courses repo)

1. **Notation.** Hyphen count = depth (`\#` → 1, `\#\#` → 2, `\#\#\#` → 3). First part `x-`, last `-x`, middle `-x-`; level 2 `brahma--` / `--cariyassa`; level 3 `x---` / `---y`. The hyphen sits next to the Pāḷi word: inside bold (`**-phuseyyaṃ**`), before an annotation or footnote ref (`**samaṇa-** [ca]`). Siblings are the consecutive marked rows of the same depth under one parent; deeper rows may sit between them; a shallower row ends the group. `\>` counts as `\#`. In a group of `x-` rows without a marked last part, the first unmarked row after them is the last part (`sambuddhassa` → `-sambuddhassa`); doubtful groups are listed, not guessed.
2. **Reuse the script.** `../../dpd-pali-courses/kamma/archive/20261202_sandhi-comp-parts-marking/convert_parts.py` does the grouping, reports (never guesses) one-member groups and unparseable cells, and lists every group of 4+ parts for a hand check. Its file list is hard-coded to the courses repo (`KEY_FILES`); copy it into this repo's thread and point it at `docs/**/*.md`, or add a folder argument. Study-tools prints and checks follow `tools/printer.py` there too.
3. **TSV.** First change `scripts/work_with_csv/pat_for_anki.py` in dpd-db: it turns the hyphen form back into `- word` (one `- ` per depth) before it picks the first occurrences, because the `pali` cell is the key of the Anki note. Do not strip the marks (2,154 notes would become 2,020) and do not use the hyphen form as key (2,187). Check: `anki_patimokkha.csv` built before and after the conversion is identical; only then run the Anki update. `- paripucchāmi` and `- paṭidesemi` have no sibling row (`iti` is not listed) and become `paripucchāmi-`, `paṭidesemi-`. Then convert `data/patimokkha_word_by_word.tsv` in the `pali` column: `- ` → one hyphen by position, `- - ` → two, `- - - ` → three, using the same sibling rule on the sentence's consecutive rows. Check the deeper forms by hand first (88 + 4 rows). Then change `scripts/generate_patimokkha.py` so the generated pages carry the hyphen form (and read the hyphen form in the TSV), and regenerate; never edit the generated pages. Study-tools' `scripts/verify_key.py` reads the TSV (`pali` column): teach it the hyphen form.
4. **Checker.** `scripts/verify_key.py` (study-tools): treat a first cell as a part row if it starts with `\#` or its word starts or ends with `-`; after the conversion drop `\#`. Check whether any study-tools key has real words ending in a hyphen (the courses repo's `bpc_key` does: `sammā-`); if so restrict the hyphen rule to the folders that use parts.
5. **Explaining footnotes.** None in this repo (owner, 2026-12-28).
6. **Builds.** Two hyphens or more are turned into dashes by pandoc's `smart` extension in the DOCX build (`--` → `–`, `---` → `—`). The courses repo escapes hyphen runs of 2+ next to a word character in table lines (`escape_part_hyphens` in `scripts/generate_docx.py`); if study-tools has a DOCX or Anki export through pandoc, do the same there. MkDocs and the PDF build have no smart-dash step (verified in the courses repo; check here).
7. **Remove the fallback.** After this repo is converted, remove the `\#` support from the shared `kamma/edits/scripts/sbs_sync.py` (and from the courses repo's `verify_key.py`).
8. **Record.** The rule is already in `kamma/edits/common.md` (shared). Add a pointer in this repo's `AGENTS.md` if table notation is described there.

## Owner decisions (2026-12-28)

- **Footnotes:** none here.
- **Scope:** only `docs/6-pali-class/` and the TSV.
- **TSV deeper forms:** `- - ` is depth 2, `- - - ` depth 3.
- **Flagged groups:** groups of 4+ parts and everything the script flags go to the owner as one list.
- **`\>` rows and unmarked last parts:** converted too (Design 1).
- **Anki:** the notes stay the same (Design 3).
