# Plan: one-time SBS sync for chants and suttas

Spec: `kamma/threads/20261128_sbs_sync_preexisting/spec.md`. Source handoff: `kamma/draft/5-sbs-sync-preexisting.md`.

## Architecture Decisions

- **One one-off script**, `scripts/sbs_sync_preexisting.py`, with the subcommands `gather`, `render`, `apply [--apply]` and `final`. It moves to `scripts/archive/` at finalize (project rule; precedent `epub_apply.py`).
- **Imports, no copies.**
  - `from kamma.edits.scripts import sbs_sync`: `main`, `connect`, `cols_of`, `GROUPS`, `INT_COLS`, `ex_col`.
  - `from scripts.sbs_check import check_per, check_sutta, db_sources_without_page, load_index, page_files`.
  - No parsing of checker text output, no second pairing, no `sys.path` hacks.
- **Local logic, adapted from the courses script** (header note): the RULE tests, the POS "no conflict" list, the audit excerpt matcher, the epub-precedent lookup, render, backup and the leftover sweep. Not shared, because the script is archived after one run.
- **JSON is the source of truth.** Pro edits only the JSON, then re-renders. Commands are stored as `sbs_sync` argv lists and run through `sbs_sync.main(argv)`, so apply runs exactly what was approved.
- **Backup is in the script** (`sbs_sync` has no `backup`). It uses the list-of-dicts form that `sbs_sync.py restore` reads, and refuses to overwrite.
- **No shared-code change.** `pos_ok`, `norm` and `compare` stay as they are, and `sbs_index.csv` is never written.
- The tests (`tests/test_sbs_sync_preexisting.py`, gitignored, local) cover only the risky logic: the RULE branches, the audit matching and the backup guard.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Gather | Fast | script, tests, evidence collection |
| 2 Decide | Pro | linguistic verdicts on JUDGE records only |
| 3 Owner approval | Fast | owner reviews; the agent records the answers |
| 4 Apply | Fast | backup, DB writes, page and audit edits, verification |

## Phase 1 — Gather — *Fast*

- [x] 1.1 Write `scripts/sbs_sync_preexisting.py gather`. Start it with a one-sentence purpose docstring plus the line `Adapted from ../../dpd-pali-courses/kamma/audit/scratch/sbs_preexisting.py (one-time; not kept in sync)`. Output goes through `from tools.printer import printer as pr`.
  - Run `check_per` over `page_files(docs/6-pali-class/sbs-per-analysis)` (with `load_index` on dpd-db's `shared_data/sbs_csvs/sbs_index.csv`) and `check_sutta` over `docs/6-pali-class/suttas`, plus `db_sources_without_page`.
  - Write one record per Issue to `kamma/audit/scratch/sbs-sync-study-proposals.json`, with the fields in spec Stage 1.
  - RULE `leave`:
    - (a) PALI where `letters(page) == letters(db)`. `letters` = NFC, lower case, `ṁ`→`ṃ`, tags removed, letters only.
    - (b) PALI whose (id, example column) has an epub-thread item with `verdict == "leave"` in `kamma/audit/scratch/epub-proposals.json` (`location` "`<id> <column>`") and the current DB value equals that item's `old`. Set `precedent` to the item id.
    - (c) POS where DPD ∈ {pp, ptp, prp} and the text has `adj`; or the text POS contains `sandhi`; or the text has `ind adv` and DPD has `adj`. Note the source of the list in a comment.
  - All other records are JUDGE. Set `dpd_example_flag` when the message has "DPD example = this sentence".
  - Audit links:
    - Parse every table row of `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md` and `kamma/audit/sutta-audit/sutta-audit.md` that has a Location.
    - Link a row to a record when the Location names the record's page (full file name, or the short `NN-…` / `NN-NN:` form) and one of its backtick excerpts (`\|` → `|`) occurs in the record's span: the sentence line through the end of its table.
    - Rows that name the page but whose excerpts match nowhere go in an `unmatched` list (reported, not linked).
    - A would-be RULE record with links becomes JUDGE.
  - Handoff-3 links: a record whose page and span hold a line from `kamma/audit/scratch/dpd-example-applied-for-sbs.json` gets that entry as evidence.
  - JUDGE evidence:
    - ORPHAN: the closest page sentence (`difflib` best ratio) and its line, plus `convention?` when one letters-only key, with `ṃ/ṅ/ñ/m` folded, contains the other;
    - POS: stdout of `uv run python kamma/edits/scripts/dpd_lookup.py <bold word> --sentence "<page sentence>"`.

  → verify: `uv run python scripts/sbs_sync_preexisting.py gather` prints the record counts per group and kind. They equal a fresh `sbs_check.py` run on both folders (2026-11-28: per PALI 90 / POS 226 / ORPHAN 148 / NO-SBS 103 / META 30; sutta 25 / 39 / 274 / 79 / 77). Quote both. Also print the RULE/JUDGE split per kind, the number of precedent hits, and the number of linked and unmatched audit rows.
- [x] 1.2 Write `tests/test_sbs_sync_preexisting.py`, one test per branch, each failing if its branch is removed:
  - PALI spacing-only → RULE;
  - one changed letter → JUDGE;
  - epub `leave` with the DB equal to `old` → RULE;
  - the same with the DB changed since → JUDGE;
  - pp/adj → RULE;
  - adj/noun → JUDGE;
  - a RULE record with an audit row whose excerpt is inside the span but whose Location line is stale → JUDGE;
  - an excerpt outside the span → not linked.

  → verify: `uv run pytest tests/test_sbs_sync_preexisting.py -v`, all pass.
- [x] 1.3 Add `render`: JSON → `kamma/audit/scratch/sbs-sync-study-proposals.md`.
  - At the top: RULE/JUDGE per group and kind.
  - Sections per group × kind: RULE in batch tables, then JUDGE.
  - Columns: #, location, ids, change (~~old~~ **new**), audit rows, verdict, reason, owner.

  → verify: the md row count (`grep -c '^| [0-9]'`) equals `jq length` of the JSON.
- [x] 1.4 Phase check: run `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright` and `uv run --with pyrefly pyrefly check --min-severity warn` on the script and the test, then the pytest from 1.2.
  → verify: 0 errors, 0 warnings, tests pass.

## Phase 2 — Decide — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): linguistic verdicts on the JUDGE records.

- [x] 2.1 For every JUDGE record, set `verdict`, a one-line `reason`, and `commands` or `text_edit` (`{file, line, old, new}`).
  - Done with the re-runnable scratch script `kamma/audit/scratch/sbs-sync-study-decide.py` (gitignored, like the epub thread's `epub-recommend.py`). It edits only the JSON, adds a `dry_run` field (the `sbs_sync.main` output of each command) and keeps RULE records as they are. Result: leave 854, gap 182, SBS→text 19, clear 3, move 1; 56 commands, 0 text edits, 0 `audit_note` (no synced record has an open audit row on its Pāli line).
  - Rules: spec Stage 2. The default is that the text is right. SBS's sandhi-hyphen spelling and the epub owner rulings stand; so does the owner DPD-example rule. Audit-linked records use one of the three choices. META that needs an `sbs_index.csv` edit → `leave` and the fix is listed. Stub rows are never `text→SBS`.
  - ORPHANs with `convention?` may be decided in batches, but each one is checked against its closest sentence.
  - Check every Pāli claim with `kamma/edits/scripts/dpd_lookup.py`.
  - Re-sync records also set `audit_note: {row, ids}` for Phase 4.
  - Do not touch RULE records. No `--apply`, no `docs/` edits.

  → verify: `jq '[.[] | select(.class=="JUDGE" and .verdict=="")] | length'` = 0; re-run `render`.
- [x] 2.2 Phase check:
  - every record whose verdict is not `leave`/`gap` has `commands` or `text_edit`;
  - every command passes a dry run through `sbs_sync.main` with no `!!` line;
  - no two records write the same (id, column) or the same page line.

  → verify: the three `jq`/script checks return 0, and the dry-run log has no `!!`.

- [x] 2.3 (Pro, owner round 5, 2026-11-28) **Every analysed sutta word has a discourses card** (spec Stage 3, round 5). Do this in the decide script (`owner_rulings()` + data dicts). Do not change the rulings already recorded.
  - Build the ID list: every `| <digits> |` table row under `docs/6-pali-class/suttas/`, giving id → (page, line, Pāli form, the block's Pāli sentence, the section's citation). 2,581 distinct IDs (2026-11-28).
  - Targets, measured against the JSON after rounds 1–4: 410 IDs with no card once the plan is applied.
    - 303 whose card this thread clears: no-page META clears and ORPHAN clears;
    - 89 with an sbs row but an empty discourses group;
    - 18 with no sbs row.
  - For each target, choose one page occurrence (the first in Bodhi/page order, unless the form is clearer elsewhere). Write one `set <id> discourses_source=<citation> discourses_sutta=<majority value for that source> discourses_example=<sentence with the table form in <b>>`.
    - Long peyyāla lines: cut at `.`/`?` to the sentence holding the form, plus a neighbour if it is under ~8 words.
    - SBS spelling (`'` sandhi) is not required; the checker compares letters.
  - The 303: drop the id from its clear command and replace the card in place (the round-4 pattern). The 18: add a local `["create", id]` op, implemented in `apply` (4.1) with `sbs_sync._insert_blank_sql`, followed by the `set`.
  - Out of scope (owner): per-chant pages (no ID column) and table rows without an ID (4,116 rows, 915 forms; report only).
  - **Done (2026-11-28), in `cover_page_ids()` of the decide script, run after `owner_rulings()`:**
    - **407 CARD records** (kind `CARD`, verdict `SBS→text`, owner empty), one per target id: 303 cleared, 89 empty, 15 no row (`["create", id]` + `set`). The `create` op and the `set` that follows it get a simulated dry run (`local_dry_run`), because `sbs_sync.main` prints `!! no sbs row` for them.
    - **3 of the 410 are not DPD headwords** (page ID errors; no card, reported for the owner): `2844728448` (SN47 line 271, `jiṇṇo`: jiṇṇa 1/2 run together), `47249` (`pe`; 22-26:137, 22-28:106, 56-5:127, 56-5:139), `22055` (`\#kīvaṃ`; 56-38:22, 56-38:129).
    - The 303 ids were dropped from their clear commands. 58 clear records were left with no commands; they are now `leave` and their reason names the CARD records that replace their cards. #707 and #837 (Stage 2 wrong-homonym clears) are among them: 35885 and 52918 are on the page tables in their own senses (`navā` "new", SN47; `muttaṃ` "urine", SN22.78), so the new cards are right and the Stage 2 ruling stands.
    - Fixed in passing: #1034, #1053, #1083 (no-page clears of SN22.22, SN35.121, SN56.23) had `clear` with no commands since round 4, because their only card is a round-4 new card. They are now `leave` with that reason.
    - Occurrence choice: an occurrence with a source in the final list, then the best bold (whole word, word start, enclitic, sandhi spelling, inside a word, the compound), then page order. Compound parts (`\#…` rows) are bolded inside their compound, using the DPD lemma as the stem if needed (`<b>paññā</b>vimutto`). Ten fall back to bolding the compound, and their reason says so.
    - Long lines (over 30 words) are cut after `.`/`?`/`!`, and also after `;` and ` — `. A 56-word SN12.22 sentence had no `.` inside, so `.`/`?` alone left it whole. The longest example is now 43 words.
    - `discourses_sutta` is the majority value for the source. SN56.27 has no rows yet, so it uses `tathasuttaṃ` (from the page title) (`SUTTA_NAME`).
    - `FORM_FIX`: SN47 line 470 has a garbled cell (`| 47579 | \# |`, then `byākphalaṃataṃ`), so card 47579 bolds `phalaṃ`. The page is not edited here.
    - 3 CARD records will show a POS finding at 4.4. Each reason says why: #1266 is a label pair (ptp/adj); #1274 and #1321 are check limitations (duplicate table form; bolded compound).
    - `scripts/sbs_sync_preexisting.py`: `"CARD"` was added to `KINDS` so that render shows the new records.
  - **Owner page fixes (2026-11-28, after 2.3; made by the agent):** `satipatthana-samyutta-sn-47.md:271` `2844728448` → `28447` (jiṇṇa 1); `:470–471` `\#` → `\#phalaṃ`, `byākphalaṃataṃ` → `byākataṃ`; ID cell blanked (row kept) for `47249` `pe` (22-26:137, 22-28:106, 56-5:127, 56-5:139) and `22055` `\#kīvaṃ` (56-38:22, 56-38:129). No line count changed; no audit row cites these lines; `verify_key.py` exits 0. `FORM_FIX` is now empty. Re-run: 2,579 page IDs, 0 without a card, 407 CARD records.

  → verify (run 2026-11-28, independent script in the session scratchpad; results):
  - re-measure (handoff regex): 2,581 IDs, 3 without a card (the 3 non-DPD IDs above);
  - 0 duplicate (id, column) writes; 0 ids both set and cleared in `discourses`;
  - 0 `!!` in the dry runs;
  - all 407 CARD examples (not only 10): `norm(example)` is inside the `sbs_check.build_sentences` sentence of their page and line, the source is that sentence's citation, and there is exactly one `<b>`;
  - every `discourses_source=` value is in the list after 4.3a;
  - the 15 created ids are DPD headwords with no sbs row;
  - render: md 1498 = JSON 1498;
  - Python gate on `scripts/sbs_sync_preexisting.py`: ruff, pyright and pyrefly report 0; `pytest tests/test_sbs_sync_preexisting.py` passes 14.

  Original verify list:
  - re-measure: 0 sutta table IDs without a card after the plan;
  - 0 duplicate (id, column) writes, no id both set and cleared;
  - 0 `!!` in the dry runs;
  - for 10 sampled new cards, the bold form occurs in the cited page's sentence;
  - every `discourses_source=` value in the JSON's commands is in `list_of_discourses` once 4.3a's changes are counted (+SN45.56, +SN45.103, SN43.14-43 → SN43.13-43). Otherwise dpd-db's `check_discourses_source_full` fails in 4.4;
  - render: md rows = `jq length`.

## Phase 3 — Owner approval — *Fast*

⚠️ Run 2.3 (Pro) before 3.0.

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes.

- [x] 3.0 Make `render` show what each write does, which 1.3 specified ("change (~~old~~ **new**)") but did not build. For a record with `commands`, the Change cell shows each `set` as `id col: ~~old~~ **new**` (old from `db_texts`, new from the command), and each `move`/`clear` as the command. Records without commands keep the current cell.
  The CARD records (2.3) are covered too: their Change cell shows the `set` values. A `["create", id]` op is shown as the command.
  → verify: `render`; md rows = `jq length`; the 515 records with commands (`jq '[.[]|select((.commands|length)>0)]|length'`, 2026-11-28 after 2.3) show their new values.
  - **Done (2026-11-28, Fast):** `command_change()` in `scripts/sbs_sync_preexisting.py`. A `set` shows `id col: ~~old~~ **new**` (old only where `db_texts` holds that column); `clear`/`move`/`create` show the command in backticks. The Change cell of a record with commands is cut at 700 characters (others 170). Verified: md 1498 = JSON 1498; all 515 records with commands render a new value or command; ruff, pyright and pyrefly report 0; the test file passes 14.
- [x] 3.1 STOP. Owner approved all (2026-11-28, "ok all"): the 1,280 records with an empty `owner` are now `ok`; 0 empty, 1,498 `ok`, none `no`. Note: re-running the decide script rebuilds the JSON and would drop this blanket `ok` (only `owner_rulings()` entries persist), so do not re-run it.
  (Earlier status:) Waiting for the owner (3.0 done, 2026-11-28). The owner's rulings (rounds 1–5) are in `owner_rulings()` and `cover_page_ids()` of the decide script; 218 records are `ok`. Round 4 adds 4 SBS cards for the added sentences; round 5 (2.3) adds 407 CARD records (spec Stage 3).
  - JUDGE verdicts after 2.3: SBS→text 433 (26 + 407 CARD), clear 79, `text→SBS` 3 (#400, #822, #1066), leave 768, gap 182, move 1.
  - Checks: 828 commands in 515 records, 0 duplicate writes, no id both set and cleared in `discourses`, 0 `!!`, md 1498 = JSON 1498.
  - Remaining: the owner reviews the other JUDGE records (1,248 with an empty `owner`: the Pro verdicts plus the 407 CARD records) and the RULE batches; batch approval is allowed. Also give the owner the 3 non-DPD page IDs (2.3) and the SN47 line 470–471 garbled cells. 3.0 should run first so the md shows new values. Give the owner the path to the `.md` and the summary counts. Record each answer in `owner` (`ok` / `no` / an edited value, which also updates `commands`/`text_edit`). Batch approvals are allowed.
  → verify: `jq '[.[] | select(.owner=="")] | length'` = 0; re-render.

## Phase 4 — Apply — *Fast*

- [x] 4.1 (done 2026-11-28, Fast: dry run 828 commands, 0 `!!`, no backup written; 15 tests pass; ruff, pyright, pyrefly 0) Add `apply [--apply]`. It acts on records where `owner` ≠ `no` and `commands` is non-empty.
  - (a) Backup: `select *` of every touched id, including move targets, to `kamma/edits/backups/<date>-sbs-sync-preexisting.json`. Raise `SystemExit` if the file exists.
  - (b) Run each command through `sbs_sync.main(argv)` (+ `--apply` only with the flag) and log to `kamma/audit/scratch/sbs-sync-study-apply.log`.
  - (c) After writing, re-read each `set` cell and compare it with its new value.
  - (d) Sweep: for every changed example, `find "<old text>" --group <g> --source <src>`, and list the hits.
  - (e) The local `["create", id]` op (15 CARD records, 2.3): with `--apply`, run `con.execute(sbs_sync._insert_blank_sql(con), (id,))` and commit, then run the record's `set`. In a dry run, print the op and skip the `set`'s `sbs_sync.main` call (it would print `!! no sbs row`), or print the stored simulated `dry_run`. Created ids have no backup entry; restoring them means deleting those rows. Say so in the apply log.

  Add a test: the backup refuses an existing file.
  → verify: the dry run prints every command, has no `!!` and writes no backup; the new test passes.
- [x] 4.2 (done 2026-11-28, Fast: 828 commands written; backup `kamma/edits/backups/2026-11-28-sbs-sync-preexisting.json` has 798 rows = 799 touched ids minus 77097, the move target with no sbs row before; the 15 created ids have no entry; (c) re-check 0 mismatches; 3 sampled ids read back correct; (d) sweep: 4 hits, all explained: the sentence of a cleared wrong-homonym card still sits on the other headwords of that sentence, i.e. #136 `ito` (MN51: ito 2 holds it), #482 `vācano` (Trad: the move target), #707 `navā` and #837 `mutto` (MN107, SN22.63 sentences stay on their own word cards); log `kamma/audit/scratch/sbs-sync-study-apply.log`) Run `uv run python scripts/sbs_sync_preexisting.py apply --apply`.
  → verify:
  - the backup has one entry per touched id;
  - the (c) re-check finds 0 mismatches;
  - the (d) sweep is empty, or every hit is explained in the log;
  - `sqlite3 "$DPD_DB"` shows the new value for 3 sampled ids.
- [x] 4.3 (done 2026-11-28, Fast: edits #400, #822 (22-59: 431 → 452 lines), #1066 (SN43: 106 → 108 lines) applied bottom-up after checking each `old`; `verify_key.py` exits 0; `check_sutta_links.py` ok; no audit row resolved, none with a changed excerpt, 0 `audit_note` records so 0 re-sync notes; the only audit lines that cite shifted lines were two notes in `sutta-audit.md`, moved: `22-59:36` → `:38`, `22-59:397, :399` → `:399, :401`; the 1.1 matcher finds 0 missing excerpts on the 3 edited pages) Text edits and audit alignment (spec Stage 4 step 3).
  - Apply the approved `text_edit`s (each a list of `{file, line, old, new}`, `line`/`old` before any edit, so apply a file's edits bottom-up); check each `old` with grep before editing. They are #400 (per-42 H1), #822 (SN22.59 conclusion: 2 inserts) and #1066 (SN43 shape A: 3 lines plus 2 stub rows).
  - Remove the resolved audit rows.
  - Shift the later `Location` lines on edited pages by each edit's line change.
  - Update the changed backtick excerpts of rows that are not resolved.
  - Add the re-sync note to each `audit_note` row.

  → verify:
  - `uv run python scripts/verify_key.py` exits 0;
  - every open audit row naming an edited page has its excerpts on the page, at or near its Location line (re-use the 1.1 matcher; 0 misses);
  - `grep -c 're-sync SBS when this row is applied'` equals the number of `audit_note` records;
  - if a sutta page changed, `uv run python scripts/check_sutta_links.py` passes.
- [x] 4.3a (done 2026-11-28, Fast: dpd-db `tools/sbs_table_functions.py` +3 −1, file was clean before; the other dirty dpd-db files were dirty before this thread; the three-way script lists only MN107, SN43.44, SN45.49, SN45.91 (the kept ones), `epub+page not in list: []`) Owner-ruled additions (spec Stage 3, round 2):
  - In `../../dpd-db/tools/sbs_table_functions.py` `list_of_discourses`:
    - add `"SN45.56"` after `"SN45.49"` and `"SN45.103"` after `"SN45.91"`;
    - replace `"SN43.14-43"` with `"SN43.13-43"` (shape A).

    First run `git -C ../../dpd-db status --short tools/sbs_table_functions.py` and confirm it prints nothing.
  - The page edits of #1066 (SN43, shape A) and #822 (SN22.59 conclusion) are ordinary `text_edit`s and go through 4.3.

  → verify:
  - `git -C ../../dpd-db diff --stat` shows only `tools/sbs_table_functions.py` (+3 −1);
  - after 4.2 and 4.3, `uv run python kamma/audit/scratch/sbs-sync-study-threeway.py` lists no source that is in Bodhi and on a page but not in the list, and SN43.13-43 shows `E P L`.
- [x] 4.4 (done 2026-11-28, Fast: `final` re-ran the checks, 908 issues remain (per 90/224/148/103/29, sutta 18/40/191/63/2 for PALI/POS/ORPHAN/NO-SBS/META), 0 unmapped, `check_discourses_source_full` = 0 (baseline 466); counts appended to the md. Mapping rules beyond the plan: fresh RULE issues; a gap whose line moved with the page edit (matched by page text); the re-sourced ORPHANs #918/#953 (their card now cites the sutta of the page they sit on, wording variant); MN107:676, spacing-only residual after #668 was applied) Add `final`: re-run the checks, map each remaining issue to a record (owner `no`, `leave`, `gap`, or a reason starting `check limitation:`), and append the counts per group and kind to the md.
  - CARD records (2.3) map by id. The 3 POS findings they cause are expected and named in their reasons (#1266 label pair, #1274 and #1321 check limitations). The 3 non-DPD page IDs (2.3) are reported, not mapped.
  - Run dpd-db's SBS consistency check `check_discourses_source_full` (`db_tests/sbs_consistency_tests.py`; owner, 2026-11-28). It passes when every non-empty `discourses_source` is in `list_of_discourses`. Baseline before this thread: 466 rows fail (2026-11-28). Run it alone and read-only, from dpd-db:
    `cd ../../dpd-db && uv run python -c "from db.db_helpers import get_db_session; from tools.paths import ProjectPaths; from db_tests.sbs_consistency_tests import check_discourses_source_full; r = check_discourses_source_full(get_db_session(ProjectPaths().dpd_db_path)); print(r[0], r[2])"`

  → verify:
  - the list of unmapped issues is empty (any residual is named and shown to the owner);
  - `check_discourses_source_full` prints `discourses_source_full 0`.
- [x] 4.5 (**owner follow-up 2026-11-28, after the apply:** #53 `abhikaṅkhatā` should be `pp`; per-08 line 58 POS `prp` → `pp`, so `docs/` now lists 9 pages (per-08 added); `verify_key.py` exits 0, the POS finding is gone from `sbs_check`; no DB change, the JSON record #53 still reads `leave`) (done 2026-11-28, Fast: ruff, format, pyright, pyrefly 0; 15 tests pass; `git status --short docs/` lists exactly the 8 expected pages (per-42, SN43, SN47, 22-26, 22-28, 22-59, 56-38, 56-5); commit message drafted in the final reply; the draft `kamma/draft/5-sbs-sync-preexisting.md` is left for finalize) Wrap up.
  - Run ruff/pyright/pyrefly and `uv run pytest tests/test_sbs_sync_preexisting.py -v` again.
  - Run `git status --short docs/` and check it lists only the approved page edits (the `text_edit`s plus the owner page fixes of 2.3: SN47, 22-26, 22-28, 56-5, 56-38).
  - Draft a commit message (script, page and audit edits, removal of the consumed `kamma/draft/5-sbs-sync-preexisting.md`). The owner commits.

  → verify: all checks pass, and `git status` shows only this thread's files.
