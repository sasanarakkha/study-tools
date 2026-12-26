# Spec: align the per pages, SBS and sbs_index.csv with the source epub (handoff 4.5)

**Thread type:** feature + data correction · **Source handoff:** `kamma/draft/4.5-epub-check.md` · **Background:** `kamma/draft/0-overview.md`, `kamma/archive/20261127_sbs_check/` (handoff 4) · **Order:** before handoff 5 (`kamma/draft/5-sbs-sync-preexisting.md`)

## Overview

`sources/SBS_Pali-English_Recitations.epub` is the **source of truth** (owner, 2026-11-27). Three copies derive from it and must agree with it:

- the per pages in `docs/6-pali-class/sbs-per-analysis/`;
- the SBS rows in dpd-db (`sbs_example_1/2`, `sbs_source_1/2`, `sbs_chant_pali_1/2`, `sbs_chant_eng_1/2`; groups `sbs_1`/`sbs_2`);
- `/Users/deva/Documents/dpd-db/shared_data/sbs_csvs/sbs_index.csv` (tab-separated: `index`, `pali_chant`, `english_chant`, `chapter`, `link`; 77 rows).

This thread builds a read-only check, gathers correction proposals, gets Pro-tier recommendations for the items that need judgement, passes one owner gate, applies the corrections (DB, index, pages, and the open sbs-per audit), and re-checks.

## What it should do

### 1. Check: `scripts/epub_check.py` (permanent, read-only)

`uv run python scripts/epub_check.py [--epub PATH] [--index PATH] [--corpus PATH] [--only KIND …] [--proposals FILE]` prints one line per difference and a count per kind. With `--proposals` it also writes the proposals (section 2). It never writes to `docs/`, the DB, the index or the epub (`sbs_sync.connect(write=False)`).

| Kind | Compares with the epub | Notes |
| --- | --- | --- |
| `PAGE-PALI` | each page sentence (`Row.sentence`), and each plain Pāli line that has no table (owner 2026-11-27, plan 4.7) | an untabled fix edits the line only |
| `SBS-PALI` | each `sbs_example_N` whose `sbs_chant_pali_N` is the chant (N = 1, 2) | |
| `WRONG-CHANT` | a page sentence or SBS example that is not in its chant's epub text but is in another chant's | no text fix; judgement |
| `NAME` | `pali_chant` / `english_chant` in `sbs_index.csv`, and the page's English title (bold line) and Pāli title line | |
| `PAGE-CITE` / `SBS-CITE` | citation of a passage (page `Row.source_label`; `sbs_source_N`) vs the epub `suttaref` of the same passage | see citation rules |

**Scope:** the 77 chants of `sbs_index.csv`. A chant's page is the file its `link` names (`sbs_check.page_chants`). `post-patimokkha.md` holds chants 76 and 77 and is compared against both.

**Epub reading** (stdlib `zipfile`, `re`, `html`; read straight from the zip, no unpacking):
- **Pāli:** elements whose class starts with `pali-` (`pali-hang`, `pali-hang-together`, `pali-hang-continuous`, `pali-hang-together-continuous`, `pali-leader`). Remove `<sup>…</sup>` (endnote numbers) and all tags, then unescape entities.
- **Citations:** the `[...]` text in `class="suttaref"` elements. A citation belongs to the Pāli paragraphs between it and the previous `suttaref` (or the start of the chant).
- **Chant names:** Pāli is the `class="subtitle"` text. English is the `<h2>` link text, not `<title>`, which is sometimes the chapter name.

**Chant → epub file(s):**
1. **Auto-match:** the subtitle against `pali_chant`, both folded (NFC, `ṁ`→`ṃ`, casefold, letters only). Every matching file is used (e.g. both `may-every-blessing-come-to-be-*`).
2. **Skip the whole-chapter files** (`CHAPTER_FILES`): `protective-recitations`, `funeral-recitations`, `thanksgiving-recitations`, `enumeration-of-phenomena`. `read_epub` also splits each of them at its `<h2>` headings into sections `stem#0`, `stem#1`, …, which are never auto-matched; an override may name one.
3. **`OVERRIDES`** (verified 2026-11-27 from `<title>`/subtitle):
   - 65 → `enumeration-of-phenomena#0` (added in task 1.1: chant 65's only text is the first section of that file, whose other sections are chants 66 and later, which have their own files)
   - 19 → `anupubba-sikkha`, `gradual-training`
   - 27 → `principles-of-cordiality`
   - 29 → `striving-according-to-dhamma`
   - 39 → `dhammacakkappavattana`, `wheel-of-dhamma-full`
   - 40 → `anatta-lakkhana`, `characteristic-of-not-self`
   - 41 → `aditta-pariyaya`, `exposition-on-burning`
   - 49 → `invitation-to-the-devas`
   - 76 → `passage-on-preliminary-paying-of-homage-protective`
4. **`NOT_IN_EPUB`:** 75 Pubbakicca, 77 Sīl'uddesa-pāṭha. Task 1.1 confirms both, and confirms 76.
5. **Second source** (owner 2026-11-27, plan 4.5/4.7): `sources/Nanatusita_Bhikkhupatimokkha.epub` for chants 75–77, Pāli only (first `<h1>` section of each file; the English section uses the same classes). 75 → `pubbakicca` (owner added 75); 76 → its main-epub file plus `pubba-bhaga` (sacca-kiriyā); 77 → `siluddesa`, `ovada-patimokkha`. 75 and 77 leave `NOT_IN_EPUB`. Italic `*…*` page lines are English and never read as Pāli. Names and citations of these files are not compared.
6. **Stable item ids** (plan 4.7): a re-run of `--proposals` keeps the id of every item that still exists, because `epub-recommend.py` holds decisions by id.

**Pāli comparison.** The owner's rule: compare "without symbols like commas or dashes or apostrophe".
- **One key function, `pkey()`, for every side** (epub, page, SBS, corpus): `sbs_sync.norm`, then `ṁ`→`ṃ`, then letters only. Spaces, hyphens, apostrophes, punctuation, digits and case do not count.
- **Ellipses:** a sentence is split at `…` / `...`. Each fragment with 8 or more letters must be a substring of the chant's epub key.
- **Reporting:** `ṁ`/`ṃ` is never a difference (owner 2026-11-27); epub words in a reported difference are shown with `ṃ`.
- **Locating a miss:** find the best-matching epub span (difflib on the key), then widen the differing letter regions to whole words on both sides.

**Citation rules** (owner, 2026-11-27):
- **Tokens:** `sbs_check.cites` on every side. Ranges are expanded (`Dhp 277-279` → 3 tokens), `a / b` is split, and a label that gives no token is kept as its raw upper-case text.
- **Agreement** (a difference exists only when NO page / SBS token has an epub partner; extra parallels on either side are not a difference (owner 2026-11-27: `SN 12.2 / VIBH 6.1 / VIBH 4.1.1` vs epub `Vibh 6 / SN 12.2` is fine), and a passage found at several places in the chant agrees if any place agrees; `&` separates labels like `/`):
  - same book, and one number is a prefix of the other at a `.` boundary (`DN16` ≈ `DN16.21`), or the epub gives the book without a number (`Dhp A`);
  - or the same book under another abbreviation (`BOOK_ALIASES`: `KHP`=`Kp`, `DS`=`Dhs`, `DSa`=`Dhs A`);
  - or a known numbering alias in `ALIASES`. Each entry names its source, normally `kamma/tech.md` → Sutta Reference Links: `TH251`=`Thag 16.4`, `TH257`=`Thag 16.10`, `SNP8`=`Snp 1.8`, `SNP22`=`Snp 2.10`, `KN1.7`=`Kp 7`, `KN7.5`=`Pv 5`, and by the same sequential numbering `SNP13`=`Snp 2.1`, `SNP16`=`Snp 2.4`.
- **Page = epub:** nothing to verify. Any SBS citation that differs is set to the epub's (RULE).
- **Page ≠ epub:** look the passage up in the Pāli corpus `/Users/deva/Documents/dpd-db/resources/sc-data/sc_bilara_data/root/pli/ms/sutta/`, and **only** in this case.
  - **Resolver:** maps `BOOK n[.m]` to the JSON file whose id or range covers it (`dn/`, `mn/`, `sn/snN/`, `an/anN/`, `kn/dhp|snp|thag|kp|pv/`). A bare number for Snp / Thag (`TH`) / Pv is ambiguous: SBS and the pages use sequential sutta numbers (`SNP53` = Snp 4.15, `TH195` = Thag 4.10, `PV27` = pv27), the epub PTS verse numbers (`Snp 949`, `Pv 422`). Both readings are tried: the n-th file of the book, and the file whose bilara `reference/` entry holds `vnp{n}` (else `vns{n}`; Pv has only `vns`). Dhp numbers are verses everywhere and its files are verse ranges. (Task 2.1 drift.)
  - **Found** means at least 40% of the passage's 10-letter runs of its `pkey` (within each ellipsis fragment) occur in the file's `pkey`. The plan's per-word trigrams were dropped in task 2.1: word division differs between page and corpus (page and epub `kiccam'ātappaṃ` vs corpus `kiccamātappaṁ`), and short phrases have no trigram. This affects only the citation lookup; Pāli text is always aligned with the epub, never with the corpus.
  - **Same sutta (owner 2026-11-27):** when one of our tokens and an epub token resolve to the same corpus file, they agree (verdict `same-sutta`, no change). Snp / Thag / Pv numbering differences (sutta numbers in SBS and the pages, verse numbers in the epub) are kept as they are. Stock formulae score high in every sutta that has them; this is a true parallel, not an error.
  - **Epub's citation found** → page and SBS take the epub's.
  - **Epub's not found, page's found** → epub error. Keep the page's; SBS takes the page's.
  - **Neither found, or the text is outside `sutta/`** (Vibh, Dhs, commentaries such as `Dhp A`/`Dhs A`, traditions `Thai`/`Trad`/`MJG`/`Sri Lanka`) → JUDGE.

### 2. Proposals

`--proposals kamma/audit/scratch/epub-proposals.json` (gitignored; source of truth between gather and apply), plus a rendered `.md` beside it. An item has an id, kind, class (RULE/JUDGE), location (page path + line, SBS id + column, or index row), old, new, evidence, and the exact command or edit.

- **RULE (epub wins):**
  - Pāli letter differences. The page or SBS words are replaced by the epub words in the target's conventions (`ṃ`, `'`, lower case where the target word is lower case). A changed page word also changes the identical Pāli cell in that sentence's table (Pāli column only).
  - Name differences.
  - Citation changes decided by the rules above.
- **JUDGE:**
  - `WRONG-CHANT`;
  - a fix that adds or removes whole words (`docs/` data-preservation rule);
  - a changed word whose table row's POS/Grammar/English may no longer fit;
  - SBS `<b>` conflicts reported by `tag_replace`;
  - citations with the verdict "neither found / not in `sutta/`";
  - page edits that conflict with an open audit row (below).
- **How each kind of fix is applied:**
  - **SBS example fixes:** per-row `uv run python kamma/edits/scripts/sbs_sync.py set <id> sbs_example_N=<new>`. The new value is built with `sbs_sync.tag_replace` so `<b>` stays on the same letters. There is no cross-row `replace`, because the same word can be correct in another chant. Every command is dry-run and its output stored.
  - **SBS citation fixes:** per-row `set <id> sbs_source_N=<new>`.
  - **Chant renames:** written in **both places**, `sbs_index.csv` and the DB (`set` of `sbs_chant_pali_N` / `sbs_chant_eng_N` on every row holding the old name). dpd-db's `scripts/change_in_db/update_sbs_chants_in_db.py` finds rows by exact `pali_chant` and prompts interactively on unknown names.
  - **Page citation fixes:** change the label and the `s.dhamma.gift` link together (anchor rules in `kamma/tech.md` → Sutta Reference Links). New links are checked with `scripts/check_sutta_links.py`; a failing link makes the item JUDGE.
- **As built in task 2.2 (drift, 2026-11-27):**
  - **Pāli fixes are letter-level.** The page sentence / plain SBS example is rewritten along the same letter alignment `locate` uses (`fix_text`): only letters change, the target's spaces, hyphens, apostrophes, punctuation and line breaks stay. A fixed text whose fragments are not all in the epub key is JUDGE. Region-by-region word swaps were dropped: widened regions can misalign (`'yaṃ` vs `Yam’pan’āniccaṃ`).
  - **Extra JUDGE triggers** (all conservative): a word with more than 3 letters changed (`MAX_LETTERS`; the alignment ran into other words); letters added or dropped beside a hyphen or apostrophe (sandhi, `kantāra-addhāna` → `kantār’addhāna`); a changed page word with no table cell (identical, or a split-compound part that changes letter for letter; a table already holding the epub spelling counts as found); page sentence lines not found; two items editing the same line/cell/DB field; a changed SBS word that also occurs elsewhere in the example.
  - **Identical copies** of a page sentence on the same page get the same fix (and their tables).
  - **Names:** the whole epub name in the target's conventions (`ṃ`, `'`), not a letter transplant. Page title edits that change the word count are JUDGE.
  - **PAGE-CITE:** `same-sutta` and `epub-error` give no item. RULE only for one `s.dhamma.gift` link whose label is a bare citation and an epub label with one token; otherwise JUDGE (several links, other words in the label, a non-`s.dhamma.gift` link, several epub citations, no link). New label = the epub's; a bare Snp/Thag/Pv epub number is a PTS verse and becomes its sutta (`Snp 949` → `Snp 4.15`).
  - **SBS-CITE:** kept (no item) when an SBS token and an epub token resolve to the same corpus file. Otherwise the page sentence holding the example decides: page = epub → epub's; page ≠ epub → the page's corpus verdict (`epub-verified` → epub's, `epub-error`/`same-sutta` → the page's unless SBS already agrees with it, `judge` → JUDGE). **No cited page sentence** → the corpus verdict of the SBS citation itself (`epub-verified` → epub's; `epub-error`/`same-sutta` → kept). This consults the corpus beyond "page ≠ epub", because without a page nothing confirms the epub.
  - **SBS citation form:** one token only (several → JUDGE); `DN22`, `KHP7`, `DS1`, `DSa`, `VIBH6`; Snp/Thag/Pv as sequential sutta numbers from the corpus file order (`SNP16`, `TH251`, `PV27`; verified: thag 195/251/257, snp 8/13/16/22/53, pv 5/27); traditions as text.
  - **WRONG-CHANT** items are always JUDGE with no edit.
- **Audit cross-check** with `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`. Its chant tables are `ID | Line | Word | Suggestion | Source | Re-check`, with the page file named under each `## NN —` heading. For each page edit, open rows on the same file + line are tagged:
  - `closes-audit` if the row proposes the epub's reading (e.g. a `B-Q` chant-text row). Stays RULE.
  - `conflicts-audit` if the row proposes another reading of the same text. JUDGE; default recommendation: apply the epub, remove the row.
  - `requote-audit` if the row quotes text we change but targets another cell. Stays RULE.
  - **As built in task 2.3 (drift, 2026-11-27):** the audit's "Fresh look" tables (`| per-NN-….md:line | Current | Problem | Suggested | Conf. |`, no ID column) are cross-checked too; their rows get the id `L<audit line>` (the apply must find them by row text, since removals shift audit line numbers). Title rows compare words case-sensitively (`-Sutta` vs `-sutta` is a conflict); citation rows compare citation tokens, with the same corpus file counting as agreement.

### 3. Recommendations (Pro), one owner gate, apply

- **Pro recommendations:** a Pro-tier pass writes a recommendation (apply / leave / edit + value) and a one-line reason for each JUDGE item.
  - **As built in task 3.1 (drift, 2026-11-27):** fields `recommendation`, `reason`; an `edit` item also has `rec_edits` (same shape as `edits`), which replace its `edits` when the owner's verdict is the edit. `manual: true` marks an edit that changes a file's line count (E0050 deletes a table row; E0076 needs the owner's analysis of `viriyamhinā`); the apply skips it, and it is done by hand afterwards. `render_md` prints both. The decisions live in a re-runnable script, `kamma/audit/scratch/epub-recommend.py`, because `--proposals` overwrites the JSON.
  - The apply also removes audit row 18-03 when E0013 is applied (its word `kho` is replaced), not only the 2.3-tagged rows.
- **Owner gate:** the owner approves the file and sets a verdict per JUDGE item.
- **Apply:** a one-time `scripts/epub_apply.py`, moved to `scripts/archive/` at finalize.
  - It refuses to run if a JUDGE item has no verdict.
  - It backs up every touched `sbs` row (`sqlite3 -json`) to `kamma/edits/backups/2026-11-27-epub-sync.json` (restorable with `sbs_sync.py restore`) and copies `sbs_index.csv` there.
  - Then it applies, in this order: DB → `sbs_index.csv` → `docs/` → audit file.
  - Every write first checks that the old value is still present and stops on a mismatch.
  - ~~Edits only replace text inside lines. Line counts per file must not change.~~ **Owner 2026-11-27 (gate):** edits may add or delete lines (table rows of dropped or moved words). The apply then shifts every audit line reference to that page below the change (`per-NN-….md:line` and the chant tables' `Line` column) by the same amount.
  - **Owner gate rules (2026-11-27):** the epub's spelling wins, but an SBS example's bold word must match its row's headword; when the spelling change gives another DPD headword, the example moves to that row. `sankha-` (epub) stays `saṅkha-` (epub typo). Words the epub drops are dropped; sentences found only in another chant's epub text move to that chant's page. Chant 77 is compared with `sources/Nanatusita_Bhikkhupatimokkha.epub`. Untabled Pāli lines are synced too (plan 4.7–4.8). An item's `audit_remove` lists audit rows its edit makes moot; the apply removes them. Details: plan 4.1–4.8.
  - **Audit update:** remove the `closes-audit` rows, and the `conflicts-audit` rows whose verdict was "apply epub". In `requote-audit` rows, replace the quoted old text inside that row's cells only. Suggestion counts in the audit are not maintained (owner, 2026-11-27).

### 4. Re-check

- `epub_check.py` shows only `leave` items.
- `sbs_check.py` per PALI is not above the handoff-4 baseline (170).
- `verify_key.py --folder per` exits 0, and `--dpd` shows no new findings.
- `compare_pali_sources.py` shows only the approved changes.
- `uv run mkdocs build` succeeds.

### 5. Report the epub typos upstream (owner, 2026-11-28; plan Phase 8)

- The alignment compared every Pāli line of both epubs with the pages, SBS and the corpus, so the Pāli typos it found can be reported to the publishers.
- **Typo, not variant:** a reading is reported only when (1) the corpus has the corrected form at that passage and not the epub's, (2) DPD does not know the epub's form or its grammar does not fit, (3) the epub spells the word the corrected way elsewhere, and (4) it is not a known orthographic, edition, sandhi or metrical variant. Anything else is left out and listed for the owner with the reason.
- **Where:** one GitHub issue per repo. The main epub goes to `sasanarakkha/pali-english-recitations` and `Nanatusita_Bhikkhupatimokkha.epub` to `sasanarakkha/nanatusita-patimokkha`. Each body starts with "In case there ever be second edition..." and gives each typo with its location and reasoning.
- **Gate:** nothing is posted before the owner approves the final text.
- **As found (8.1, 2026-11-28):** 3 typos, all in the main epub. The Nanatusita epub has none, so it gets no issue. `paṭīgha` is a Thai chanting spelling (test 4) and is not reported.
- **Owner verdict 2026-11-28 (round 2):** all chant-31 SBS examples end `paramatāyā'ti`, including rows the checker does not flag.

## Decisions (owner-confirmed 2026-11-27)

1. **The epub is the source of truth for Pāli and chant names.** For citations it wins unless the corpus shows it is wrong, and the corpus is consulted only when the page citation differs from the epub.
2. **Numbering aliases are not rewritten.** For example, `SNP13` in SBS and `Snp 2.1` in the epub count as agreeing.
3. **Each target keeps its own conventions** (`ṃ`, `'`, lower-case page lines). Only letters change to the epub's.
4. **Citations are looked up in `sutta/` only.** Abhidhamma and commentary citations go to JUDGE.
5. **The checker is a separate permanent script.** It imports and changes no shared code:
   - from `sbs_check.py`: `cites`, `load_index`, `page_chants`;
   - from `verify_key.py`: `Doc`, `page_rows`;
   - from `sbs_sync`: `norm`, `tag_replace`, `load_rows`, `connect`, `DB`.
6. **Chapters are out of scope.**
7. **Models:** Sonnet for everything except the JUDGE-recommendation phase (Pro).
8. **Same sutta, other numbering, is agreement** (2026-11-27): `SNP53` vs `Snp 949`, `SNP22` vs `Snp 333-336`, `TH195` vs `Thag 4.10`, `PV27` vs `Pv 422` stay as they are.
9. **Table rows after a page word change** (2026-11-27): the item is JUDGE when the word's last 2 letters (of its `pkey`) change, because the grammar may change. A stem-only spelling fix (`dukhaṃ` → `dukkhaṃ`) stays RULE, and the identical Pāli cell is updated with it.
10. **Page citation fixes** (2026-11-27) replace only the `[label](url)` markup on the line. Other text on the line (e.g. ` [v 949]`) is kept.

## Facts verified 2026-11-27

- **Epub:** 114 xhtml files in `OEBPS/Text/`. Counts: `pali-hang` 1265, `pali-hang-together` 777, `pali-hang-together-continuous` 770, `pali-hang-continuous` 176, `pali-leader` 77, `suttaref` 198, `subtitle` 112. Endnotes are `<a><sup>43</sup></a>` inside the text, and a citation follows its passage.
- **Subtitle auto-match** finds 67 of 77 chants; it misses 19, 27, 29, 39, 40, 41, 49, 75, 76, 77.
- **Task 1.1 findings (2026-11-27):** chant 65 is also missed once chapter files are skipped (override above). 77 is absent from the epub (no `Sīl'uddesa` text anywhere). 76's file holds only `Namo tassa…`; the page's leader `handa mayaṃ … pubbabhāganamakāraṃ karomase` is in chant 2's file (`preliminary-homage`), so it will be `WRONG-CHANT` (JUDGE). Files `exposition-on-burning`, `gradual-training`, `highest-blessings`, `sharing-aspirations`, `words-on-loving-kindness` hold the English translation of a sutta in `pali-*` classes (italic); this adds non-Pāli letters to the chant key and is harmless for substring checks. Consecutive `suttaref`s (e.g. `gradual-training`) all cover the same passage.
- **Probe** (this normalisation, no ellipsis split, chapter files not skipped): 477 of 548 page sentences and 2228 of 2846 distinct SBS examples are found. Real misses include SBS `dukhaṃ` vs epub `dukkhaṃ` (chant 12) and `…` abbreviations (37).
- **Citation schemes differ.** `sbs_source_*` mixes `SNP13`, `TH251`, `DN16.21`, `MN2.4`, `DHPa1.2.1`, `DSa`, `PAT PK`, `Sri Lanka`. The epub uses `Snp 2.4`, `Thag 16.4`, `DN 16`, `Kp 7`, `Dhp A`, and verse numbers (`Snp 949`, `Snp 333-336`, `Pv 422`).
- **Corpus:** `root/pli/ms/sutta/{dn,mn,sn,an,kn}`, one JSON per sutta or range (`sn/sn22/sn22.22_root-pli-ms.json`, `kn/dhp/dhp273-289_root-pli-ms.json`). Segment ids look like `sn22.22:1.2`; the text uses `ṁ`. An `abhidhamma/` folder exists alongside but is out of scope.
- **`sbs_sync`:** `set` (one row; `--apply` writes), `replace` (keeps bold), `restore` (JSON backup), `tag_replace`, `connect(write=False)`.
- **dpd-db** has unrelated uncommitted files (`AGENTS.md`, `db_tests/…`, `gui2/data/…`, `kamma/lessons.md`, `misc/pat-bi/`). This thread touches only `dpd.db` and `sbs_index.csv` there, and the owner commits there.
- **The sbs-per audit** has 1681 lines, with chant tables keyed by file heading and `Line`. Its rows quote current text, and the file lists only open work.

## Assumptions & uncertainties

- 76 is assumed to be the epub's `Pubba-bhāga-nama-kāra-pāṭho`, and 77 is assumed absent (task 1.1).
- Epub typos in Pāli would still win; only citations get the corpus check.
- The trigram threshold is calibrated, not known. Chant wording that departs from the canon falls to JUDGE.
- Automatic word fixes can misfire where word division differs a lot. Every RULE item is in the owner's approval file.
- Proposal counts are unknown until phase 2.
- An `ALIASES` entry missing from the list shows up as a false citation difference. It goes to the corpus lookup, so it is not silently changed.

## Constraints

- **`docs/`:** change text only to the epub reading. Removing words is never RULE.
- **Off-limits columns:** never write `pat_*` or `discourses_*`. Sutta pages are out of scope.
- **Order of writes:** no DB, index, `docs/` or audit write before the owner gate and the backup.
- **Python rules** (`CLAUDE.md`): `pr` printer, a one-sentence header, ruff/pyright/pyrefly clean, targeted pytest only (never bare `uv run pytest`).

## How we'll know it's done

- **Tests:** `tests/test_epub_check.py` and `tests/test_epub_apply.py` pass, using a tiny epub zip, sqlite DB, bilara folder, index and audit file in `tmp_path`. Each test fails for its own reason.
- **Real data:** the owner-approved proposals are applied, the backup exists, and the section-4 re-checks pass with their outputs pasted into `plan.md`.
- **Audit:** the rows closed or overruled by the epub are removed, and the requoted rows carry the new text.
- **Typos:** the owner-approved issues are posted and their URLs recorded in `plan.md` (Phase 8).
- **Docs:** `README.md` and `kamma/tech.md` list `epub_check.py`. `epub_apply.py` is in `scripts/archive/`. Handoff 5's Inputs has fresh `sbs_check.py` counts.

## What's not included

- Sutta pages, the Pātimokkha, English sentence translations, chapter names.
- Epub passages that no page or SBS row covers.
- Changes to shared `sbs_sync` code or to dpd-db scripts.
- Keeping the audit's suggestion counts in step.
