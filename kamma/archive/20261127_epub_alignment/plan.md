# Plan: align the per pages, SBS and sbs_index.csv with the source epub (handoff 4.5)

Spec: `spec.md` (same folder). Source handoff: `kamma/draft/4.5-epub-check.md`. Follow-up: `kamma/draft/5-sbs-sync-preexisting.md`.

## Architecture Decisions

- **Two scripts.**
  - `scripts/epub_check.py` (permanent, read-only): reading, comparing, the corpus lookup, proposals.
  - `scripts/epub_apply.py` (one-time, moved to `scripts/archive/` at finalize): backup and writes.
  - The permanent tool can never write.
- **Reuse, no shared-code changes:**
  - `sbs_check.cites`, `load_index`, `page_chants`;
  - `verify_key.Doc`, `page_rows`, `Row.sentence`, `Row.source_label`;
  - `sbs_sync.norm`, `tag_replace`, `load_rows`, `connect`, `DB`, and its `set`/`restore` CLI.
  - Nothing in dpd-pali-courses changes.
- **One key function, `pkey()`** (`norm` → `ṁ`→`ṃ` → letters only), for epub, page, SBS and corpus text alike.
- **The chant map is module constants:** subtitle auto-match + `OVERRIDES` + `CHAPTER_FILES` skip + `NOT_IN_EPUB`.
- **The corpus is used only for page ≠ epub citations.** When page = epub, SBS follows without a lookup.
- **SBS fixes are per-row `set` commands** built with `tag_replace`, never cross-row `replace`.
- **Chant renames go to both places:** `sbs_index.csv` and the DB chant columns.
- **The proposal JSON in `kamma/audit/scratch/` (gitignored) is the source of truth** between gather and apply. The apply re-checks every old value first.
- ~~Edits only replace text within lines.~~ (Owner 2026-11-27: edits may add or delete lines; the apply renumbers the audit's line references for that page.)
- **Stdlib only:** `zipfile`, `re`, `html`, `json`, `difflib`, `csv`, `sqlite3`.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 — Read-only check | Fast | code and tests; design fixed in this plan |
| 2 — Corpus check, proposals, audit cross-check | Fast | mechanical classification by stated rules |
| 3 — Recommend JUDGE verdicts | **Pro** | linguistic judgement per item |
| 4 — Owner gate | Fast | presenting the file and recording verdicts |
| 5 — Apply and audit update | Fast | scripted writes with old-value checks |
| 6 — Re-check and docs | Fast | commands and doc edits |
| 7 — Round 2 | Pro (7.1–7.2), Fast (7.3–7.5) | verdicts, then gate and apply |
| 8 — Report epub typos upstream | **Pro** | typo vs variant is linguistic judgement |

## Phase 1 — Read-only check — *Fast*

- [x] 1.1 Epub reader and chant map
  - Create `scripts/epub_check.py` with a one-sentence purpose header and `from tools.printer import printer as pr`.
  - `read_epub(path)` returns, per file stem:
    - Pāli paragraphs (class `pali-*`; `<sup>…</sup>` and tags stripped; `html.unescape`);
    - the `subtitle`;
    - the `<h2>` link text;
    - the `suttaref` citations, each with the index of the last Pāli paragraph before it.
  - `chant_files(index, epub)`: auto-match by folded subtitle, skip `CHAPTER_FILES`, apply `OVERRIDES` (spec section 1), `NOT_IN_EPUB = {75, 77}`.
  - Before fixing the constants, confirm 76 and 77:
    - grep the epub text for `Sīl'uddesa`/`Sīluddesa`;
    - compare chant 76's page sentences with `passage-on-preliminary-paying-of-homage-protective`.
    - Correct the constants, and the spec, if they are wrong.
  - Tests in `tests/test_epub_check.py`, with a fixture that writes a tiny epub zip in `tmp_path`:
    - sup and tags stripped;
    - a citation attached to the paragraphs above it;
    - an override wins;
    - a chapter file is skipped;
    - a not-in-epub chant is listed.
  → verify: `uv run pytest tests/test_epub_check.py -v` passes. A real-data run maps 75 chants, and none of them to a chapter file.
  Done 2026-11-27: 5 tests pass; real run maps 75 chants (75 and 77 empty), none to a chapter file. Drift recorded in spec: chapter files are also split into `stem#k` sections and chant 65 maps to `enumeration-of-phenomena#0`; 77 confirmed absent; 76 confirmed (its page leader is chant 2's wording → WRONG-CHANT).

- [x] 1.2 Pāli and WRONG-CHANT
  - `pkey()`; split at `…`/`...`; fragments of 8 or more letters must be substrings of the chant key.
  - A miss that is found in another chant's key → `WRONG-CHANT`, else `PAGE-PALI` / `SBS-PALI`.
  - Page side: `page_chants` + `page_rows`, distinct `Row.sentence`.
  - SBS side: `load_rows(con, "sbs_N", "s.sbs_chant_pali_N in (…)", names)` for N = 1, 2, grouped by example with their ids.
  - `locate()`: the best epub span (difflib on the key) and the differing words on both sides.
  - Tests:
    - `ṁ`/`ṃ`, `’`/`'`, hyphen, case and space all compare equal;
    - a letter difference is reported with both words;
    - an ellipsis sentence passes;
    - a sentence from another chant gives `WRONG-CHANT`;
    - an SBS example with `<b>` passes when its letters match.
  → verify: the tests pass. On real data, `uv run python scripts/epub_check.py --only PAGE-PALI SBS-PALI WRONG-CHANT` shows chant 12 SBS `dukhaṃ` vs epub `dukkhaṃ`.
  Done 2026-11-27: 12 tests pass. Real run: PAGE-PALI 94, SBS-PALI 693, WRONG-CHANT 12 (before 1.5 baseline); chant 12 shows `dukhaṃ → dukkhaṁ`. Page sentences exclude the Pāli title line and multi-line bold translations (the shared `Row.sentence` keeps both); SBS/page diff words are tag-free. Locate window pad = 30 letters.

- [x] 1.3 NAME
  - Index `pali_chant` vs the epub subtitle, compared by `pkey`.
  - Index `english_chant` vs the `<h2>` text: NFC, whitespace collapsed, `’`→`'`, otherwise exact.
  - The page's English bold title line and its Pāli title line (the first plain line after the English title, before the citation or text), compared the same way.
  - Tests:
    - a Pāli name that differs only in `ṁ` or a hyphen passes;
    - a letter difference is reported;
    - an English case difference is reported;
    - a page title is checked.
  → verify: the tests pass. On real data, 27 (`Cha-sāraṇīya-dhammā` vs `Cha sāraṇīyā-dhammā`) and 49 (`Devā-` vs `Deva-`) are reported.
  Done 2026-11-27: 17 tests pass; real run reports both (index rows 27, 49) plus page titles. NAME total 28 at this point. Page layouts differ: (A) English bold line + Pāli title line (checked strictly), (B) one bold line that is the Pāli name (pages 42+) or English name (accepted if it matches either, new value = closest). The plain English line after the bold Pāli line in pages 19, 39–41 is not checked (known limit).

- [x] 1.4 Citations (no corpus yet)
  - Tokens via `cites`: ranges expanded, `/` split, raw upper-case text where `cites` gives nothing.
  - Agreement: a number prefix at a `.` boundary, or an `ALIASES` entry. Each entry carries a comment naming its source (`kamma/tech.md` → Sutta Reference Links).
  - Page sentence vs the epub `suttaref` of the paragraphs that hold it.
  - SBS `sbs_source_N` vs the epub citation of the paragraphs that hold its example.
  - Kinds: `PAGE-CITE`, `SBS-CITE`.
  - Tests:
    - prefix agreement (`DN16` vs `DN16.21`);
    - alias agreement (a pair `tech.md` supports);
    - a different sutta is reported;
    - a tradition label is compared as text.
  → verify: the tests pass. On real data, per-24's `SN 12.2 / VIBH 6.1 / VIBH 4.1.1` vs `Vibh 6 / SN 12.2` is not reported (owner ruling).
  Done 2026-11-27: 25 tests pass; real run PAGE-CITE 16, SBS-CITE 306; per-24 `SN 12.2 / VIBH 6.1 / VIBH 4.1.1` vs epub `Vibh 6 / SN 12.2` is NOT a difference (owner, 2026-11-27: a citation differs only when no token agrees). Rules refined after the first run (recorded in spec): a finding needs one of OUR tokens with no epub partner (extra epub parallels are not a difference); a passage that occurs at several places agrees if any occurrence agrees; `&` separates labels; a book with no number agrees with any number; `BOOK_ALIASES` (`KHP`=`Kp`, `DS`=`Dhs`, `DSa`=`Dhs A`) and `ALIASES` from tech.md plus `SNP13`=`Snp 2.1`, `SNP16`=`Snp 2.4` (sequential Snp numbering).

- [x] 1.5 Phase check
  - Run on `scripts/epub_check.py` and `tests/test_epub_check.py`:
    - `uv run ruff check --fix`
    - `uv run ruff format`
    - `uv run pyright`
    - `uv run --with pyrefly pyrefly check --min-severity warn`
    - `uv run pytest tests/test_epub_check.py -v`
  - Run `uv run python scripts/epub_check.py` and paste the count per kind here as the baseline.
  → verify: all four tools are clean, the tests pass, and the baseline counts are recorded below.

  Baseline (2026-11-27, `uv run python scripts/epub_check.py`): PAGE-PALI 94 · SBS-PALI 693 · WRONG-CHANT 12 · NAME 28 · PAGE-CITE 14 · SBS-CITE 306 (after the owner's 2026-11-27 rulings: any-token citation agreement; epub `ṁ` shown as `ṃ` in diffs).
  Phase 1 checks: ruff check/format clean, pyright 0 errors, pyrefly 0 diagnostics, 25 tests in the epub_check test file passed.

## Phase 2 — Corpus check, proposals, audit cross-check — *Fast*

- [x] 2.1 Corpus lookup for page ≠ epub citations
  - `corpus_file(token)` maps a token to a JSON file under `--corpus`, default `/Users/deva/Documents/dpd-db/resources/sc-data/sc_bilara_data/root/pli/ms/sutta`:
    - `DN n` → `dn/dnN_…`
    - `MN n` → `mn/mnN_…`
    - `SN a.b` / `AN a.b` → the file in `sn/snA/` or `an/anA/` whose id or range covers `b`
    - `DHP`, `SNP`, `THAG`, `KP`, `PV` → `kn/<book>/` by range
    - `None` for VIBH, DS, commentaries and traditions
  - `found_in(passage, file)`: the share of the passage's word trigrams (per-word `pkey`) present in the file's text.
  - Calibrate the threshold: 10 page = epub pairs must pass, 5 deliberately wrong suttas must fail. Record the value and the table here.
  - Verdicts: `epub-verified` / `epub-error` (only the page's found) / `judge`.
  - Tests, with a tiny bilara folder in `tmp_path`:
    - the epub is right;
    - the epub is wrong;
    - neither is found;
    - a range file (`dhp273-289`) is resolved.
  → verify: the tests pass, the calibration table is recorded here, and real per-24 prints a verdict for each token.
  Done 2026-11-27: 30 tests pass (5 new); ruff, pyright (0 errors), pyrefly (0 diagnostics) clean. Built as class `Corpus` (`files(token)`, `found_in`, `score`, `verdict`), `--corpus` option; each PAGE-CITE finding now carries `verdict` and per-token `scores` in `data` and its note. SBS-CITE verdicts (page = epub linking) are left to 2.2.
  **Drift (spec updated):** (1) per-word trigrams replaced by 10-letter runs of the `pkey` (`SHINGLE = 10`, `FOUND = 0.4`). Word trigrams left 68 of 388 page = epub pairs under 0.5 because of word division (page/epub `kiccam'ātappaṃ` vs corpus `kiccamātappaṁ`) and 2-word phrases. (3) Owner ruling 2026-11-27: verdict `same-sutta` when one of our tokens and an epub token resolve to the same file (numbering differences kept); test added (31 pass). Real PAGE-CITE after it: epub-verified 7, same-sutta 3 (per-16 `Snp 22 [v 333–335]`), judge 4, epub-error 0. (2) Bare Snp/Thag/Pv numbers try both the sequential sutta file and the PTS verse file via bilara `reference/` (`vnp`, else `vns`).
  Calibration (`temp/epub_calibrate.py`, threshold 0.4; 10 right pairs are page = epub, including the 4 lowest genuine ones of 388):

  | Page:line | Token | Expected | Score | Result |
  | --- | --- | --- | --- | --- |
  | per-21:51 | SN46.3 | found | 0.49 | pass |
  | per-40:101 | SN22.59 | found | 0.48 | pass |
  | per-55:158 | SNP1.8 | found | 0.43 | pass |
  | per-55:306 | SNP1.8 | found | 0.46 | pass |
  | per-22:8 | DN22 | found | 0.91 | pass |
  | per-41:8 | SN35.28 | found | 0.89 | pass |
  | per-53:45 | SNP2.4 | found | 1.00 | pass |
  | per-39:11 | SN56.11 | found | 1.00 | pass |
  | per-25:8 | AN8.53 | found | 1.00 | pass |
  | per-66:87 | SN56.24 | found | 0.76 | pass |
  | per-55:158 | MN131 | not found | 0.00 | pass |
  | per-21:51 | DN21 | not found | 0.10 | pass |
  | per-40:101 | AN8.53 | not found | 0.02 | pass |
  | per-53:45 | SN22.59 | not found | 0.00 | pass |
  | per-25:8 | KP7 | not found | 0.00 | pass |

  Over all 388 pairs and 1893 unrelated-sutta probes: no genuine pair below 0.43 apart from correct misses (13 per-24 sentences that are Vibh wording scored against SN 12.2; 3 per-42 lines not in Kp 7); unrelated text scored ≥ 0.4 only for stock formulae (`idam'avoca bhagavā…`, `evaṃ me sutaṃ…`, the four-truths list), which really are in those suttas. Margin is thin (0.43 vs 0.40).
  per-24 (not a finding): `SN 12.2 / VIBH 6.1 / VIBH 4.1.1` vs epub `Vibh 6 / SN 12.2` → epub-verified; SN12.2 1.00, VIBH6 —, VIBH6.1 —, VIBH4.1.1 — (outside `sutta/`).
  Real PAGE-CITE (14): epub-verified 10, judge 4 (per-32 `Trad`, per-42 `MJG`, per-69:5 `Thai`, per-74 `Sri Lanka`), epub-error 0.

- [x] 2.2 Proposals file
  - `--proposals FILE` writes the JSON and a rendered `.md` beside it. Item fields as in spec section 2; RULE/JUDGE rules as in spec section 2.
  - **Page Pāli fix:** the epub words in page convention, on the sentence line and in the identical Pāli cells of that table. JUDGE when a changed word's last 2 letters change (spec decision 9).
  - **Page citation fix:** only the `[label](url)` markup changes (spec decision 10); `same-sutta` gives no item.
  - **SBS Pāli fix:** `uv run python kamma/edits/scripts/sbs_sync.py set <id> sbs_example_N=<new>`, with the value built by `tag_replace`. A conflict makes the item JUDGE. Dry-run every command and store its output.
  - **SBS citation fix:** per-row `set <id> sbs_source_N=<new>`.
  - **Rename:** an `sbs_index.csv` row edit plus `set` commands for every DB row holding the old `sbs_chant_pali_N` (and the `sbs_chant_eng_N` value) for N = 1, 2.
  - **Page citation fix:** the new label and link (`tech.md` anchor rules).
  - Tests:
    - a word fix keeps page conventions;
    - adding or removing a word gives JUDGE;
    - a change crossing a bold boundary gives JUDGE;
    - a rename emits the index edit and DB commands for both N;
    - no `pat_*`/`discourses_*` column is ever named.
  → verify: the tests pass. `uv run python scripts/epub_check.py --proposals kamma/audit/scratch/epub-proposals.json` writes both files. Paste the item counts per kind and class here. Spot-check 5 items per kind against the epub by hand and note the result here.
  Done 2026-11-27: 40 tests pass (9 new: the 5 above plus SBS bold kept with dry run, sandhi/large-change guards, page-cite markup-only edit, SBS-CITE page = epub and no-page cases); ruff, pyright (0 errors), pyrefly (0 diagnostics, 0 suppressed) clean. Run takes ~4 s; DB dry runs go through `sbs_sync.main` in-process. **Drift recorded in spec section 2 ("As built in task 2.2")**: letter-level fixes along the `locate` alignment with a self-check; extra conservative JUDGE triggers; SBS-CITE decision table including the no-page case (corpus verdict of the SBS citation); SBS citation forms.

  | Kind | RULE | JUDGE |
  | --- | --- | --- |
  | PAGE-PALI | 25 | 69 |
  | SBS-PALI | 421 | 272 |
  | WRONG-CHANT | 0 | 12 |
  | NAME | 23 | 5 |
  | PAGE-CITE | 4 | 7 |
  | SBS-CITE | 171 | 82 |

  Kept without an item: PAGE-CITE same-sutta 3, SBS-CITE same-sutta 53. (The 6.1 re-check must treat these as agreed, like `leave` items.)
  Spot-check (seeded random 5 RULE items per kind, all WRONG-CHANT sampled): every changed word is the epub's reading. PAGE-PALI `paṭisankhā→paṭisaṅkhā`, `piṭakattay'ānubhavena→…ānubhāvena`, `kathaṃ-bhūtassa→katham-bhūtassa` + `vītivattantī'ti→vītipatantī'ti`, `nirayāy'upakaḍḍhati→…ūpakaḍḍhati`, `sanghāṭi…→saṅghāṭi…`; SBS-PALI `pathaviṃ→paṭhaviṃ` + `vātehi→vātebhi`, `paṭibhāṇado→paṭibhānado`, `yatha→yathā`, `paṭicchādāya→paṭicchadāya`, `titikkhā→tītikkhā`; NAME 17, 27, 34, 39, 68 match the epub `<h2>`/subtitle; PAGE-CITE all 4 (per-08 ×2, per-16, per-63) epub-verified; SBS-CITE `SN45.8→DN22` (page DN 22.18 agrees with the epub), `AN3.156→AN3.155` (corpus 1.00 vs 0.00). Note for the owner gate: per-08:7 `SN 6.2 → AN 4.21` scores 0.83 on both (parallel suttas); by the spec rule the epub wins.
  Bugs found and fixed while spot-checking: region word swaps could garble words (`'yaṃ`), sandhi deletions beside a hyphen (`kantāra-ddhāna`), and an alignment running past the end of an SBS example (`mah'ānisaṃsā'ānāpānassati`) — all now JUDGE by the guards above.

- [x] 2.3 Audit cross-check
  - Parse the chant tables of `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`: `ID | Line | Word | Suggestion | Source | Re-check`, with the page file taken from the `` `per-NN-….md` `` line under each `## NN —` heading.
  - For each page proposal, tag the open rows on the same file + line:
    - `closes-audit: <ID>`: the row proposes the epub's reading. Stays RULE.
    - `conflicts-audit: <ID>`: the row proposes another reading of the same text. JUDGE; default recommendation: apply the epub, remove the row.
    - `requote-audit: <ID>`: the row quotes text we change but targets another cell. Stays RULE.
  - Tests, on a tiny audit file in `tmp_path`: the agree, contradict and requote cases.
  → verify: the tests pass, and the tag counts are pasted here.
  Done 2026-11-27: 42 tests pass (2 new); ruff, pyright (0 errors), pyrefly (0 diagnostics) clean. `--audit` option (default the sbs-per audit); each item carries `audit: [{tag, id, audit_line, row, pairs}]`. **Drift (spec updated):** the audit also has 375 "Fresh look" rows (`| per-NN-….md:line | Current | Problem | Suggested | Conf. |`, no ID column); they are tagged too, with id `L<audit line>`, because several sit on lines we edit. Titles (NAME) compare words case-sensitively; citation rows compare citation tokens (`Th 4.10` agrees with `Thag 4.10` by corpus file).
  Tags on the real data (942 audit rows parsed): closes-audit 17 (03-09, 05-09, L1270, L1429, L1622, L1623, L1627, L1630, L1634–L1636, L1638–L1641, L1666, and L1668 on a JUDGE item), conflicts-audit 1 (39-01: the row proposes `Dhammacakkappavattana-Sutta`, the epub `-sutta`; item E0821 is now JUDGE), requote-audit 3 (18-03, L1663, L1672, all on JUDGE items). Counts after 2.3: NAME RULE 22 / JUDGE 6; other kinds unchanged.

- [x] 2.4 New citation anchors
  - Run `uv run python scripts/check_sutta_links.py` (network) on the new links only, listed in a temp file in `temp/`. A failing link turns its item into JUDGE.
  → verify: the output is pasted here, and no RULE item has a failing link.
  Done 2026-11-27: `temp/epub_new_links.md` lists the 4 new URLs (E0828 `#an4.21`, E0830 `#snp4.15`, E0832 `#sn56.11` (JUDGE), E0834 `#an3.155`; E0829 keeps its existing `#thag4.10` URL, only the label changes). `uv run python scripts/check_sutta_links.py --refresh temp/epub_new_links.md` → `checking 4 links, 4 pages  ok  20.466`. No failing link, no item changed class.

- [x] 2.5 Phase check
  - Run the four lint/type tools and `uv run pytest tests/test_epub_check.py -v`.
  → verify: everything is clean and passing.
  Done 2026-11-27: ruff check/format clean, pyright 0 errors, pyrefly 0 diagnostics, 42 passed. `uv run python scripts/epub_check.py` still gives the Phase 1 baseline (PAGE-PALI 94 · SBS-PALI 693 · WRONG-CHANT 12 · NAME 28 · PAGE-CITE 14 · SBS-CITE 306), so the `locate`/`align` refactor changed no finding. JUDGE items for Phase 3: 448 (PAGE-PALI 69, SBS-PALI 272, WRONG-CHANT 12, NAME 6, PAGE-CITE 7, SBS-CITE 82).

## Phase 3 — Recommend JUDGE verdicts — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): a linguistic judgement on each JUDGE item

- [x] 3.1 For each JUDGE item, write a `recommendation` (apply / leave / edit + new value) and a one-line `reason` into the JSON. Rules:
  - The epub wins for Pāli and names.
  - For citations, the corpus verdict wins.
  - For a table row after a word change, check `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<sentence>"`. The DPD example rule from `kamma/audit/audit-guide.md` applies.
  - For a `conflicts-audit` item, the default is: apply the epub, remove the row.
  → verify: a count over the JSON shows 0 JUDGE items without a recommendation and reason. Then re-render the `.md`.
  Done 2026-11-27 (Opus): 448 JUDGE items, 0 without recommendation/reason. The decisions are a script, `kamma/audit/scratch/epub-recommend.py` (gitignored; `uv run python kamma/audit/scratch/epub-recommend.py` re-applies them to a freshly generated JSON and fails loudly on any id or text it cannot match). **Do not re-run `--proposals` without re-running that script** — it overwrites the JSON.

  | Kind | apply | edit | leave |
  | --- | --- | --- | --- |
  | PAGE-PALI | 10 | 17 | 42 |
  | SBS-PALI | 15 | 106 | 151 |
  | WRONG-CHANT | 0 | 1 | 11 |
  | NAME | 5 | 0 | 1 |
  | PAGE-CITE | 0 | 1 | 6 |
  | SBS-CITE | 39 | 3 | 40 |

  **Drift (spec updated, section 3):** an `edit` item carries `rec_edits` (same shape as `edits`: page `path`/`line`/`old`/`new`, DB `id`/`column`/`old`/`new`/`command`), which the apply uses instead of `edits`; `manual: true` marks the 2 edits that change a line count (E0050, E0076), done by hand after the apply. `render_md` now prints `rec_edits` and `manual` (test added; 43 pass; ruff, pyright 0 errors, pyrefly 0 diagnostics). An `edit` whose computed values equal the proposal's own `edits` was recorded as `apply`.
  **Groups (for the owner):** `leave` — SBS's hyphenated sandhi resolution (`X-Y` for the epub's `X’Y`, 72 items), canon quotative `'ti` endings (20 SBS + 3 page), abridged SBS examples / aligner run-on, chant 37's list (not in the epub's Pāli), post-Pātimokkha text (chant 77), chant leaders cited `Thai` (30; not in the cited sutta, corpus < 0.4), page text the epub chant omits where removal would delete table rows. `edit` — real letter fixes only (resolution vowels `arambhāya→ārambhāya`, `pakāseti→pakāsesi` ×14 in chant 3, `navaṃ`/`aviruḷhi` in chant 54, chant 55 Metta-sutta wording, …), keeping SBS's sandhi convention. ṃ-assimilation (`yaṃ→yam`, `evaṃ→evan`, `yadatītam pahīnan`) follows the RULE precedent; the owner may leave that group as a block.
  **Epub typos found (left; owner may report them):** chant 24 `domanss’upāyāsā` (the cause of all 10 chant-24 WRONG-CHANT items), chant 39 `oḷāro` for SN 56.11 `uḷāro` (E0518; **overruled by the owner at 4.1: apply `oḷāro`, not a typo — DPD has `oḷāra`, 'vast; massive', from `uḷāra`**), chant 39 `bhikkhu` for `bhikkhū`.
  **Audit rows affected beyond the 2.3 tags:** E0013 makes row 18-03 moot (its word `kho` goes) → remove; E0076 closes L1668 (already tagged).
  NOTICED — NOT TOUCHING: `per-55-karaniya-metta-sutta.md` table cells keep stray commas (`anupaggamma,`, `anavasesā,`); E0069 keeps the comma.

## Phase 4 — Owner gate — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 4.1 Present `kamma/audit/scratch/epub-proposals.md` to the owner:
  - counts per kind and class;
  - every JUDGE item with its evidence and recommendation;
  - the RULE items grouped by kind.
  Record a verdict per JUDGE item in the JSON, and the owner's dated approval here.
  → verify: every JUDGE item has a verdict, and the approval line is present.
  **Owner approval, 2026-11-28:** all verdicts approved (rounds 1–2 above, 4.2–4.6, and 4.8 including the `pubbakicca-concord` edits). 1125 items, 0 JUDGE items without a verdict (apply 635 · edit 261 · leave 229).
  **Drift (owner, 2026-11-27):** the 5320-line file is too long to review. Approval is by group; the owner reads only doubtful items. Verdicts so far (round 1, not yet written to the JSON):
  - SBS hyphenated sandhi resolution (72): leave. Chant leaders cited `Thai` (30): leave. Chant 37 list (34): leave (the epub has it, split by the English in a table). Chant 24 WRONG-CHANT (epub typo `domanss’upāyāsā`) and chant 39 `bhikkhu`: leave.
  - Canon quotative `'ti` (20 SBS + 3 page): **change to the epub's version** (was leave).
  - Resolution-vowel fixes, chant 3 `pakāseti→pakāsesi`, chant 54 `navaṃ`/`aviruḷhi`, `avañjhā`, `Sabrahmacārīhi`: apply the recommended edit. E0827, E0837: leave. **E0518: apply `oḷāro`** (was leave). E0050, E0076: agree with the recommended edits.
  - ṃ-assimilation: apply, but **m/n is joined to the next word with `'`, never a space** (`yaṃ pan'āniccaṃ` → `yam'pan'āniccaṃ`).
  - `lakkhaṇa` with the Anattalakkhaṇa-sutta example: keep (the chant's name).
  - **New work requested:** chant 77 text is in `sources/Nanatusita_Bhikkhupatimokkha.epub` (compare against it); abridged SBS examples (14): replace with another example of the same word from the chant that agrees with the epub, where one exists; page text the epub omits in its chant: move it to the chant that has it.
  - Round 2 (owner, 2026-11-27):
    - E0048 + E0832: apply both (the epub's Teaching chapter, chant 18, has no closing; `te bhikkhū` is only in chant 41).
    - **Line counts may change; the apply renumbers the audit's line references instead** (E0050 deletes the `ārāme` row; E0076 as recommended). This replaces the "line counts unchanged" architecture rule.
    - `'ti` removal follows the epub letter for letter, including the vowel before it (`munī'ti → muni`, `sampādethā'ti → sampādetha`).
    - Words the epub drops from its chant are dropped (with their table rows); sentences in another chant's epub text are moved to that chant.
    - Group A (RULE letter fixes) approved except: `saṅkha- → sankha-` (17): **leave**, epub typo (DPD has no `sankha`). `pātimokkha`/`pāṭimokkha`: follow the epub per chant (it differs by chapter). Metrical lengthening (`tītikkhā`, `āvahāti`), `abyāpajjhena`, `kiñci`: apply.
    - **Headword rule:** an SBS example's bold word must be spelled as its row's headword. When an epub fix changes that spelling and DPD has a headword with the new spelling (`āvahati 1 → āvahāti`, `abyābajjha 1.1 → abyāpajjha 1.1`), the example moves to that row; where that row already has it, it is only removed from the old one.
    - `suvuṭṭhitaṃ → suhuṭṭhitaṃ`: add the example to `suhuṭṭhita` (id 64658).
    - Groups B–H approved as recommended.
    - Still open: E0076 split of `viriyamhinā` (`viriyamhi` + `inā`, or `viriyaṃ hi inā`).

- [x] 4.2 (Pro) Owner verdicts, added to `kamma/audit/scratch/epub-recommend.py` (section "owner gate"; drift: one script, not a separate `epub-verdicts.py`, so a re-run of `--proposals` is still repaired by one command). Every item gets `verdict` (apply / edit / leave), `group` and `final_edits` (what the apply writes; replaces the `edits`/`rec_edits` choice); owner overrides also get `verdict_reason`. Transforms on all final edits: `saṅkha-` kept, assimilated nasal joined with `'` (difflib word pairing, line breaks kept), and `POST` fixes for 2 RULE items whose letter fix cut the bold headword (`dhammakkhandh`, `vevaṇṇiy`; SBS sandhi resolution kept). E0050/E0076 lose `manual`; a `(delete this row)` edit deletes the line.
  → verify: done 2026-11-27. 1091 items, 0 without verdict (apply 631 · edit 223 · leave 237). 1434 final edits (db 1287, page 136, index 11): every page `old` is on its line, every DB `old` equals the current value, no two items edit the same line/field. No assimilated nasal is still followed by a space. Groups (count): sandhi-hyphen 72, chant37-list 34, leader-thai 30, owner-ti 24, rule+nasal-apostrophe 57, rule+sankha-kept 17 (leave), pakasesi 14, abridged-sbs 14, chant77-text 15, owner-drop 6, rule 569, single 230 (incl. names, citations).
- [x] 4.3 (Pro) Headword moves (owner answers 2026-11-27, encoded as `headword_ops` in the JSON by `epub-recommend.py`: 15 moves, 12 clears, 1 set, 1 add):
  - bodhi 1 (48661) **stays** (no move). upaggamma → **upagamma 1** (15422). sarabū (61033): **clear** (the epub's `sarabhū` is right; DPD lacks the word yet). pathavissita (42019): clear. avirūḷhi 1, avirūḷhichanda, senāsanagilānappaccaya, mātāpitūpaṭṭhāna, chaccābhiṭhānāni, upasampadā 1, upakaḍḍhati: keep in place. **`paṭīgha` is an epub typo** → added to `TYPOS` with `sankha` (E0068 keeps only `kiñci`; E0696, E0708 now leave). pavedesi 1 (45022): its example becomes chant 3's `… sacchikatvā <b>pavedesi</b>.` (`set`, after E0107's edit). All other moves as listed below.
  - Owner 2026-11-27: all 11 SBS rows with `paṭīghasaññā` (13354 ex. 2; 19773 32936 36176 36697 36698 44411 48877 74631 75743 80227 ex. 1) → `paṭighasaññā`: 74631 through E0716's final edit, the other 10 as `set` ops. E0076: `viriyamhinā` = `viriyaṃ hi inā` (the reading of `inā` as `iminā` is the Pro analysis, accepted by the owner); row 170 becomes two rows (`viriyaṃ-`, `hi-`), row 171 `inā`, translation line 173 rewritten. A page edit's `new` may hold `\n` (inserted lines). `headword_ops` now: move 15, clear 12, set 11, add 1.
  The list as found: for every applied SBS edit whose bold word's spelling changes, compare it with the row's lemma (DPD `lookup`); list the move (target id) or removal per item, plus the `suhuṭṭhita` addition. Owner approves the list.
  → verify: the list is pasted here with the owner's approval.
  Found 2026-11-27 (70 bold changes; tool: `sbs_sync.py move` / `clear`, which create a missing target row):
  - **Move** (target empty): 13035 āvahati 1 → 13039 āvahāti; 63502 sukhamāvahati → 63503 sukhamāvahāti; 48661 bodhi 1 → 48638 bojjha; 1647 aññāsikoṇḍañña → 1604 aññākoṇḍañña; 40686 paṭibhāṇada → 40699 paṭibhānada; 40684 paṭibhāṇa → 40690 paṭibhāna 1.1; 14566 uṇṇanābhi → 14572 uṇṇānābhi; 69932 vīriyindriya → 68927 viriyindriya; 64152 suppatiṭṭhita → 64069 supatiṭṭhita 1; 34952 dhammānudhammappaṭipanna → 74469 dhammānudhammapaṭipanna; 69859 vītivattati → 69850 vītipatati; 69679 vihaṃsu ex. 1 → 69665 vihari 1.1 (ex. 2 `vihaṃsu tap'parāyaṇā` stays).
  - **Move into slot 2** (target has another sentence): 42023 pathavī 2 → 41510 paṭhavī; 3597 anatthasaṃhita → 3596 anatthasañhita; 61582 saṃkhittena → 56832 saṅkhittena.
  - **Remove only** (target already has the same example): 39022 pakāseti 2 (39028); 7440 abyābajjha 1.1 (7413); 7444 abyābajjhaparamatā (7418); 48046 balibaddha (48045); 1377 ajjhupagata 1 (1394); 58662 sappañña (58609); 41814 patirūpa (40762); 61643 saṃyama 1 (57387); 24964 gilānappaccaya (24959); 24966 gilānappaccayabhesajjaparikkhāra (24961).
  - **Owner questions:** 15432 upaggamma → upagamma 1 or 2; 61033 sarabū: epub `sarabhū` is DPD's river (61044), not the lizard → leave as epub typo?; 42019 pathavissita: epub `paṭhaviṃ sito` is two words, so the compound has no example → clear?; 10664/10666 avirūḷhi(chanda): DPD has only adj `aviruḷhī` (88607); 64917 senāsanagilānappaccaya, 52184 mātāpitūpaṭṭhāna, 27287 chaccābhiṭhānāni, 16129 upasampadā (`ūpa-`), 15317 upakaḍḍhati (`ūpa-`), 40343 paṭigha (`paṭīgha`): no headword with the new spelling → keep the row.
  - Not moved: assimilated nasals (`yam`, `yan`, `katham`, `mānasam`, `saṅgaran`, `yadatītam`) stay with their ṃ headwords; inflection or resolution-vowel changes that still match the row (19).
  - **Add:** 64658 suhuṭṭhita (no sbs row yet): `sunakkhattaṃ sumaṅgalaṃ,\nsupabhātaṃ <b>suhuṭṭhitaṃ</b>,\nsukhaṇo sumuhutto ca,\nsuyiṭṭhaṃ brahmacārisu.`, source `AN3.155`, chant/sutta/chapter as row 63985 (Jaya-parittaṃ).
  NOTICED — NOT TOUCHING: 45022 pavedesi 1 has its example's bold on `pakāseti` (now `pakāsesi`), not on a form of `pavedesi`; pre-existing.
- [x] 4.4 (Pro) Sentences to move: page sentences the epub has only in another chant; give source and target page and line. Owner approves.
  **Owner approved all six, 2026-11-27.** Encoded in `epub-recommend.py` ("sentences moved or dropped"): E0014, E0026–E0028 (the per-24 block split across the three items by line range), E0031, E0032, E0033 → verdict `edit`, group `owner-drop`. New item field `audit_remove` (audit row ids the apply removes because the edit makes them moot; also set on E0013 → `18-03`, which spec 3 already required). per-26:8–11 has no item yet (untabled line): it is handled in 4.7/4.8. Verify: the script exits 0; no page line is edited by two items; per-24 deletes 78 lines.
  Found 2026-11-27. Method: every clause (split at `, ; . : — – ? !` and ellipses, ≥ 12 letters) of every per-page line, tabled or not, `pkey`-searched in its own chant's epub text and in every other chant's. Only 4 clauses are in another chant: per-18:118 (chant 6), per-24:29 (epub typo, ruled leave), per-39:41 (E0048, ruled), per-40:7 (E0050, ruled). The other candidates are in no chant, so the owner's drop rule applies, not a move.
  - **Move** E0014 per-18:118 `soka-parideva-dukkha-domanassupāyāsāpi dukkhā` → chant 6; per-06:254 already has it with its table, so the move is a deletion from per-18: line 118 cut after `maraṇampi dukkhaṃ`; rows 134–140 deleted; translation 142 → `Birth is suffering, ageing is suffering, sickness is suffering, death is suffering.` (−7 lines).
  - **Drop** E0026–E0028 per-24:378–465 (Vibhaṅga twofold `bhava`; epub: `Tattha katamo upādāna-paccayā bhavo / Kāma-bhavo rūpa-bhavo arūpa-bhavo / Ayaṃ vuccati upādāna-paccayā bhavo`): delete 378–431; 432–433 → `kāmabhavo, rūpabhavo, arūpabhavo.`; delete rows 440–454; translation 456 → `existence in the realm of sense desire, existence in the realm of form, existence in the formless realm.`; delete 458–465 (−78 lines). Audit rows made moot: 24-07, L1370, L1449, L1450, L1500.
  - **Drop** E0031 per-26:21 tail ` — ayaṃ dhammo, ayaṃ vinayo, idaṃ satthusāsanan'ti.` (the epub has it once, after the fourth source = page line 97); rows 37–42 deleted; translation 44 cut after `has been learned.` (−6). Moot: L1564, L1571.
  - **Drop** E0032 per-26:132 head `tāni ce sutte otāriyamānāni vinaye sandassiyamānāni`; rows 136–141 deleted; translation 153 → `If they neither fit the discourses nor agree with the discipline, in this regard a conclusion should be made.` (−6).
  - **Drop** E0033 per-27:8–20 (opening `ekaṃ samayaṃ bhagavā kosambiyaṃ viharati ghositārāme`, table, translation); the `[MN 48]` line 7 then sits above `chayime…` (−13).
  - **Drop (new item, untabled line the checker skips)** per-26:8–11 `ekaṃ samayaṃ bhagavā bhoganagare viharati ānandacetiye` + translation (−4).
  NOTICED — NOT TOUCHING (not moves; untabled lines are outside the checker): per-39:139–141 (`dasasahassi`, `uḷāro`, `imaṃ udānaṃ`, `devānubhāvanti` vs epub), per-40:217/234/251/269 (`yaṃ pan'` assimilation), per-40:330–342 (`yā kiñci` vs epub `yā kāci`), per-54:138 (`yaṃ buddha-seṭṭho` vs `Yam’buddha-`).
- [x] 4.5 (Pro) Chant 77 against `sources/Nanatusita_Bhikkhupatimokkha.epub` (a second source for that chant only); its items join the proposals.
  **Owner approved 2026-11-27, and added chant 75** (`pubbakicca`, see 4.7). The recommendations below are encoded in 4.8, once 4.7 has created the items.
  Analysis 2026-11-27 (decision recorded in spec 1, "Second source"; code in 4.7):
  - The epub's post-Pātimokkha part (spine after `cover-post-patimokkha`) is `pubba-bhaga` (Namo tassa + sacca-kiriyā gāthā), `siluddesa` (MN 6), `tayana-gatha` (= chant 15, has its own page), `ovada-patimokkha` (Dhp 183–185). Each file is Pāli under its first `<h1>`, then English under a second `<h1>` with the **same** `pali-*` classes, so only the first `<h1>` section is Pāli. Pāli is also in class-less `<p>` and `class="intro"` (`〈 … 〉` leaders); citations are right-aligned `<p>[MN 6]</p>`, not `suttaref`; `[3x]` is a marker.
  - Map: 77 → `siluddesa` + `ovada-patimokkha` (the page's "Pāṭimokkha Exhortation" section, lines 193–208, has no index chant of its own and is checked with 76+77); 76 → main-epub file + `pubba-bhaga` (the page's sacca-kiriyā lines 36–76 are under chant 76's heading, and the main epub's chant 76 has only `Namo tassa`).
  - Scratch preview (`kamma/audit/scratch/epub-nt-preview.py`, this mapping): all 13 page items E0085–E0097 and SBS items E0798, E0799 **disappear** (the page agrees with the second source). Remaining: page 87 `sīluddesa-pāṭha` and 195 `ovāda-pāṭimokkha gāthā` (section title lines read as text → leave, like other title lines); SBS 15145 `sīla-<b>uddesa</b>pāṭhaṃ` (SBS sandhi resolution → leave); SBS 60302 `sampannapātimokkha` and 60305 `sampannasīla`: `pātimokkha` → `pāṭimokkha` ×2 and `sikkhāpadesu.` → `sikkhāpadesū'ti.` (recommend edit; DPD has no `sampannapāṭimokkha`, so 60302 stays on its row, as the 4.3 "no headword with the new spelling" cases).
  - Second-source citations are not compared: SBS `AN10.71` and the epub's `MN 6` both hold the passage.
  - Not in scope, noticed: the same epub has `pubbakicca` (chant 75, `NOT_IN_EPUB` today).
- [x] 4.6 (Pro) The 14 abridged SBS examples: for each, an example of the same word from the chant that agrees with the epub, or "none found". Owner approves.
  **Owner approved 2026-11-27.** Encoded in `epub-recommend.py` (section "abridged SBS examples", `sbs_new`): 12 items verdict `edit`; E0352, E0543 stay `leave`. Script exits 0 (apply 627 · edit 244 · leave 220).
  Found 2026-11-27. Each new value was checked by `kamma/audit/scratch/epub-abridged.py`: every ellipsis fragment's `pkey` is in the chant's epub key, and the bold words are unchanged. All 12 replacements are the same passage completed from the epub, in SBS conventions (`ṃ`, compounds closed, `'`).
  - Chant 24 `bhavo` (E0365 9075, E0366 9084, E0370 21015, E0383 55222): `tattha katamo bhavo?` → `tattha katamo upādānapaccayā bhavo?`.
  - Chant 24 `jāti` (E0377 31316, E0379 40780, E0380 45441, E0384 57722): `ayaṃ vuccati jāti.` → `ayaṃ vuccati bhavapaccayā jāti.`.
  - E0367 13608: `idaṃ vuccati nāmarūpaṃ.` → `idaṃ vuccati viññāṇapaccayā nāmarūpaṃ.`.
  - E0388 36456 ex. 2: insert `tattha katamaṃ rūpaṃ?` before `cattāro`, and `cattāro ca mahābhūtā` → `cattāro mahābhūtā` (epub drops `ca`).
  - E0354 34955: insert `viharati` after `dhamm'ānupassī</b>`.
  - E0456 54046 ex. 2 (`yāva'd'eva`): the example is the food formula from another text (`āhāraṃ āharissāma`); replaced by chant 31's `paṭisaṅkhā yoniso piṇḍapātaṃ paṭisevāmi, n'eva davāya na madāya na maṇḍanāya na vibhūsanāya, <b>yāva'd'eva</b> imassa kāyassa ṭhitiyā yāpanāya`.
  - No change: E0352 4775 (only SBS's `vedanā-anupassī` for the epub's `vedan’ānupassī`, the approved sandhi-hyphen convention; with the epub's form it matches); E0543 55472 (`anatta<b>lakkhaṇa</b> sutta`, owner 4.1: keep).
- [x] 4.7 (Fast) Checker extensions: untabled page lines (owner 2026-11-27: "untabled lines also need to be synced"), italic lines as English, the second epub for chants 75–77, stable ids. ⚠️ MODEL SWITCH REQUIRED (Fast tier) before this task.
  - In `scripts/epub_check.py`, `page_sentences` (or a sibling it calls) also returns each plain Pāli line that has no table: not a table row, not inside a bold block (`drop_bold_blocks`), not a heading, citation line, link/nav line, blank line or the Pāli title line. Consecutive untabled plain lines form one sentence, as tabled sentences do.
  - They are checked as `PAGE-PALI` like tabled sentences; a fix edits the line only (no table cells). Items carry `"untabled": true`.
  - Tests in `tests/test_epub_check.py`: an untabled line with a letter difference is reported and fixed; a multi-line bold translation is not read as Pāli; a citation line and the title line are not read.
  - **Second source (4.5):** `--second-epub PATH` (default `sources/Nanatusita_Bhikkhupatimokkha.epub`) read into stems `nt:<stem>`, Pāli = the `<p>`/`<li>` text of the first `<h1>` section only (citation paragraphs `[…]` skipped, `〈 〉` and `[3x]` removed); `SECOND = {75: ["pubbakicca"], 76: ["pubba-bhaga"], 77: ["siluddesa", "ovada-patimokkha"]}` appended to `chant_files`' result; 75 and 77 leave `NOT_IN_EPUB` (which becomes empty). `pubbakicca` has a single `<h1>` (its English is a separate file, `preliminary-duties`), so its whole body is read; it holds `<li>` items and speaker labels (`Saṅghatthera:`, `Everyone:`), harmless extra letters in the key.
  - **Italic lines are English** (chant 75's page `pubbakicca-analysis.md`: Pāli line, table, bold translation, then an italic `*…*` English line). Today `page_sentences` takes that italic line as the sentence (the preview gives 21 chant 75 page "differences", all English). Italic lines must never be read as Pāli, tabled or untabled; the Pāli sentence is the plain line above the table. Pāli only: names and citations of these stems are not compared. Reference implementation: `kamma/audit/scratch/epub-nt-preview.py` (`uv run python kamma/audit/scratch/epub-nt-preview.py`). Test: a tiny second epub whose English `<h1>` section is not read.
  - **Stable ids:** `--proposals` must not renumber. When the output JSON exists, an item whose (kind, chant, location, old) equals an old item keeps its id; new items get ids after the old maximum; ids of vanished items are not reused. Test it.
  - In `epub-recommend.py`, delete the decisions (`put`/`owner`) of ids that no longer exist (expected: E0085–E0097, E0798, E0799, by 4.5); nothing else.
  → verify: the tests pass; the four lint/type tools are clean; a real run reports per-26:8 (`bhoganagare`), per-39:139–141, per-40:330–342 and per-54:138, and no English line; chant 76/77 findings match the 4.5 preview; chant 75 page findings contain no English line (`epub-nt-preview.py` with chant 75 gave ~30 SBS-PALI items for 75, mostly hyphen sandhi, `eko/cha` vs `dve/pañca` season counts, and `paṇṇaraso/cātuddaso/sāmaggo` template choices). Re-run `--proposals`, then `epub-recommend.py` (exit 0; ids of all pre-existing items unchanged — compare against a copy of the JSON taken before). Paste the new counts here.
  Done 2026-11-27 (Fast): 49 tests pass (6 new: untabled lines/title/citation/nav/bold not read; italic is English; untabled fix edits the line only; second epub reads the first `<h1>` only; second stems join `chant_files` and NAME skips them; stable ids); ruff check/format clean, pyright 0 errors, pyrefly 0 diagnostics.
  - **Code:** `scripts/epub_check.py`: `read_second`, `SECOND`, `--second-epub`, `NOT_IN_EPUB` empty; `untabled_runs`/`plain_pali_line`/`ITALIC` and `PageSentence.untabled`; `Item.untabled` (`"untabled": true` in JSON); `stable_ids(items, previous)` (previous = the `--proposals` file itself).
  - **Untabled rule as built (drift from the task text):** besides table rows, bold blocks (also multi-line), headings, citation and nav lines, a plain line is not Pāli when it is above the page's first `***` rule (title block), is a one-word `[tag]` (`[Trad]`), or holds two or more common English words (`ENGLISH_WORDS`; catches the plain English lines of pages 19, 39–41, 44, 57, 72). Identical untabled sentences are one finding; the fix applies to every copy (per-40:217 covers 234/251/269).
  - **Real run (counts):** PAGE-PALI 98 (was 94) · SBS-PALI 720 (693) · WRONG-CHANT 15 (12) · NAME 28 · PAGE-CITE 14 · SBS-CITE 306. Proposals: 1125 items (was 1091): PAGE-PALI RULE 29 / JUDGE 69, SBS-PALI RULE 427 / JUDGE 293, WRONG-CHANT JUDGE 15, NAME 22 / 6, PAGE-CITE 4 / 7, SBS-CITE 171 / 82.
  - **Untabled items (14, no English line):** per-24:393, 410, 428, 458, 462 (JUDGE: the `kammabhavo`/`upapattibhavo` lines are not in the epub); per-26:8 (`bhoganagare`, JUDGE; approved drop 4.4 item 6); per-39:139 (JUDGE); per-40:217 (RULE `yaṃ pan'` → `Yam’pan’`), 222 (JUDGE), 330, 334 (RULE `kiñci`→`kāci`), 338, 342 (JUDGE); per-54:138 (RULE). Chant 75 page: one finding (per `pubbakicca-analysis.md:218`, the season template line, JUDGE); no English line. Chant 75 SBS 29 items (23 JUDGE, 6 RULE), chant 77 SBS 3 (E1139–E1141 = the 4.5 preview's 15145, 60302, 60305).
  - **Ids:** all 1091 old items kept their ids (checked against a copy of the JSON); a second `--proposals` run gives identical ids. New: E1092–E1141 (50 items): PAGE-PALI E1092–E1106 (14 untabled + the chant 75 season line), WRONG-CHANT E1107–E1109, SBS-PALI E1110–E1141 (chant 75 ×29, chant 77 ×3 = E1139–E1141). 16 old ids vanished: E0085–E0088, E0090–E0096 (page agrees with the second source; E0089 and E0097, the two title lines, stay as `leave`), E0798, E0799 (as expected), and **E0155, E0158, E0165** (not expected): these chant 10 SBS examples `uddiṭṭhaṃ kho tena bhagavatā …` were SBS-PALI `leave` and are now found in chant 77's second-source text, so they are WRONG-CHANT items E1107–E1109 (JUDGE, no decision yet).
  - **`epub-recommend.py`:** decisions for the 16 vanished ids deleted; it now exits 1 with 40 `no decision` lines and nothing else wrong: PAGE-PALI 11 (ch24 ×5, ch26, ch39, ch40 ×3, ch75), SBS-PALI 26 (ch75 ×23, ch77 ×3), WRONG-CHANT 3 (ch10). These are 4.8's input; exit 0 follows 4.8, not 4.7.
- [x] 4.8 (Pro) Judge the new JUDGE items: untabled `PAGE-PALI` (owner rules as in 4.1–4.4; per-26:8–11 is already approved as a drop, 4.4 item 6), chant 76/77 (recommendations approved in 4.5: encode them), and chant 75 (new; the 3 chant 10 WRONG-CHANT items E1107–E1109 `uddiṭṭhaṃ kho tena …` replace the old `leave` decisions of E0155/E0158/E0165 (recommend: leave again, the sentence is chant 10's frame and also in the Ovāda text); expected groups: sandhi-hyphen → leave; season counts and `paṇṇaraso/cātuddaso/sāmaggo` are template values that vary by day → recommend leave; real letter fixes → edit). Owner approves.
  Encoded 2026-11-27 (Opus) in `epub-recommend.py` (section "new items of 4.7"); the script exits 0. 1125 items, all with a verdict (apply 635 · edit 261 · leave 229). Integrity check over every final edit: each page `old` is on its line, each DB `old` equals the current value, no line or field is edited by two items, and no assimilated nasal is followed by a space. **Owner approved 2026-11-28, including the `pubbakicca-concord` edits.**
  - **leave:** E1092–E1096 (lines inside per-24:378–465, which E0026–E0028 delete); E1100 (E0052 already makes the same edit on 222/239/256/274); E1106 and SBS E1122, E1124, E1128, E1133 (Pubbakicca template values: season, day, counts; group `pubbakicca-template`); E1107–E1109 (chant 10 frame, also in the Ovāda text); SBS sandhi-hyphen E1110–E1112, E1114, E1115, E1120, E1121, E1130–E1132, E1139.
  - **edit:** E1097 per-26:8–11 dropped (owner-approved 4.4 item 6, −4 lines). E1098 per-39:139–141 `dasasahassī`, `oḷāro`, `atikkamm’eva`, `devānubhāvaṃ` (no `ti`), `imaṃ` dropped, `aññākoṇḍañño`. E1103 per-40:338 `ye keci … ajjhattā … ye dūre … sabbe saṅkhārā`. E1104 per-40:342 `yaṅ'kiñci`. SBS E1119 `vikālabhojana-<b>ādi</b>` (headword ādi 3), E1134 `utūn'īdha … vasena`, E1137 `utūni-<b>idha</b>`, E1140/E1141 as approved in 4.5.
  - **Departs from the handoff default (owner to confirm):** E1113, E1116, E1117, E1123, E1135, E1136 (group `pubbakicca-concord`): SBS `eko uposathā atikkantā, cha uposathā` has no concord (singular `eko`, plural verb phrase); recommended edit to the epub's `dve … pañca` (also adds up to 8). The season word, which is some rows' headword, stays.
  - **Audit:** E1103 closes **L1662**, which proposes the same reading but cites line 337 (the 2.3 cross-check looked for 338) → `audit_remove`. E1098 changes text quoted by **L1659** → requote tag. New script field `audit_add`: extra audit tags for items that had no edits during 2.3; they are marked `"added": true` and replaced on every re-run.

## Phase 5 — Apply and audit update — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): scripted writes resume after the Pro session of 4.8

- [x] 5.1 `scripts/epub_apply.py` (one-time) and `tests/test_epub_apply.py`
  Done 2026-11-28 (Fast): 13 tests pass; ruff check/format clean, pyright 0 errors, pyrefly 0 diagnostics. **Drift (as built):** (1) DB writes are not 1314 `sbs_sync.py set` calls: the touched rows are copied, every edit and headword op is simulated on the copies with its old-value check (`plan_db`), and the changed rows are written in one transaction (`write_db`) — same values, one commit; moves/clears/adds replicate `sbs_sync` (blank row for a missing target, `sbs_index` NULL), and a cross-group move (`sbs_1` → `sbs_2`) is done natively because `sbs_sync.py move` is one group only. (2) **Everything is validated before the first write** (DB, index, every page, audit), not stop-at-first-write; any problem prints all and exits 1 with nothing written. (3) Audit rows are located by ID (chant rows) or by their `row` text / `audit_line` (`L<n>`; for ids with no tag, line n must be a Fresh-look row of the item's page); deleted line numbers in a Fresh-look list are dropped and reported, a row whose only line was deleted stays and is reported (`stale`). (4) `sbs_index.csv` has CRLF and CSV quoting (row 68): `split_raw`/`quote_like` keep both. (5) Backup also writes `…-created.json` (ids of sbs rows the apply creates: they have no row to restore; delete them to undo). (6) `manual` flags on E0050/E0076 are ignored (their `final_edits` are applied).
  Real-data dry run: 1314 db edits, 39 headword ops (1198 rows changed, 9 created), 11 index edits, 271 page edits in 38 files (per-16 −1, per-18 −7, per-24 −78, per-26 −16, per-27 −13, per-40 −1, per-70 +1), audit rows removed 27, requoted 1, line references shifted 87, 3 stale notes (below), no errors.
  - A one-sentence purpose header. It reads the approved JSON and refuses to start if a JUDGE item has no verdict.
  - Backup: every touched `sbs` row (`sqlite3 -json`) to `kamma/edits/backups/2026-11-27-epub-sync.json`, plus a copy of `sbs_index.csv` there.
  - Applies in this order:
    1. DB `set` commands with `--apply`;
    2. `sbs_index.csv` rows;
    3. `docs/` edits (exact old-string replacement);
    4. the audit file.
  - Before each write, it checks that the old value is still present and stops at the first mismatch.
  - It checks each edited file's line count against the expected change, and shifts the audit's line references to that page below each changed line by the same amount (owner 2026-11-27).
  - Default is a dry run; `--apply` writes.
  - Audit update:
    - remove the `closes-audit` rows, and the `conflicts-audit` rows with verdict "apply epub";
    - remove the rows named in each applied item's `audit_remove` (chant-table rows by ID, `L<n>` rows by their text, since removals shift audit lines);
    - in `requote-audit` rows, replace the old quoted text inside that row's cells only;
    - suggestion counts are left alone.
  - Tests, on a tiny DB, index, page and audit in `tmp_path`:
    - a stale old value stops the run before any write;
    - a dry run writes nothing;
    - the backup restores with `sbs_sync.py restore`;
    - a line deletion shifts the audit's later line references to that page, and no others;
    - audit rows are removed and requoted.
  → verify: `uv run pytest tests/test_epub_apply.py -v` passes, and the four lint/type tools are clean on both files.

- [x] 5.2 Apply to real data
  Done 2026-11-28 (Fast). Baselines taken **before** the apply (in `temp/`): `epub_pre_verify_key.txt` (exit 0), `epub_pre_verify_dpd.txt` + `epub_pre_key_dpd.tsv` (IMPOSSIBLE 72 · AMBIGUOUS 3136 · NOT-FOUND 32 · ROOT-MISMATCH 0 · EXAMPLE-CONFLICT 113 · CONFIRMED 1378 · SKIPPED 2206), `epub_pre_sbs_check.txt` (740 issues; per PALI 170, POS 214, ORPHAN 200, NO-SBS 119, META 37). Dry run (no errors) then `uv run python scripts/epub_apply.py kamma/audit/scratch/epub-proposals.json --apply` (output `temp/epub_apply_run.txt`):
  - `db: 1198 rows written` (= 1189 existing rows + 9 created; 1314 db edits + 39 headword ops simulated first); backups in `kamma/edits/backups/` (gitignored): `2026-11-27-epub-sync.json` (1189 rows), `…-sbs_index.csv`, `…-created.json` (`[…9 ids]`, delete these to undo).
  - Pages: 271 edits in 38 files, net −115 lines (per-16 −1, 18 −7, 24 −78, 26 −16, 27 −13, 40 −1, 70 +1); `git diff --stat docs`: 38 files, 156 insertions, 271 deletions. Index: 11 edits written (CRLF and row 68's CSV quoting kept).
  - Audit: 27 rows removed, 1 requoted (L1659), 87 rows with shifted line references.
  Check script `temp/epub_verify_apply.py` (scratch): touched ids 1198 = backed up 1189 + created 9 (none missing); DB edits matching 1279, mismatch 0, 35 on ids that a headword op then moved/cleared/changed; page edits 271, new text missing 0; index 11 of 11 present; audit: `grep -c` gives 0 for 03-09, 05-09, 18-03, 24-07, 39-01 and the L-rows' text is gone (L1370, L1449, L1450, L1500, L1564, L1571, L1662 had no stored row text; their removal is visible in `git diff` of the audit: per-24:432–433/442, per-26:38/44 rows); L1659 now has `dasasahassīlokadhātu` (old absent).
  **Stale audit references (not fixed, reported by the apply):** audit line 1551 (per-24 list, 404 and 406 were in the deleted block; dropped from the list), line 1652 (per-24 list, 412 and 460 dropped). Pre-existing, unrelated: row 53-56 points at per-53:304 but the page has 302 lines.
  Not rewritten: the epub-proposals JSON still says `manual` on E0050/E0076 (ignored by the apply).
  - Run `uv run python scripts/epub_apply.py kamma/audit/scratch/epub-proposals.json` as a dry run, then with `--apply`.
  → verify:
    - the backup holds every touched id;
    - the written count equals the approved count;
    - the removed audit IDs are absent (`grep -c` gives 0 each);
    - the requoted rows contain the new text.
    Paste the outputs here.

## Phase 6 — Re-check and docs — *Fast*

- [x] 6.1 Re-check (closed 2026-11-28 by 7.5: all five conditions hold after round 2; the "Open" list below is what round 2 fixed)
  **Run 2026-11-28 (Fast), after the 5.2 apply. Result: 4 of 5 conditions hold; the first does NOT, see "Open" below. Outputs are in `temp/epub_post_*.txt`, `temp/epub_recheck*.{json,md,txt}`, `temp/epub_compare.txt`, `temp/epub_mkdocs.txt`.**
  - `sbs_check.py` per: **PALI 93** (was 170 before 5.2; ≤ 170 ✓). All per kinds: META 34 · NO-SBS 103 · ORPHAN 148 · PALI 93 · POS 226; 604 issues (was 740: META 37, NO-SBS 119, ORPHAN 200, PALI 170, POS 214). POS is +12.
  - `verify_key.py --folder per`: exit 0 ✓. `--dpd`: exit 0; IMPOSSIBLE 72 · AMBIGUOUS 3119 · NOT-FOUND 34 · ROOT-MISMATCH 0 · EXAMPLE-CONFLICT 112 · CONFIRMED 1360 · SKIPPED 2177 (before: 72 / 3136 / 32 / 0 / 113 / 1378 / 2206). Row-level diff of the two reports (`temp/epub_pre_key_dpd.tsv` vs `epub_post_key_dpd.tsv`): 24 new rows, 40 gone. New in the gating buckets (advisory, all from owner-approved spellings): `ūpakaḍḍhati` (per-15, epub spelling, DPD has `upakaḍḍhati`) NOT-FOUND; `yime` (per-36) NOT-FOUND; `āvaraṇīyehi` (per-19) EXAMPLE-CONFLICT; `inā` nt.ins.sg (per-70, the E0076 split row) IMPOSSIBLE; plus 20 AMBIGUOUS.
  - `compare_pali_sources.py --commit HEAD --dir …/sbs-per-analysis`: exit 0; 36 files with word-set differences, all among the 38 edited files (the other 2 of the 38 differ in line counts only) ✓. The differences are the approved replacements and deletions (per-24's 78 lines, per-26/27/18 drops); I did not read each of the 379 lines.
  - `uv run mkdocs build`: exit 0 (8.6 s) ✓.
  - **Open (condition 1, `epub_check.py` shows only `leave` items):** a re-run into `temp/epub_recheck.json` (not the source-of-truth JSON) gives PAGE-PALI 21 · SBS-PALI 197 · WRONG-CHANT 15 · NAME 1 · PAGE-CITE 12 · SBS-CITE 122 findings (baseline was 98 · 720 · 15 · 28 · 14 · 306), i.e. 302 proposal items. Classified by comparing each with the original items: (a) 183 SBS items sit on rows whose original verdict was `leave`; the rest of the SBS-PALI/page residuals are hyphen sandhi that the approved edits kept (SBS convention) or words the epub adds that SBS lacks. (b) **11 SBS rows `paṭighasaññā`** (13354, 19773, 32936, 36176, 36697, 36698, 44411, 48877, 74631, 75743, 80227) now differ from the epub's `paṭīgha`: the owner's typo ruling, expected. (c) **Unexpected, newly surfaced because the text now matches the epub so the checker finds the passage and compares citations:** PAGE-CITE E0237 per-48:5 `AN 3.156` → `AN 3.155` (RULE, corpus 0.98 vs 0.00); SBS-CITE RULE 9: 26682 and 34955 `SN45.8`→`DN22`, 45131 `AN8.63`→`AN8.53`, 54046 ex. 2 `MN39`→`MN2`, 63461 63985 64278 64311 64324 `AN3.156`→`AN3.155` (chant 63; per-63 now says AN 3.155); SBS-CITE JUDGE ~22 (`Trad`→`MJG` etc. ×9, `Thai` ×2, `DN16.14`→`Dhp 183-185`, 42063 several-citations); WRONG-CHANT E0007 (per-39:41, now in chant 40's epub text). (d) Residuals of approved edits: E0430 fixed 7418 `abyābajjha`→`abyāpajjha` but not the epub's `…paramatāyā'ti` ending (7413 got `paramatāyāti`); E0003 per-25:58 `ye ca kho` (epub drops `ca`; a table row blocks the deletion, approved leave).
  **These items need an owner decision before this task can pass; not applied, nothing weakened.** Options: (1) a second round (Pro verdicts → owner gate → `epub_apply.py` again on a new JSON) for group (c) and 7418; (2) accept them as known and hand them to handoff 5. Recommend (1) for the RULE citation items (10 of them are plain `epub-verified` corrections) and leave the JUDGE ones.
  - (original text) `uv run python scripts/epub_check.py` shows only `leave` items.
  - `uv run python scripts/sbs_check.py docs/6-pali-class/sbs-per-analysis`: per PALI is ≤ 170.
  - `uv run python scripts/verify_key.py --folder per` exits 0, and `--dpd` shows no new findings against a run taken before 5.2.
  - `uv run python scripts/compare_pali_sources.py --commit HEAD --dir docs/6-pali-class/sbs-per-analysis` shows only the approved changes.
  - `uv run mkdocs build` succeeds.
  → verify: the outputs are pasted here, and every condition holds.

- [x] 6.2 Docs
  Done 2026-11-28 (Fast): `README.md` registry entry for `epub_check.py` (line 83; `epub_apply.py` is one-time and gets no entry, it moves to `scripts/archive/` at finalize); `kamma/tech.md` "Epub Check" bullet (line 41); `kamma/draft/5-sbs-sync-preexisting.md` Inputs has fresh counts: per PALI 93 · POS 226 · ORPHAN 148 · NO-SBS 103 · META 34 = 604 (was 740); sutta unchanged 494. These per numbers move again if the owner approves a second round for the 6.1 open items. `grep -n epub_check README.md kamma/tech.md` shows both. Smoke gate (targeted paths only): `uv run pytest tests/test_epub_check.py tests/test_epub_apply.py` → 62 passed (49 + 13); ruff clean on all four files.
  - `README.md` script registry: `epub_check.py` and its usage.
  - `kamma/tech.md` → Content Improvement: one bullet for `epub_check.py` (the epub as source of truth, the kinds, the corpus used only for page ≠ epub citations).
  - `kamma/draft/5-sbs-sync-preexisting.md` → Inputs: replace the baseline with fresh `sbs_check.py` per and sutta counts, noting that the epub alignment came first.
  → verify: `grep -n epub_check README.md kamma/tech.md` shows both entries, and handoff 5's table carries the 6.1 numbers.

## Phase 7 — Round 2: citations and residuals surfaced by round 1 — *Pro, then Fast*

Added 2026-11-28 (owner: "another round of Pro session for verdicts, and approval in a new session"). Input: the 6.1 "Open" list. Round-1 backups: `temp/epub-proposals-round1.json` (the JSON as applied), `temp/epub-recommend-round1.py`; the post-apply re-check proposals are `temp/epub_recheck.json` (ids there are NOT the working ids). `epub_apply.py` refuses to overwrite `kamma/edits/backups/2026-11-27-epub-sync*`: pass `--backup-dir kamma/edits/backups/round2`.

⚠️ MODEL SWITCH REQUIRED (Pro tier): verdicts and owner gate, then Fast for the apply

- [x] 7.1 (Pro) Build the round-2 item list. Regenerate proposals into `temp/epub-proposals-round2.json` (`uv run python scripts/epub_check.py --proposals temp/epub-proposals-round2.json`). Keep only items that are NOT round-1 `leave` items and not expected residuals (`paṭighasaññā` ×11, hyphen sandhi, `sankha-`, `Thai` leaders): the 6.1 group (c) citations (PAGE-CITE per-48:5; SBS-CITE RULE ×9; SBS-CITE JUDGE ≈22; WRONG-CHANT per-39:41) and row 7418 (E0430 residual `…paramatāyā'ti`). Do not touch round-1 decisions.
  → verify: a count of the round-2 list by kind/class, pasted here.
  Done 2026-11-28 (Opus). Baseline: `uv run pytest tests/test_epub_check.py tests/test_epub_apply.py` 62 passed. Regenerated: 302 items (PAGE-PALI 1 RULE / 20 JUDGE, SBS-PALI 38 / 159, WRONG-CHANT 0 / 15, NAME 0 / 1, PAGE-CITE 1 / 6, SBS-CITE 9 / 52; output `temp/epub_r2_run.txt`). Round-2 ids are fresh (new path), so each item was matched to round 1 by the `stable_ids` key (kind, chant, location, old): 223 are round-1 `leave` items, 79 are not. Of the 79, 48 are expected residuals and 31 form the round-2 list:

  | Kind | Class | Count |
  | --- | --- | --- |
  | PAGE-CITE | RULE | 1 |
  | SBS-CITE | RULE | 9 |
  | SBS-CITE | JUDGE | 12 |
  | SBS-PALI | RULE | 8 |
  | WRONG-CHANT | JUDGE | 1 |

  **Drift from the 6.1 list:** (1) the `…paramatāyā'ti` residual sits on 3 rows, not only 7418: round-1 E0430/E0446/E0454 edited 7418, 42973 and 70415 alike (7413, via E0429, already reads `paramatāyāti`); all 3 are in. (2) 5 chant-55 rows (9467 9569 15234 30768 53212) still read `mānasaṃ bhāvaye` against the epub's `Mānasam’bhāvaye`. This is a letter difference (ṃ/m), not hyphen sandhi; 6.1 had filed it as a residual. They are in. (3) SBS-CITE JUDGE is 12, not ≈22: the rest match round-1 `leave` items. Expected residuals (48, all `leave`, reason per item in the JSON): `paṭigha` typo ruling 11 (10 SBS items, 11 rows, + page per-55:191); SBS sandhi with restored vowel 30 (incl. 70516 `vevaṇṇiyoamhi`, 34665 `…dhammakkhandhaānubhāvena`, kept by round-1 edits on those rows); E0003 (round-1 approved leave, line moved); abridged/epub-adds-words 3 (19998, 63862 `bhante`, 51427 `paribhuñjāma`, all kept by round-1 edits); chant 75 season formula 3.
- [x] 7.2 (Pro) A decision per item (apply / edit / leave + `final_edits`, group, reason), by the owner rules (citations: the corpus verdict wins; epub wins for Pāli). Put them in a new script `kamma/audit/scratch/epub-recommend-r2.py` (gitignored) that writes `verdict`/`final_edits` into the round-2 JSON, in the same item shape as round 1 so `epub_apply.py` reads it unchanged. Do not edit `epub-recommend.py` or the working `epub-proposals.json` (round-1 record; it describes data already applied).
  → verify: every item has a verdict; every DB `old` equals the current DB value and every page `old` is on its line (use `epub_apply.py` dry run).
  Done 2026-11-28 (Opus). `uv run python kamma/audit/scratch/epub-recommend-r2.py` (idempotent; fails loudly on an unknown id, a missing decision, or a decision on a round-1 `leave` item). **Drift:** every one of the 302 items gets a verdict, so the apply reads the JSON unchanged. Out-of-list items are `leave` with `group` `round1-leave` (223) or `expected` (48) and `round2: false`; the 31 listed items carry `round2: true`. The owner-gate view is `temp/epub-round2-gate.md`, grouped with reasons. Verdicts for the 31: apply 18 · edit 10 · leave 3.
  - **page-cite** E0237 apply: per-48:5 `AN 3.156` → `AN 3.155` (corpus 0.98 vs 0.00; same link as round-1 E0834, `check_sutta_links.py` on per-63: ok).
  - **sbs-cite** apply 9 (RULE, page = epub): 26682 34955 `SN45.8`→`DN22`; 45131 `AN8.63`→`AN8.53` (feminine example, AN 8.53); 54046 ex. 2 `MN39`→`MN2`; 63461 63985 64278 64311 64324 `AN3.156`→`AN3.155`. Edit 2 (JUDGE, several epub citations → one token): 57101 `DN16.14`→`DHP183` (corpus: `sabbapāpassa akaraṇaṃ` is in dhp179-196 and dn14, not DN 16); 42063 `AN3.156`→`AN3.155` (`padakkhiṇaṃ kāyakammaṃ` is only in an3.155).
  - **sbs-cite-mjg** apply 8: chant 64 `Trad`→`MJG` (the epub's label; round 1 applied the same to chant 42).
  - **ti-ending** edit 3: 7418 `<b>abyāpajjhaparamatāyā</b>'ti`, 42973 `abyāpajjha<b>paramatāyā</b>'ti`, 70415 `abyāpajjhaparamatāyā'ti` (owner `'ti` rule; the RULE edit would have put `āti` inside the bold).
  - **nasal-apostrophe** edit 5: `mānasaṃ bhāvaye` → `mānasam'bhāvaye` (owner rule: assimilated ṃ joins with `'`; the RULE edit kept a space).
  - **leave** 3: E0007 per-39:41 (epub chant 39 typo `bhikkhu`, so the line falls to chant 40; page = SN 56.11); E0266 E0267 chant-21 leaders stay `Thai` (round-1 leader rule).
  Dry run `uv run python scripts/epub_apply.py temp/epub-proposals-round2.json --backup-dir kamma/edits/backups/round2`: db edits 27, rows changed 27, created 0; page edits 1 in 1 file; audit 0 removed / 0 requoted / 0 shifted; no stale value; nothing written (no backup folder created).
  NOTICED — NOT TOUCHING: 7413 reads `paramatāyāti` (no apostrophe) while its 3 siblings will read `paramatāyā'ti`; letters agree, so the checker does not flag it. The owner may add the apostrophe at the gate.
⚠️ MODEL SWITCH REQUIRED (Fast tier): owner gate and apply

- [x] 7.3 (done in the Pro session) Owner gate: present the list grouped; record the dated approval here.
  **APPROVED by the owner 2026-11-28** ("yes to both - add the ti places and record approval"): the whole round-2 list as in `temp/epub-round2-gate.md`, i.e. 34 items, apply 18 · edit 13 · leave 3, including the owner items OWN1–OWN3 below. Final dry run: db edits 34 (rows changed 34, created 0); page edits 15 in 9 files (per-17, 31, 53, 55 each −1 line); audit 1 row removed (17-20), 2 line references shifted; nothing written.
  Owner verdict already given (2026-11-28, Pro session): "it should be paramatāyā'ti everywhere". `epub-recommend-r2.py` now adds a synthetic owner item `OWN1` (rebuilt from the live DB on each run) that ends the other 7 chant-31 rows the same way: 7413 (`paramatāyāti`), and 24950 24959 24961 43235 ex. 1, 39375 50322 ex. 2 (`paramatāyā`, no `ti`). That makes all 10 SBS rows end `paramatāyā'ti`. Round 2 is now 32 items (apply 18 · edit 11 · leave 3); dry run: db edits 34, rows changed 34, page edits 1, nothing written. Owner 2026-11-28: "ti should never be a separate word - it is always sandhi iti > ti and we should mark it with `'`" → owner item `OWN2`: per-31:101 `paramatāyā ti` → `paramatāyā'ti`, row 118 `| paramatāyā |` → `| paramatāyā'ti |`, row 119 `| ti | ind | | ” |` deleted (−1 line). Round 2 is now 33 items (apply 18 · edit 12 · leave 3); dry run: db edits 34, page edits 4 in 2 files, per-31 −1 line, audit 0 shifted, nothing written. Owner 2026-11-28 (yes) → owner item `OWN3`, the same rule on the other 8 places a page has a separate `ti` (each merged cell takes the word as its sentence writes it): text-only lines (no table) text per-21:203 `bojjhaṅgā ti`, per-24:627 `hotī ti:`, per-26:208 `mahāpadesā ti`, per-36:86 `vinābhāvo' ti`, per-36:146 `paccavekkhitabbā' ti`; table rows: per-17:89–90 `| ratto- |` → `| ratto'ti |` + delete the `ti` row, per-53:297–298 `| uttamaṃ |` → `| uttaman'ti |` (sentence `maṅgalam-uttaman'ti`) + delete, per-55:375–376 `| eti |` → `| etī'ti |` (verse `punar-etī'ti`) + delete. Audit row 17-20 (Grammar cell for the per-17 `ti` row) becomes moot → `audit_remove`. PRE-EXISTING — NOT CAUSED BY THIS THREAD: audit row 53-55 says line 298 but its word `sotthiṃ` is on per-53:292 (already so at HEAD; the same 6-line offset as row 53-56); the apply leaves it and prints a note.
- [x] 7.4 (Fast) `uv run python scripts/epub_apply.py temp/epub-proposals-round2.json --backup-dir kamma/edits/backups/round2` as a dry run, then `--apply`; check as in 5.2.
  Done 2026-11-28 (Fast/Sonnet). Baseline `pytest tests/test_epub_check.py tests/test_epub_apply.py` 62 passed. Dry run matched the handoff exactly (db 34 rows, page edits 15 in 9 files, per-17/31/53/55 −1 line each, audit 1 removed / 0 requoted / 2 shifted, the one expected note "audit line 823: 53-55: line 298 was deleted"). `--apply`: `db: 34 rows written`; backups `kamma/edits/backups/round2/2026-11-27-epub-sync.json` (34 rows) and `…-sbs_index.csv`; round-1 backups untouched. Check script `temp/epub_verify_apply_r2.py` (scratch, adapted from `temp/epub_verify_apply.py`): touched 34 = backed up 34, missing none; db edits matching 34, mismatch 0; page edits 15, new text missing 0 (deleted rows not checked by that script; `git diff --stat` shows the four −1-line pages); audit row 17-20 absent (`grep -c` 0). Spot checks: 8 SBS rows carry `paramatāyā'ti`, 0 rows keep `paramatāyā`/`paramatāyāti`; per-48:5 now links `AN 3.155`. Index: no edits (0).
- [x] 7.5 (Fast) Redo 6.1 (`epub_check.py` into a `temp/` path; only `leave`/expected items remain), refresh handoff 5's counts, then mark 6.1 `[x]`.
  Done 2026-11-28 (Fast/Sonnet), after the 7.4 apply. Outputs in `temp/epub_r2_*.txt`, `temp/epub-proposals-round2-recheck.{json,md}`.
  - `epub_check.py --proposals temp/epub-proposals-round2-recheck.json`: exit 0; **274 items** (PAGE-PALI 1 RULE / 20 JUDGE, SBS-PALI 30 / 159, WRONG-CHANT 15, NAME 1, PAGE-CITE 6, SBS-CITE 42) = 223 round-1 `leave` + 48 `expected` + 3 round-2 `leave` (E0007, E0266, E0267). Each re-check item matched by (kind, chant, location, old) to a `leave` item of `temp/epub-proposals-round2.json`: 223 round1-leave, 48 expected, 2 leader-thai, 1 wrong-chant; 0 unmatched, 0 non-`leave`. (The 30 SBS-PALI RULE are the expected sandhi/`paṭigha` residuals, all `leave`.) The 5 PAGE-CITE and 61 SBS-CITE same-sutta items are kept without an item, as before.
  - `sbs_check.py` per: exit 0; **PALI 90 · POS 226 · ORPHAN 148 · NO-SBS 103 · META 30 (chapter 2, title 2, citation 26) = 597** (6.1 run: 93 / 226 / 148 / 103 / 34 = 604; baseline 740). PALI ≤ 170 ✓.
  - `verify_key.py --folder per`: exit 0 ✓. `--dpd`: exit 0; IMPOSSIBLE 72 · AMBIGUOUS 3118 · NOT-FOUND 33 · ROOT-MISMATCH 0 · EXAMPLE-CONFLICT 112 · CONFIRMED 1359 · SKIPPED 2176 (6.1 run: 72 / 3119 / 34 / 0 / 112 / 1360 / 2177). Row diff vs `temp/epub_post_key_dpd.tsv`: 2 new, 4 gone; the 2 new are per-17 `muni` and `ācikkhate` shifted up one line (same word, same bucket), the gone are those two at the old lines plus the merged per-31 `paramatāyā` and per-53 `uttamaṃ` table rows. No new gating finding.
  - `compare_pali_sources.py --commit HEAD --dir …/sbs-per-analysis`: exit 0; "36 files with data loss" (same as 6.1; 379 → 387 output lines from round 2's edits); every file named is among the 39 modified pages of `git diff --name-only -- docs`. I did not read each line.
  - `uv run mkdocs build`: exit 0 (8.6 s) ✓.
  - Handoff 5 (`kamma/draft/5-sbs-sync-preexisting.md`) Inputs: per row now 90 / 226 / 148 / 103 / 30 = 597 with a note; sutta row not re-run (no sutta page touched).
  - Smoke gate (targeted, never bare pytest): `uv run pytest tests/test_epub_check.py tests/test_epub_apply.py -q` → 62 passed (run before the apply; no code changed since).

## Phase 8 — Report the epub typos upstream — *Pro*

Added 2026-11-28 (owner: "since we analyzed all Pāli text in the epub, we are in a good position to report the typos … with all reasoning why we are sure it is a typo and not just a variant"). Repos (checked 2026-11-28 with `gh repo view`: public, issues enabled): main epub → https://github.com/sasanarakkha/pali-english-recitations; `Nanatusita_Bhikkhupatimokkha.epub` → https://github.com/sasanarakkha/nanatusita-patimokkha. Pāli text only. Nothing is posted before the owner approves the final text (8.2).

⚠️ MODEL SWITCH REQUIRED (Pro tier): deciding typo vs variant is linguistic judgement

- [x] 8.1 (Pro) Build the typo list in `temp/epub-typos.md` (one table per epub).
  - **Candidates:** every round-1 and round-2 Pāli item (`temp/epub-proposals-round1.json`, `temp/epub-proposals-round2.json`) where the final verdict keeps a reading that differs from the epub's letters, plus every reason or owner verdict that calls an epub reading a typo (`TYPOS` and the comments in `temp/epub-recommend-round1.py`; known so far: chant 24 `domanss’upāyāsā`, chant 39 `pañca-vaggiyā bhikkhu`, `paṭīgha`, `sankha-`). **Not a typo:** chant 39 `oḷāro` (owner ruling E0518 at 4.1: follow the epub; DPD `oḷāra`). An epub reading the owner chose to follow is never reported; check `owner(...)` verdicts in `temp/epub-recommend-round1.py` before listing a candidate.
  - **A candidate is a typo only when all of these hold**; otherwise it is a variant and is left out (list the left-out ones with the reason, for the owner):
    1. the epub form is not in the Pāli corpus (`sc_bilara_data/root/pli/ms/`) at the cited passage, and the corrected form is;
    2. the epub form is not a DPD headword or inflection (`uv run python kamma/edits/scripts/dpd_lookup.py <word>`), or its grammar does not fit (e.g. singular for plural);
    3. where the same word occurs elsewhere in the same epub, the epub itself spells it the corrected way (internal consistency);
    4. it is not a known orthographic or edition variant (Thai/Sri Lankan/Burmese spelling, sandhi choice, ṃ/ṁ, hyphenation, `ī`/`i` metrical lengthening in verse).
  - **Each row:** chant (number and name), epub file and the paragraph text around the word, epub reading, corrected reading, evidence for each of the four tests (corpus segment id, DPD result, other epub occurrences), confidence 1–10.
  - Where possible, the location in the repo's own source: clone it read-only into `temp/` and give the file and line.
  → verify: every candidate is either in the typo table with all four tests filled, or in the left-out list with a reason.
  Done 2026-11-28 (Opus). `temp/epub-typos.md` (probe script `temp/epub_typos_probe.py`; repo clone `temp/pali-english-recitations` at `0dd9ace`). Baseline: `pytest tests/test_epub_check.py tests/test_epub_apply.py` 62 passed. **3 typos, all in the main epub:** ch24 `domanss’upāyāsā` (only in the epub xhtml; the TeX is right), ch39 `pañca-vaggiyā bhikkhu`, ch19 `sankhalikhitaṁ`. Each row has all four tests filled in. **Nanatusita epub: no typo, so no issue.** Left out, with reasons: ch55 `paṭīgha` (fails test 4: the Dhammayut *Chanting Guide* writes `paṭīgha-saññā`, a Thai chanting spelling; the owner's ruling to keep `paṭigha` in SBS and the pages is unchanged), `oḷāro` (owner), ch25 `Ye kho` (chant drops AN 8.53's negative half, so it drops `ca` on purpose), ch41 `ādittaṃ` order (written the same way 6 times), ch28 words the epub adds, plus duplicates and conventions. **Drift:** DPD does have `sankhalikhita` (58150), but only as an unfinished DPS stub (origin `dps`, no meaning, no example); the full entry is `saṅkhalikhita` (56743). The earlier note "DPD has no sankha" was imprecise.
- [x] 8.2 (Pro) Draft one issue per repo (only for a repo with at least one typo) in `temp/epub-typos-issue-<repo>.md`. The body starts with "In case there ever be second edition..." and gives the table with the reasoning. Show the owner the list and both drafts; record the dated approval (and any edits) here.
  → verify: the owner's approval of the final text is recorded.
  Drafted 2026-11-28: `temp/epub-typos-issue-pali-english-recitations.md` (one issue; the second repo has no typo). Proposed title: "Pāli typos for a second edition (3)".
  **APPROVED by the owner 2026-11-28** ("approved, post it with that title"): text and title unchanged.
- [x] 8.3 (Pro or Fast) Post the approved drafts: `gh issue create -R sasanarakkha/<repo> --title "<approved title>" --body-file temp/epub-typos-issue-<repo>.md`. Record the issue URLs here and in the handoff.
  → verify: `gh issue view <url>` shows the posted body.
  Done 2026-11-28: https://github.com/sasanarakkha/pali-english-recitations/issues/32 (OPEN). `gh issue view 32 --json body` diffed against the draft: identical except for the trailing newline. No issue for `nanatusita-patimokkha` (no typo).
