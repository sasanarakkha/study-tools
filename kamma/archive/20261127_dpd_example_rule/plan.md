# Plan: DPD example-sentence rule for the pali-class tables

Source: `kamma/draft/3-dpd-example-rule.md`. Spec: `spec.md` in this thread (read it first: verified counts, file formats, constraints).
Model thread: `/Users/deva/Documents/dpd-pali-courses/kamma/archive/20261126_dpd_example_match/` (its `plan.md` has the courses' version of every step and its drift notes). Plan approved 2026-11-27.

## Architecture Decisions

- **One one-off script, four subcommands:** `kamma/audit/scratch/dpd_example_rule.py` with `calibrate`, `applied`, `pending` and `report`, and its test `tests/test_dpd_example_rule.py`. Both are git-ignored, so they are not registered in README and not moved to `scripts/archive/`. The first line of each is a one-sentence purpose.
- **Reuse, don't re-parse:**
  - import `read_doc`, `page_rows`, `tsv_rows`, `SOURCES`, `Row`, `Doc` from `scripts.verify_key`;
  - import `open_db`, `example_conflict`, `parse_tag`, `key_pos_tokens`, `pos_agrees`, `headword_key_pos`, `HOMONYM_RE`, `eligible_word` from `kamma.edits.scripts.dpd_check`;
  - import `example_coverage`, `example_matches`, `strip_item_marks`, `norm`, `EXAMPLE_COVERAGE`, `EXAMPLE_MIN_WORDS` from `kamma.edits.scripts.sbs_sync`.
  - No copy of the matcher. "Agrees" always means `example_conflict(...) is None`.
- **Old vs new rows:** parse each file's text at `<commit>^` and `<commit>` (`git show`) with `page_rows`/`tsv_rows`. `tsv_rows` takes a path, so write the old TSV to `temp/` first. Pair rows by (file, sentence, word, occurrence), not by diff hunks: the model thread found file-parse pairing more reliable.
- **Stub rows** (POS, Grammar and English/`meaning` all empty after strip) are dropped before any count, and their number is reported.
- **No tool or core edit** unless the owner approves one at gate 2.2. Then either in dpd-pali-courses (shared core) with a section-C re-proof, or locally in `scripts/verify_key.py` (stub filter) with a test in `tests/test_verify_key.py`.
- **Overwrite guard:** `report` refuses to overwrite a re-evaluation file that contains `## Phase 5 verdicts`. Gate decisions are recorded in this plan too, because `temp/` files can be overwritten.
- **Owner gates:** 2.2 (calibration decisions) and 5.2 (verdicts, incl. same-cell audit edits). Execution stops at each.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Calibration data | Fast | script output only |
| 2 Calibration review | Pro | judge same/different sentence, label pairs, propose decisions |
| 3 Approved tool/core changes | Fast | mechanical, from the approved decision; skipped if none |
| 4 Re-evaluation report | Fast | rule-based from git and audit parsing |
| 5 Verdict review | Pro | real error vs valid alternative; exact replacement cells |
| 6 Apply approved verdicts | Fast | edits, regeneration, audit alignment, SBS list |
| 7 Final check | Fast | lint, verifiers, git status, commit drafts |

## Phase 1 — Calibration data — *Fast*

- [x] 1.1 **Script skeleton and tests.** *(Drift 2026-11-27: `icecream` is not a dependency of this repo, so the script uses no `ic`; only `calibrate` is registered now, the other subcommands arrive in Phase 4. The test moved to `tests/test_dpd_example_rule.py` by owner decision (the hook allows only `tests/` paths); it imports the git-ignored scratch script, so it is local-only. 10 passed; ruff, pyright, pyrefly clean.)* Create `kamma/audit/scratch/dpd_example_rule.py` (argparse subcommands; `from tools.printer import printer as pr`; `pr.bip()` before timed work; `ic` for debug) and `tests/test_dpd_example_rule.py`. Pure helpers, each with a test that fails for its own reason:
  - `is_stub(row)`: true for an `ID | word | | | |` row, false for a filled row;
  - `gloss(row)`: the `English` cell (pages) / `meaning` (TSV);
  - `agrees(row, readings, hws, dialect)`: `example_conflict(...) is None`. Tests: a `kallaṃ` row, `ind` agrees and `adj | nt.nom.sg` does not, against `[("kallaṃ", "ind")]`.
  - → verify: `uv run pytest tests/test_dpd_example_rule.py -v` all pass; ruff check --fix, ruff format, pyright, `uv run --with pyrefly pyrefly check --min-severity warn` clean on both files.
- [x] 1.2 **`calibrate`.** *(Done 2026-11-27: `temp/dpd-example-calibration.md`, 3808 lines; conflict totals per 121 / sutta 548 / tsv 208 equal `verify_key.py --dpd`; sutta without stub 84; stub rows per 137, sutta 1393, tsv 0; 49 parser-gap rows. Lists: A per 195 / sutta 285 / tsv 223; B per 77 / sutta 26 / tsv 155.)* For every eligible non-stub per/sutta/tsv row with a sentence, score each `example_1`/`example_2` of the form's lookup headwords plus the `ID` headword (`example_coverage`), keeping the best per (row, headword). Write `temp/dpd-example-calibration.md`:
  - counts of matched rows at 0.80/0.85/0.90 (min 4) and at 0.80 with min 3/5, per source;
  - list A, all matches in [0.80, 0.90); list B, all matches with a 4–5-word shorter side;
  - sutta: count where the shorter side is the DPD example; list C, matches where the example's best-overlap paragraph (block split on newlines) is not the paragraph containing the row's word;
  - EXAMPLE-CONFLICT split at 0.80/4 and at each other threshold: stub (excluded), empty POS non-stub, label-only (row POS tokens vs `headword_key_pos`, both non-empty, grammar agrees or unparsed; table of pairs with counts), rest;
  - the parser-gap rows: `tag` grammar cells ending in `?`; `dpd` grammar cells containing `reflx` or a slash-joined gender. Give location and bucket.
  - Each list row: `file:line`, word, headword id/lemma/pos, coverage, row sentence (trimmed to 300 chars around the match), DPD example. Raw data, no proposal.
  - → verify: the file exists; its 0.80/4 EXAMPLE-CONFLICT totals (stub + non-stub) equal today's `verify_key.py --dpd` (per 121, sutta 548, tsv 208) or the file explains the difference; the stub-excluded sutta count is 84.

## Phase 2 — Calibration review — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): judging Pāli sentence identity, label pairs and shared-core proposals

- [x] 2.1 **Review.** *(Done 2026-11-27: all 1151 A/B/C entries are labelled. 197 pairs were read by hand; 892 entries are `T/P (auto)`, i.e. passed two bold-word context screens but were not read. 19 false entries = 12 unique row × headword matches on 11 rows; none changes an EXAMPLE-CONFLICT result. The five proposals are at the top of `temp/dpd-example-calibration.md`.)* Mark every row in lists A, B and C as T (same passage) / P (parallel, same wording around the word) / F. At the top of the file write:
  - false-match counts per band and source;
  - whether "the shorter side = the DPD example" is acceptable for sutta paragraphs (from list C);
  - proposals with reasons: (i) threshold, kept or option a/b; (ii) empty-POS non-stub rows, skip in the core or not; (iii) stub rows, local `verify_key.py` filter or leave; (iv) each label pair: agreement / `out of scope` notation / real conflict; (v) parser gaps, fix now in the core or defer.
  - Analysis only; no code.
  - → verify: every A/B/C row has a label; the five proposals are at the top of the file.
- [x] 2.2 **Owner gate.** Present the counts, the doubtful rows and the five proposals inline as a summary for approval. Record the decision line(s) at the top of `temp/dpd-example-calibration.md` **and** under this task. Do not start Phase 3 without it.
  - → verify: the decision is recorded in both places.
  - **Decision (2026-11-27, owner approved all five proposals):**
    1. Threshold: keep 0.80 / 4. **No shared-core change**, so 3.2 does not apply.
    2. No empty-POS skip in the core. `per-19-anupubba-sikkha.md:78` yannūnāhaṃ goes to Phase 5.
    3. **Local stub filter approved:** do 3.3.
    4. Label-only pairs:
       - **agreement**, not flagged: adj↔pp, adj→ptp, ptp→noun, pp→noun, adj→card/ordin/pron, adj→noun/pp, noun↔adj (119 rows today);
       - **`out of scope` notation**, not flagged, counted: TSV `comp`→any; any→`sandhi` or `sandhi`→any; adverbial case forms vs `ind`, i.e. noun→ind, ind→noun/adj/ger/abs, adj→ind, verb→ind (220 rows today);
       - **real-conflict candidates** go to Phase 5: any other pair; today `22-33:127` no (ind→pron), `22-12:74` karaṇīyaṃ (prp→noun), `mn-107:419` adhikaraṇaṃ (noun→ind).
    5. Parser gaps deferred to a separate dpd-pali-courses thread. `35-93:67-68` are handled by hand in Phase 4/5.
  - Also added to Phase 5 by the owner: the `ID` cells at `docs/6-pali-class/suttas/sn-35/35-247.md:495-496`. They hold 4652 anupaṭṭhitakāyassati / 4650 anupaṭṭhita, but the rows are the positive upaṭṭhitakāyassati / upaṭṭhita (DPD 15575 / 15571).

## Phase 3 — Approved tool/core changes — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 3.1 **If 2.2 approved no change:** write "kept the shared constants; no core change" here and skip to Phase 4.
  - Kept the shared constants; no core change (local stub filter approved, see 3.3).
  - → verify: the line is present.
- [x] 3.2 *(n/a, no core change approved)* **If a shared-core change was approved:**
  - Before editing, capture handoff 2's section C baselines:
    - courses (in `/Users/deva/Documents/dpd-pali-courses`): `verify_key.py --course all`, `--course all --dpd --report temp/c_before.tsv`, `sbs_sync.py check` on every key file;
    - here: `uv run python scripts/verify_key.py` and `--dpd --report temp/s_before.tsv`.
  - Edit `kamma/edits/scripts/{sbs_sync,dpd_check}.py` **in dpd-pali-courses** exactly as approved; add tests there (its `tests/` is git-ignored; say so); re-run and diff.
  - → verify: courses outputs are byte-identical except the approved change (every changed line explained); study-tools differences explained; lint/type clean on the edited files; new `--dpd` counts quoted here.
- [x] 3.3 *(Done 2026-11-27: `is_stub` + filter in `run_dpd`; `--dpd` now per 115, sutta 84, pat 0, tsv 208; 93 tests pass; ruff/pyright/pyrefly clean; README and tech.md clause added.)* **If the local stub filter was approved:** in `scripts/verify_key.py`, skip stub rows before `classify_rows` (one predicate), with a test in `tests/test_verify_key.py` (a stub row gives no finding; a filled row is unchanged).
  - → verify: `uv run pytest tests/test_verify_key.py -v` passes; lint/type clean; `verify_key.py` exits 0; `--dpd` sutta EXAMPLE-CONFLICT drops by the stub count; README and `kamma/tech.md` `--dpd` text updated if the bucket meaning changed.
- [x] 3.4 *(No change, not re-run: `calibrate` already excludes stubs and checks against `EXPECTED_CONFLICTS`.)* Re-run `calibrate` if constants or core behaviour changed; record the new counts here.
  - → verify: counts quoted, or "no change, not re-run".

## Phase 4 — Re-evaluation report — *Fast*

- [x] 4.1 *(Done 2026-11-27. Per commit (changed / matched / flagged / filled-disagrees / unpaired old-new): a5a64aef 293/48/0/0/98-74; 2b258083 455/105/1/0/515-515; c3abb294 781/163/0/0/431-423; 082cd756 406/89/0/0/777-839. Label pairs not flagged: agreement 19, notation 16. Also: 1 `disagrees before and after` (per-08:58 abhikaṅkhatā pp→prp). Only 2 rows are flagged or disagreeing, so the spot-check covers those two: TSV 1108 ruccittha (old `aor 2nd pl of rucci`, new `aor 3rd sg of ruccati`; verified with `git show 2b258083^:` and `dpd_lookup.py`, DPD rucci is `aor of ruccati`) and per-08:58 (verified with `git show c3abb294^:`). Output: `temp/dpd-example-applied.json`.)* **`applied` (section a).**
  - For `a5a64aef`, `c3abb294` and `082cd756`: the per/sutta pages each touched (`git show --name-only`), parsed at `<c>^` and `<c>`.
  - For `a5a64aef` and `2b258083`: `data/patimokkha_word_by_word.tsv` at `<c>^` and `<c>` (never the pat pages).
  - Pair rows. Keep non-stub pairs where POS, grammar or gloss changed and a DPD headword (form, or the old/new `ID`) quotes the sentence (`example_matches`).
  - Record: location (new line), old/new reading, id/lemma/pos, example, coverage, `old_agrees`, `new_agrees`.
  - Flag `moved away from DPD example` when old agrees and new does not; count `filled, disagrees` (old POS empty, new disagrees) separately; give an `unpaired` count per commit.
  - Apply the 2.2 decisions on empty-POS and label pairs (label pairs approved as notation are not flagged; give their count).
  - → verify: per-commit counts printed (changed, matched, flagged, filled-disagrees, unpaired); spot-check 3 flagged rows by hand with `git show <c>^:<path>` and `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<sentence>"`, and record them here.
- [x] 4.2 *(Done 2026-11-27. Rows / stale / n/a / no example / example-matched / drop / keep / owner: per 1042/103/405/501/33/2/3/28; sutta 201/4/152/30/15/5/1/9; pat 38/2/28/5/5/0/2/3. Spot-checked by hand: per-22 ekodibhāvaṃ (DPD masc noun, row adj, suggestion noun: keep), per-09 cattāri (DPD cattāri 2 card, row adj, suggestion card: keep), 22-12:75 nāparaṃ (DPD nāpara 1 nt, row noun nt, suggestion sandhi: drop). The parsers are heuristic: formats with no concrete POS/grammar/gloss change (translation text, word cell) are `n/a`; gloss-only matches are `owner`. Output: `temp/dpd-example-pending.json`.)* **`pending` (section b).** One parser per audit:
  - sbs-per: table rows `| ID | Line | Word | Suggestion | Source | Re-check |`, file from the backticked `per-*.md` line above; old→new from `POS`/`Gr`/`Eng` backtick pairs;
  - sutta: `| Location | Row | Problem | Re-check |`, location `` `NN-NN:line` `` → file; current from `Row`; suggested from `Problem`/`Re-check`;
  - pat: bullets `- TSV <n> [tag] …`, current from the backticked `pali` cell; suggested from the `re-check: adjust:` text.
  - Locate the row: the nearest table row in the file with the same word (relocated if the line drifted); not found → `stale`. Rows that change no POS/grammar/gloss (layout, translation only, an `undecided` policy with no concrete value) → `n/a`. Run the matcher; rule verdict `drop` / `keep` / `owner`. Unparsable suggestions become `owner`.
  - → verify: per audit, counts of rows / pending / stale / n/a / example-matched / drop / keep / owner; spot-check 3 matched rows by hand (as in 4.1) and record them here.
- [x] 4.3 *(Done 2026-11-27: `kamma/audit/scratch/dpd-example-reeval.md`, 406 section-a rows (a1 flagged first) and 53 section-b rows; `git status` shows nothing new in docs/, data/ or kamma/audit/.)* **`report`.** Write `kamma/audit/scratch/dpd-example-reeval.md`: header (commits, threshold, 2.2 decisions, date, method), counts table, section a table (flagged rows first, then the other matched rows), section b table. Each row has an id (`a1…`, `b1…`). `report` refuses to overwrite a file containing `## Phase 5 verdicts`.
  - → verify: the file has both sections and the counts; `git status --short docs/ data/ kamma/audit/` shows nothing new from this thread.

## Phase 5 — Verdict review — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): Pāli grammatical judgment per row

- [x] 5.1 *(Done 2026-11-27: `## Phase 5 verdicts` appended to `kamma/audit/scratch/dpd-example-reeval.md`. a1, a2 keep fix; b: keep 5, partial 2, drop 10, out of scope 36; additions c1–c3 change cells, c4/c5 no change. 11 cells would change (per 4, sutta 6, TSV 1), no translation lines. Same-cell list: 5 sutta-audit rows. Drift: b24 uses plain `aor.3.sg` because the reflexive-tag policy A5.3/B11.2 is open; b44 was mis-relocated by the script (real line 508).)* **Final verdicts.** For every flagged section-a row and every `owner` section-b row, plus these 2.2 additions:
  - `per-19-anupubba-sikkha.md:78` yannūnāhaṃ (empty POS);
  - the three label-pair candidates `22-33:127`, `22-12:74`, `mn-107:419`;
  - the `ID` cells at `35-247.md:495-496`;
  - `35-93:67-68` (parser gap, if flagged).

  Before a sutta match counts as evidence, confirm that the example's bold word is the row's own occurrence: calibration found 8 matches where the bold is a different occurrence (the `F (word)` rows in `temp/dpd-example-calibration.md`).
  - read the sentence, the bold translation and the DPD entry (`uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "…"`);
  - apply the owner rule;
  - give one verdict: `revert` / `keep fix` / `drop suggestion` / `keep suggestion` / `suggest DPD change` (list only) / `out of scope` / `partial`.
  - Exact replacement cells. For a revert, take the old text verbatim from `git show <c>^:<path>`. When a reading changes, give the new bold translation line (per/sutta) or the translation in the TSV `sentence`/translation row.
  - Each rule-based `drop`/`keep` gets a confirm or an overturn.
  - **Same-cell sweep list:** for every cell a `revert`/`keep suggestion` would change, list the remaining rows in all three audits that cite that cell (same file, same word, relocated line), each with its proposed edit: new `Current` excerpt, or `drop — conflicts with DPD-example verdict <id>`. Also list the note text for each `partial` and `out of scope` row (6.3c/d).
  - Append everything as `## Phase 5 verdicts` to the re-evaluation file.
  - → verify: no `owner` left; every revert/keep-suggestion row has replacement text; the same-cell list is present (may be empty, stated).
- [x] 5.2 *(Done 2026-11-27: owner approved all 60 rows; b24 changed to `reflex.aor.3.sg` (reflexive aorist, notation as the existing per tag `reflex.opt.3.sg`). All rows marked `approved` in the file.)* **Owner gate.** Present the table inline (id | location | verdict | current → new | reason), plus the same-cell list, as a summary for approval. Mark each row `approved`/`rejected` in the file. Do not start Phase 6 without it.
  - → verify: every row is marked.

## Phase 6 — Apply approved verdicts — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 6.1 **per/sutta pages.** *(Done 2026-11-27. Pre-apply revision `4a3514923b02b4c37e025dc042b554041792f63f`. 10 lines in 8 files, +10/−10; each current line asserted before the replace; `verify_key.py` exits 0; `--dpd` now per 113, sutta 81, pat 0, tsv 208; amohayittha is AMBIGUOUS, no longer EXAMPLE-CONFLICT.)* Record the pre-apply revision (`git rev-parse HEAD`) here. For each approved row: assert the current line equals the expected old text, then replace it with the approved text (cells + translation line). Nothing else.
  - → verify: `uv run python scripts/verify_key.py` exits 0; `git diff --stat docs/6-pali-class/sbs-per-analysis docs/6-pali-class/suttas` lists only approved files; every changed line equals its approved text; `+n/−n` equal (no line lost).
- [x] 6.2 **Pātimokkha.** *(Done 2026-11-27: TSV line 3913 adinnaṃ pos/grammar/meaning; `pat_preprocessing.sh` regenerated; diff = TSV +1/−1 and `099-pc-40.md` +1/−1; `verify_key.py` exits 0.)* Apply approved TSV rows to `data/patimokkha_word_by_word.tsv` (assert the old cell first; cite physical line numbers), then `bash scripts/pat_preprocessing.sh`. Skip if there are no approved TSV rows, and say so.
  - → verify: `verify_key.py` exits 0 (pat and tsv); `git diff --stat docs/6-pali-class/bhikkhu-patimokkha` changes only pages of the rules touched.
- [x] 6.3 *(Done 2026-11-27: per audit −4 rows (63-07, :124, :306, :197) + chant 63 count 4→3 + Fresh summary A/Total (16–18, 20–22, 60–65, total 98→95, 421→418) + b33 partial + 28 out-of-scope notes; sutta audit −11 rows and the emptied `Wrong POS` block, summary A/H/Total fixed (A 59→51, H 60→58, Total 254→244, Conf≥8 44→42), c2 rows rewritten, 7 notes; pat audit −3 bullets and their 3 emptied rule headings, b49 settle note, b52 note. Overlap scan: 8 sutta and 6 per pre-existing overlaps, none on a cell this thread touched. Script: scratchpad only.)* **Bring the three audits in line** (`kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`, `kamma/audit/sutta-audit/sutta-audit.md`, `kamma/audit/pat-audit/pat-audit-tsv.md`):
  - a. remove the rows that were applied (`keep suggestion`) or approved as `drop suggestion`; fix the counts and row references they carry (e.g. the per audit's "N suggestion(s)" line per chant, the pat audit's summary table);
  - b. apply the approved same-cell sweep edits (new `Current` excerpt, or the `drop — conflicts with DPD-example verdict <id>` mark);
  - c. `partial` rows: cut the settled part, or add `(DPD example settles <word>: <id>)`;
  - d. `out of scope` rows: add `DPD example checked (<id>): does not decide this`.
  - → verify: `git diff kamma/audit/` shows only these edits, each tied to an approved id; a same-cell overlap scan of each audit (rows grouped by file + word + relocated line) finds no two remaining rows on one cell.
- [x] 6.4 *(Done 2026-11-27: 6 records; draft 5 → Inputs already names the same path, no edit.)* **SBS list.** Write `kamma/audit/scratch/dpd-example-applied-for-sbs.json`: one record per applied per/sutta row that changed a Pāli text, POS or headword (file, line, word, old, new, id, verdict id). An empty list is written as `[]`. Confirm the path in `kamma/draft/5-sbs-sync-preexisting.md` → Inputs (edit only if it differs).
  - → verify: `uv run python -c "import json; print(len(json.load(open('kamma/audit/scratch/dpd-example-applied-for-sbs.json'))))"` prints the number of qualifying applied rows.

## Phase 7 — Final check — *Fast*

- [x] 7.1 *(Done 2026-11-27: ruff check/format, pyright (0 errors), pyrefly (0 diagnostics) clean on `scripts/verify_key.py`, `tests/test_verify_key.py`, the scratch script and its test; `pytest tests/test_dpd_example_rule.py tests/test_verify_key.py` 106 passed (targeted, no bare pytest, per memory rule); `verify_key.py` exits 0; `check_sutta_links.py` ok (178 links, 42 pages); `git status --short docs/ data/ kamma/audit/` lists only the 10 docs/data files and 3 audits of this thread, no exporter changes.)* **Checks.**
  - ruff check --fix, ruff format, pyright, pyrefly `--min-severity warn` on the scratch script/test and any Phase-3 file;
  - `uv run pytest tests/test_dpd_example_rule.py -v` (plus `uv run pytest tests/test_verify_key.py -v` if 3.3 ran);
  - `uv run python scripts/verify_key.py` exits 0; `uv run python scripts/check_sutta_links.py` passes (needs the network; if it cannot run, say so);
  - `git status --short docs/`: report exporter changes (`docs/generated/` etc.) and keep them out of the commits. `AGENTS.md` and `kamma/draft/*` are not this thread's.
  - → verify: all clean; outputs quoted here.
- [x] 7.2 *(Done 2026-11-27, drafts below.)* **Commit drafts** (no commit; it happens at `/kamma:4-finalize`):
  1. any Phase-3 tool change in this repo (a dpd-pali-courses commit is separate, in that repo);
  2. `docs/` + TSV + regenerated pat pages + audit edits.
  - Thread handoff notes: the JSON path for handoff 5, the `suggest DPD change` list, the stub-file note.
  - → verify: drafts written here; the handoff names the JSON path.

### Commit drafts (7.2, written 2026-11-27; no commit before /kamma:4-finalize)

1. `feat: verify_key --dpd skips stub rows` — `scripts/verify_key.py`, `tests/test_verify_key.py`, `README.md`, `kamma/tech.md`.
2. `fix: apply DPD-example verdicts to per, sutta and Pātimokkha tables and align the audits` — `data/patimokkha_word_by_word.tsv`, `docs/6-pali-class/bhikkhu-patimokkha/099-pc-40.md`, 4 per pages, 4 sutta pages, the three audits. Body: 11 table lines (b22, b24, b26, b33, b40, c1, c2 ×2, c3 ×2, b51); audit rows removed/annotated per `kamma/audit/scratch/dpd-example-reeval.md` → Phase 5 verdicts.
