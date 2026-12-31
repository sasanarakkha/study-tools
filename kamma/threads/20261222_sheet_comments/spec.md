# Spec: apply the last Pātimokkha sheet comments, then retire the sheet

**GitHub issue:** [#31 Patimokkha: Apply latest changes from Sheet to md](https://github.com/sasanarakkha/study-tools/issues/31). Keep the number in the plan, the commit message and the finalize comment; close it at finalize.

**Start condition:** the owner's last 2 Pātimokkha classes are finished. New comments are still being added until then.

## Overview

The owner comments on the Pātimokkha word-by-word analysis in a Google Sheet during class:
<https://docs.google.com/spreadsheets/d/1rS-IlX4DvKmnBO58KON37eVnOZqwfkG-ot-zIjCuzH4/edit?gid=1426532622#gid=1426532622>

The sheet has been frozen since 2026-11-11. The source of truth is `data/patimokkha_word_by_word.tsv`; the pages in `docs/6-pali-class/bhikkhu-patimokkha/` are generated from it, and the dpd-db Anki deck reads it too. This thread collects the open comments by script, settles each one with the owner, applies the result to the TSV, and retires the sheet.

## What it should do

1. Extract every open comment with its cell and replies from an `.xlsx` that the owner downloads while logged in, and pair it with its TSV row.
2. Give the owner a list to discuss, and record for each comment the exact old and new text, or "no change" with a reason.
3. Apply the approved list to the TSV and regenerate the pages.
4. Replace the links to the sheet in `docs/`, then close #31. The owner removes the sheet.

## Verified facts (2026-12-22)

- **Public export has no comments.** The logged-in download has them in `xl/threadedComments/threadedComment1.xml`: `ref` (cell), `dT`, `personId`, `id`, `done` (`1` = resolved), and `parentId` on replies. Names are in `xl/persons/person.xml`.
- **Trial download:** 82 entries, 62 threads, 31 open and 31 resolved. The website showed 30 open; the difference is unexplained.
- **Rows line up.** Sheet row N is CSV record N (header = 1) of the TSV as frozen in commit `8bbc16bb`; both have 6,768 records. This is the record number, not the physical line: some cells contain line breaks.
- **Columns:** sheet column A is `#`, which the TSV doesn't have. Sheet column B is TSV column 1 (`x`), C is `pali`, and so on.
- **Direct edits:** compared with the frozen TSV, ignoring `<b>` tags and whitespace, the sheet differs in one cell, C6099 ("over-large morsel [of food]" → "over-large lump of food").
- **The current TSV differs from the sheet in about 700 places** because of later fixes.
- **Root meanings (2026-12-31):** the `root` column now follows DPD `root_meaning` (thread `20261231_root_meanings`), which changed 656 `root` cells and one `construction` (SA 2 `aṅgassa`). With earlier fixes, 676 `root` cells now differ from the frozen TSV.
- **Parsing:** the sheet's TSV export doesn't escape quotes, so read it with `csv.QUOTE_NONE`; the local TSV uses normal CSV quoting.
- **Sheet links in `docs/`:** `docs/5-anki/2-patimokkha/1-patimokkha-word-by-word.md` and `docs/6-pali-class/2-patimokkha-class.md`. Both already link to the website pages as well.

## Assumptions & uncertainties

- Nobody inserts, deletes or sorts sheet rows before the final download. If they do, match rows by content against the frozen TSV.
- The current TSV also has 6,768 records, but later threads may add or remove rows: match by frozen row content, not only by number.
- "remove brakets" is assumed to mean `[ ]`, not `( )`. Its scope is open.

## Constraints

- Never re-import the sheet: it would undo later fixes.
- Never edit the generated pages. Never invent a value; ask.
- Nothing is edited before the owner approves the final list.
- `docs/` data preservation: replacing the sheet links must not lose other content.
- Follow the `edit-all` skill (`kamma/edits/guide.md`) for the TSV edits.

## How we'll know it's done

- Every open comment of the final download is applied or closed with a reason.
- `scripts/verify_key.py` exits 0, the Pātimokkha tests pass, and the diff shows only approved changes.
- No link to the sheet is left in `docs/`.
- #31 is closed with a summary.

## What's not included

- Applying the audit of the Pātimokkha (`kamma/audit/units/patimokkha.md`; the old list is closed, in `kamma/archive/audit/pat-audit-tsv.md`): separate thread under issue #24, after this one.
- Google API login or a permanent extraction script.
- The hyphen-notation change (`kamma/archive/20261229_notation_conversion/design.md`).
- SBS sync: not needed for Pātimokkha changes.

## Notes for the later #24 thread

- 485 findings: 35 re-checked (19 adjust, 6 keep, 8 undecided, 2 gone) and 450 from the fresh look, 13 of them with confidence 8 or 9.
- Its line numbers are out of date (the TSV lost 144 physical lines on 2026-11-26): locate rows by rule and quoted text.
- Some "keep" rows are contradicted by their own later DPD note, so "keep" is not approval to apply.
- SE 75 has the same missing sentence row as SE 47.
