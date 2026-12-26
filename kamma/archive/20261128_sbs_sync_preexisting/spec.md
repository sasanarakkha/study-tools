# Spec: one-time SBS sync for chants and suttas (pre-existing drift)

Source handoff: `kamma/draft/5-sbs-sync-preexisting.md` (handoff 5 of `kamma/draft/0-overview.md`).
Model: `../../dpd-pali-courses/kamma/archive/20261126_sbs_sync_preexisting/` (spec, plan, handoff, review; commit `e44bf98d`). Also its local one-off script `../../dpd-pali-courses/kamma/audit/scratch/sbs_preexisting.py`, which has `gather` / `render` / `apply` / `final`.

## Overview

The SBS table in dpd-db (`$DPD_DB`, default `/Users/deva/Documents/dpd-db/dpd.db`) holds this repo's sentences in two places:
- `sbs_1` / `sbs_2` columns for the chants of `docs/6-pali-class/sbs-per-analysis/` ("per" pages);
- `discourses_*` columns for `docs/6-pali-class/suttas/`.

Neither group has a translation column, so only these can drift: the Pāli example, the source, and the headword (row) the card sits on. Chapter and title live in dpd-db's `shared_data/sbs_csvs/sbs_index.csv`.

This thread brings both groups into step with the pages as they stand after:
- handoff 3 (`20261127_dpd_example_rule`, archived);
- handoff 4 (`20261127_sbs_check`, archived);
- the epub alignment (`20261127_epub_alignment`, archived, commit `5d197cbf`).

It runs once: gather, Pro verdicts, one owner gate, apply.

`pat_*` is never read or written: it is not this repo's data, and the Pātimokkha TSV is the single source.

## Current counts (verified 2026-11-28 by running the checker, `main` at `5d197cbf`)

`uv run python scripts/sbs_check.py docs/6-pali-class/sbs-per-analysis` checks 76 of 77 pages (the anumodana page is not in `sbs_index.csv`). `uv run python scripts/sbs_check.py docs/6-pali-class/suttas` checks 55 of 58 pages.

| group | PALI | POS | ORPHAN | NO-SBS | META | total |
| --- | --- | --- | --- | --- | --- | --- |
| per | 90 | 226 | 148 | 103 | 30 (chapter 2, title 2, citation 26) | 597 |
| sutta | 25 | 39 | 274 | 79 | 77 (page source without rows 1, DB source cited by no page 76) | 494 |

These are the same as the "fresh counts" in the handoff. They are lower bounds (the `sbs_sync.compare` limits).

Data profile (scratch analysis, 2026-11-28):
- **per PALI:**
  - 19 differ only in spacing or hyphens (the same letters);
  - 60 have 1–2 small letter changes, mostly SBS's sandhi spelling (`otiṇṇā-<b>amha</b>` against the page's `otiṇṇ'āmha`);
  - 10 have real word differences;
  - 1 is a fragment.
- **sutta PALI:** 16 word differences (e.g. MN107 `viharati` against `vihāsiṃ`), 8 small changes, 1 spacing only.
- **POS pairs (DPD/text):**
  - per: pp/adj 64, adj/noun 22, sandhi/ind 19, adj/pp 17, ind/noun 15, card/adj 14, sandhi/pron 10, ptp/adj 9, idiom/ind 9, ordin/adj 8, …;
  - per has 88 items flagged "DPD example = this sentence", sutta 13.
- **META chapter/title:** the 4 items are:
  - per-42: `Thanksgiving Recitation` against `…Recitations`;
  - post-patimokkha: the title;
  - pubbakicca: the chapter and the title.

  None is a diacritics-only difference. Of the 26 citation items, 14 are pages with no citation (`page cites []`).
- **Sutta ORPHAN:** mostly spelling convention or fragments (finding of thread `20261127_sbs_check`): `yaṅ'kiñci` against `yaṃ kiñci`, ellipsis fragments, and openings the page drops.

## What it should do

Four stages, as in the courses thread: one switch to Pro and back, one owner stop.

### Stage 1: Gather (Fast)

One-off script `scripts/sbs_sync_preexisting.py`, subcommand `gather`. It calls `scripts.sbs_check` functions directly (`check_per`, `check_sutta`, `db_sources_without_page`, `load_index`, `page_files`). It does not parse text output and does not pair a second time.

- It writes `kamma/audit/scratch/sbs-sync-study-proposals.json` (source of truth). `render` writes the `.md` for the owner.
- One record per Issue. Fields:
  - `n`, `group` (per/sutta), `kind`, `page`, `line`, `ids`, `page_text`, `db_texts`;
  - `dpd_example_flag`, `audit_rows`, `precedent`, `evidence`;
  - `class` (RULE/JUDGE), `verdict`, `reason`, `commands`, `text_edit`, `owner`.
- `commands` are `sbs_sync` argv lists (`set` / `replace` / `move` / `clear`). Each has been run as a dry run through `sbs_sync.main`, and its output is stored.
- **RULE (all write nothing, verdict `leave`):**
  - PALI where page and DB have the same letters (only spacing, hyphens or punctuation differ; NFC, lower case, `ṁ`→`ṃ`, letters only). Reason: SBS spelling convention.
  - PALI where the epub thread gave this SBS id and example column a `leave` (`kamma/audit/scratch/epub-proposals.json`, `location` "`<id> <column>`") **and** the DB value still equals that record's `old`. `precedent` names the epub item id (e.g. `E0098`).
  - POS "no conflict", using the courses list, kept in the one-off script with a note naming its source:
    - DPD `pp`/`ptp`/`prp` against text `adj`;
    - a text POS that contains `sandhi`;
    - text `ind adv` against DPD `adj`.

    `sbs_sync.pos_ok` is not changed (owner, 2026-11-28).
- **JUDGE:** everything else. That covers:
  - ORPHAN, NO-SBS and META (no META RULE: the diacritics-only case does not occur in the data);
  - POS outside the list, and every POS with the DPD-example flag;
  - PALI with letter differences and no precedent.
- **Audit cross-check:** open rows in `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md` and `kamma/audit/sutta-audit/sutta-audit.md`.
  - A row is linked to a finding when its Location (or, in the per-chant `ID | Line | Word` tables, the section heading above it) names the same page and one of its backtick excerpts occurs in the finding's sentence span.
  - **Span (changed in implementation, 2026-11-28):** from the first line of the sentence's block (the text above its table) to the line before the next sentence's block, so that continuation tables and the bold translation line are inside. The spec's "through the end of its table" missed those.
  - **Matching (changed in implementation, 2026-11-28):** an excerpt must match as a whole token (substring matching linked `eva`, `iti`, `ca-` to nearly every sentence: first run linked 577 rows). Excerpts of 2 or more characters count. An excerpt that occurs on several lines counts at the line nearest the row's cited line, as the courses `reanchor` does. The cited line is only a tiebreaker; a row whose cited line is stale still links when its excerpt occurs once.
  - Rows are found by excerpt, not by line number, because the cited lines are stale.
  - A would-be RULE record with linked audit rows becomes JUDGE.
- **Handoff-3 cross-check:** a finding on a spot listed in `kamma/audit/scratch/dpd-example-applied-for-sbs.json` (6 rows, path confirmed) carries that verdict as evidence. The text there was re-judged and is right.
- **Evidence for JUDGE records:**
  - every record: location, ids, both texts;
  - ORPHAN: the closest page sentence on the same page or scope (`difflib` best ratio), plus a `convention?` hint when the letters-only key of the SBS text is contained in a page sentence's key, or the reverse (letters only, `ṃ`/`ṅ`/`ñ`/`m` folded). This lets Pro decide in batches;
  - POS: the output of `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<sentence>"`.

### Stage 2: Decide (Pro, once)

Verdicts for JUDGE records only:
- `SBS→text` (commands);
- `text→SBS` (a `text_edit` on a per or sutta page);
- `move`;
- `clear`;
- `leave` (with a reason);
- `gap` (NO-SBS, report only).

Rules for the verdicts:
- Default: the text is right. The audits corrected it, and per Pāli was aligned to the epub (the source of truth).
- SBS's sandhi-hyphen spelling and the epub thread's owner rulings stand. One of those rulings: an SBS example's bold word must be spelled like its row's headword; if a spelling change gives another DPD headword, the card moves to that row.
- Owner rule: if a DPD example quotes the sentence, that headword's reading stays unless there is a real grammatical error.
- A spot with an open audit row has three choices:
  - adopt the audit's target;
  - `leave` it pending;
  - sync to the current text, with a reason that names the audit row and says to re-sync after that row is resolved (the courses precedent).
- META chapter or title fixes that would need an `sbs_index.csv` edit get `leave`, and the fix is listed for the owner. This thread does not edit that CSV.
- Pro makes no `--apply` writes and no `docs/` edits.

**Rulings applied in Stage 2 (Pro, 2026-11-28; the owner reviews them at Stage 3):**
- **Edition variants stay.** SBS examples follow the CST text (DPD's corpus, checked in `dpd-db/resources/dpd_submodules/cst/romn_txt`); the sutta pages use the SuttaCentral text. Where the SBS wording is a CST reading (or a reading CST lists in its notes), the verdict is `leave` (e.g. `vīṇāsaddaṃ`, `kāyagatā no sati`, `vitakkeyyātha`, `dukkhā`, `ophuneyya`, `āviñcheyyuṃ`). SBS→text is used only where SBS matches neither the page nor CST for the cited source: wording taken from another sutta (MN112 `vihāsiṃ`, AN `viharissasi` and `pañcasu dhammesu`, `kappessāma`, the `bhikkhave` address in SN35.118, the repeated `ādittaṃ` in SN35.28), or an SBS typo (`davaya`, `nataṃ`, the doubled `pabbajjā`, the trailing `navamaṃ`).
- **Abridgements stay**, following the epub owner ruling E0402 (`bhante` left out): left-out vocatives, openings (`evaṃ me sutaṃ`, `sāvatthinidānaṃ`), questions and ellipses are `leave`.
- **POS:** label-only pairs and notation (sandhi, idiom, `ind` vs a case form) are `leave` under owner decision 2.2 of thread `20261127_dpd_example_rule`. A card on the wrong homonym is moved to the right one, or cleared when the right homonym already carries the same sentence (`ito`, `nava`, `mutta`: `clear`; `vācana`: `move`).
- **Check limitations** (the checker paired a card with the wrong line or row, or missed a sentence split by an ellipsis, a table or a bold Pāli line) are `leave` with a reason starting `check limitation:`.
- **Card whose own word is not in the source:** a card on a word that neither the page nor CST has (10181 `avaṅkatā`) is left for the owner to clear or keep; the other cards of that sentence are synced.

### Stage 3: Owner approval

The owner reviews the whole `.md`: the RULE batches plus the Pro verdicts. Batch approvals are allowed. This is the only stop.

**Owner rulings (2026-11-28; in `owner_rulings()` of the decide script, `owner` = `ok`):**
- #281 (`samādāya`): keep. The SBS examples were synced with the epub in thread `20261127_epub_alignment`.
- **The source for the sutta pages and `discourses_*` is `sources/Reading the Buddha's Discourses in Pali_ A - Bodhi.epub`**, not CST. #746: Bodhi (chap04) has `pabbajjā avañjhā bhavissati`, so the five syncs stand. Card 10181 (`avaṅkatā`) is cleared.
- Titles were aligned with `sources/SBS_Pali-English_Recitations.epub` in the previous thread. The one miss, the per-42 H1 `Thanksgiving Recitation` (epub, `sbs_index.csv` and per-43 to per-48 all have `Recitations`), is fixed on the page: #400 `text→SBS`, a `text_edit` on line 1. #559, #595 and #596 are not in that epub (Pātimokkha material), so they are `leave` and `sbs_index.csv` is unchanged.
- **Discourses sources are judged three ways: the Bodhi epub, the analysis pages, and dpd-db's `list_of_discourses` (`../../dpd-db/tools/sbs_table_functions.py`, line 130).** This covers dpd-db-sbs#47. Bodhi's suttas are the `head3` headings of its chapters, with ranges (`SN 43:13–43`) and combined headings (`SN 45:49, 45:56 combined`) expanded. Owner rulings (round 2):
  - **Not in Bodhi and on no page → clear.** That is 72 of the 76 "cited by no page" sources: 71 not in the list, plus SN43.3, which is in the list. 461 `clear --group discourses` commands.
  - **In Bodhi and on a page, but not in the list → add to `list_of_discourses`:** SN45.56 and SN45.103. This is the one dpd-db file edit allowed in this thread (Phase 4).
  - **In Bodhi but not in the analysis → add to the analysis.** Only SN43.13 qualifies. Bodhi's SN 43:13–43 opens with `Anatañca vo, bhikkhave, desessāmi, anatagāmiñca maggaṃ. Taṃ suṇātha. Katamañca, bhikkhave, anataṃ?`. The page's `SN 43.14 - 43` block leaves that opening out, although its table already has 3518 `anataṃ` and 3519 `anatagāmiṃ`. **Owner chose shape A (round 3)**, recorded on #1066:
    - add the opening to the block;
    - rename the heading `SN 43.13 - 43` (`#sn43.13`) and fix the index link (`SN 43.3 - 43` → `SN 43.13 - 43`, anchor `#sn-4313-43-anatasutta-etc`);
    - set `discourses_source=SN43.13-43` on the 50 rows of SN43.13, SN43.14 and SN43.14-43;
    - in `list_of_discourses`, replace `"SN43.14-43"` with `"SN43.13-43"`.
  - **Kept because the sentence is already on the page**, under a range or combined heading that the checker does not split: SN43.14 (in the `SN 43.14 - 43` block), SN45.49 (under the `SN45.56` heading) and SN45.91 (under `SN45.91`, read as SN45.103).
  - Every other discourses source is in Bodhi, on a page and in the list, except MN107, SN43.44 and SN43.14-43 (page and list, not in Bodhi). Those stay.
- **CST readings stay (round 3).** The Bodhi-source ruling does not reopen the Stage 2 "edition variant" leaves.
- **Sutta "SBS-only sentence" ORPHANs (round 3).** Bodhi analyses only parts of each sutta, and the pages follow it. So an SBS sentence that is neither in Bodhi's section for its sutta nor on the page is cleared. The 136 records were sorted with `kamma/audit/scratch/sbs-sync-study-orphan-bodhi.py`, which scores word-trigram coverage against the Bodhi section of the card's own sutta and against the page. Whole-book or difflib matching gave false hits on stock phrases and repeated formulas. The sort was then checked by hand: every record scoring 0.1–0.7, and every kept record with a word that is in neither Bodhi nor the page. Results:
  - **clear 65** (one `clear --group discourses` per card);
  - **keep 62**: on the page and in Bodhi apart from spelling variants, CST readings, sandhi or an abridged opening. MN107 records are kept when they are on the page, since Bodhi has no MN107;
  - **re-source 6**: the sentence is in Bodhi and on another sutta's page, so the card is wrong, not extra. `set discourses_source/discourses_sutta`: #656 → SN56.13, #857 → SN22.95, #918 → SN35.241, #953 → SN35.70, #967 → SN35.232, #991 → SN56.44;
  - **add 3** (SN22.59's conclusion, `Idamavoca bhagavā … vimucciṃsū`ti`, is in Bodhi and missing from the page). #822's `text_edit` adds it to the full text and as two analysis blocks with stub rows (ID + Pāli only) for the cards of #821, #822 and #824. #824's two cards drop the first sentence so that they match the second block.
- **SBS cards for the added sentences (round 4; replaces "Creating SBS rows" in What's not included, for these sentences only).** A word of an added sentence gets a card when its headword has no discourses card on any page, i.e. its only card is in a no-page sutta that this thread clears. The card is overwritten in place with `set` (source, sutta, example), and the id is left out of the no-page clear. Every other word already has a card on a page, so no new SBS row is created. Each new card gets a stub row in the page table.
  - #822: 7791 abhinandi 1 (from SN35.121) → block A; 42281 pana (from SN56.11) → block B.
  - #1066: 34001 deseti 1 (from SN22.22) and 19645 katama (from SN56.23) → SN43.13-43; stub rows after 3518 and 3519.
  - The examples stay as written (owner, round 5: "good enough"). The source is itself short here; CST and Bodhi give SN43.13 as `… katamañca, bhikkhave, anataṃ…pe…`.
- **Every analysed sutta word has a discourses card (round 5; plan 2.3, Pro).** Every ID in a sutta-page table must end the thread with a discourses card on a sentence of a page where that ID occurs. Measured after rounds 1–4, 410 of 2,581 IDs would have none:
  - 303 because this thread's clears remove their only card. These cards are replaced with the page sentence instead of being cleared;
  - 89 with an empty discourses group;
  - 18 with no sbs row, which get a blank row first (a local `create` op using `sbs_sync._insert_blank_sql`, as `move` does).

  This extends the round 4 exception to "Creating SBS rows". Out of scope: per-chant pages (their tables have no ID column) and sutta table rows without an ID (report only).
  - **Done (plan 2.3, 2026-11-28):** 407 CARD records (kind `CARD`): 303 cleared, 89 empty, 15 no row. Three of the 410 IDs are not DPD headwords, so they are page ID errors and get no card (report only): `2844728448` (SN47:271 `jiṇṇo`), `47249` (`pe`, 4 rows), `22055` (`\#kīvaṃ`, 2 rows).
  - The 58 clear records whose every card is now replaced are `leave`, and each names its CARD records.
  - Long page sentences (over 30 words) are cut after `.`/`?`/`!`, `;` or ` — `.
  - Compound parts are bolded inside their compound. Where the part cannot be found there, the compound is bolded and the reason says so.
  - Rule and data are in `cover_page_ids()` of the decide script.
  - **Owner page fixes (2026-11-28, after 2.3; made by the agent):** `satipatthana-samyutta-sn-47.md:271` `2844728448` → `28447` (jiṇṇa 1); `:470–471` `\#` → `\#phalaṃ`, `byākphalaṃataṃ` → `byākataṃ`; ID cell blanked (row kept) for `47249` `pe` (22-26:137, 22-28:106, 56-5:127, 56-5:139) and `22055` `\#kīvaṃ` (56-38:22, 56-38:129). No line count changed; no audit row cites these lines; `verify_key.py` exits 0. `FORM_FIX` is now empty. Re-run: 2,579 page IDs, 0 without a card, 407 CARD records.
- **`text_edit` is a list** of `{file, line, old, new}`. `line` and `old` are the page before any edit; `old` is the whole line, and the decide script checks it against the page when it runs. Apply the edits of one file bottom-up.

### Stage 4: Apply (Fast), approved rows only

1. **Backup.** `sbs_sync.py backup` does not exist (verified), so the script dumps `select *` of every touched sbs id, including move targets. It goes to `kamma/edits/backups/2026-MM-DD-sbs-sync-preexisting.json` in the list-of-dicts form that `sbs_sync.py restore` reads. The script refuses to overwrite an existing file.
2. **Run.** Dry run first, then `--apply`. Every command goes through `sbs_sync.main(argv)` and is logged to `kamma/audit/scratch/sbs-sync-study-apply.log`. After writing, re-check that each written cell holds its new value.
3. **Text edits and audit alignment.** Make the `text→SBS` page edits, never removing data, then run `uv run python scripts/verify_key.py` (exit 0). Then bring both audit files in line with the edits:
   - remove the rows the edits resolve;
   - on an edited page, shift the `Location` line numbers of later rows by each edit's line change (the epub precedent);
   - where an edit changes a backtick excerpt of a row it does not resolve, update that excerpt to the new page text;
   - for each record synced with "re-sync after audit row X is resolved", add to row X's Re-check cell: `SBS synced <date> (ids …): re-sync SBS when this row is applied`.

   DB-only changes need no audit change: the audits cite only `docs/` pages.
4. **Leftover sweep.** For every changed example run `sbs_sync.py find "<old text>" --group <g> --source <src>`. It must list nothing, or every hit must be explained (`<b>`-split rows and spelling variants are not grouped together).
5. **Final.** The `final` subcommand re-runs the checks and records the final counts per kind. Every remaining issue must map to a record: `leave`, `gap`, owner `no`, or a named check limitation.

## Assumptions & uncertainties

- **Verified this session:**
  - the counts and categories above;
  - `sbs_sync` has `show/find/set/replace/move/clear/restore/check`, but no `backup`;
  - `replace` takes `--field`/`--source`, not `--group` (the handoff says "with `--group`");
  - `sbs_sync.norm` drops punctuation, so PALI never fires on punctuation alone;
  - `from kamma.edits.scripts import sbs_sync` is used by `scripts/sbs_check.py`;
  - the epub proposals JSON records SBS items as `location: "<id> <column>"`, with `verdict`, `old` and `reason`;
  - the handoff-3 JSON exists (6 rows);
  - **`tests/` is gitignored** (commit `4a351492`). New test files stay local, which contradicts the handoff's note that they are "tracked";
  - dpd-db has uncommitted files (`AGENTS.md`, `db_tests/dps_internal_tests.tsv`, `gui2/data/*`, `kamma/lessons.md`, `misc/pat-bi/`), which this thread does not touch.
- The audit files use several table layouts (different headers, short Locations such as `06-11`, `22-63:62`). The excerpt matcher has to cope with these. Where a row cannot be matched by excerpt it is recorded as `unmatched`, not linked by line number.
- The per-PALI epub precedent covers an unknown share of the 71 non-equal items. Stage 1 reports the number.
- About 900 JUDGE records are expected (about 600 in the courses run). The ORPHAN `convention?` hint is there so Pro can decide in batches.
- If the pages or the DB change before Stage 1, the counts change. Stage 1 quotes what the checker reports then.

## Constraints

- Write only `dpd.db`, only owner-approved rows, only after the owner's approval. Never touch dpd-db's own files (including `sbs_index.csv` and its uncommitted files). One exception, by owner ruling of 2026-11-28: add SN45.56 and SN45.103 to `list_of_discourses` in `tools/sbs_table_functions.py`. The owner commits that in dpd-db.
- Never write or compare `pat_*`. The Pātimokkha TSV and its pages are out of scope.
- Never remove data from `docs/`. Sutta stub rows (POS, Grammar and English empty) are never synced and never treated as `text→SBS`.
- No change to shared code in `kamma/edits/scripts/` (dpd-pali-courses).
- One-off script: `scripts/sbs_sync_preexisting.py`, headed `Adapted from ../../dpd-pali-courses/kamma/audit/scratch/sbs_preexisting.py (one-time; not kept in sync)`. It moves to `scripts/archive/` at finalize, as `epub_apply.py` did. It imports `sbs_sync` and `scripts.sbs_check`; it copies nothing from them. Output through `tools.printer`, no bare `print()`. It is not added to the README registry (it is one-time).
- Python gate on the script and its test: `ruff check --fix`, `ruff format`, `pyright`, `pyrefly --min-severity warn`, and targeted `pytest tests/test_sbs_sync_preexisting.py`.
- No commits by the agent; draft a commit message. Run `git status --short docs/` before reporting.

## How we'll know it's done

- Every finding is one of: applied, owner `no`, `leave` with a reason, or `gap`.
- The backup JSON exists (one entry per touched id), the post-write re-check passes, and the leftover sweep is empty or every hit is explained.
- The `final` run leaves no issue without a record.
- If page text changed: `verify_key.py` exits 0, `check_sutta_links.py` passes (it needs the network), and the resolved audit rows are removed.
- Every open audit row that names an edited page is found again: its excerpts are on the page, at or near its `Location` line. Every re-sync row carries its note.
- Review cross-checks every `set` target in the JSON against the DB with read-only queries: 0 mismatches.

## What's not included

- Changes to DPD headwords (a list only).
- Creating SBS rows for `gap` items (report only). Exception: the 4 cards for the sentences added from Bodhi (Stage 3, round 4).
- `class_*` and `pat_*` rows.
- Edits to `sbs_index.csv` (META title/chapter fixes are listed for the owner).
- Changes to `sbs_sync.pos_ok`, `sbs_sync.norm` or `compare`.
