# Plan: Re-check the Pāḷi audits (pat, sutta, sbs-per)

**GitHub issues:** #24 (pat), #23 (sutta)
**Spec:** `kamma/threads/20261113_audit_recheck/spec.md`
**Read first, every session:** `kamma/audit/audit-guide.md`, `kamma/audit/scratch/STATE.md`

## Architecture Decisions

- **The model split is per phase.** Fast phases (Sonnet) run every script. Pro phases (Opus) only read and judge and run no scripts. This is the owner's rule.
- **`dpd_lookup.py` runs only in Fast phases (1.3, 3.1, 6.3, 8.1).** Pro phases never call it. They write the lemmas they need to a file (`NEED:` lines or `-lemmas.txt`), and they decide only from DPD output that is already saved. The same holds for `verify_rows.py`, `merge_audit.py`, `mech_checks.py` and every `temp/recheck/` script.
- **Pro phases hand the reading to subagents, one at a time** (guide limit). Each subagent returns text. The main session writes it to `scratch/` and updates `STATE.md` before starting the next.
  - **Fable** (`model: "fable"`) reads pat slices 1–7 (task 2.2) and the 3 MN 107 slices (task 7.2). These are the hardest reads and have no prior evidence. The owner has a limited Fable allowance.
  - **Opus** (`model: "opus"`) does all other reading. That includes judging the old findings, which Fable 5.1 wrote, so the second opinion comes from a different model.
  - There is no new kamma tier. The Pro main session stays on Opus.
- **Statuses are applied by one script keyed on the old file's line numbers,** not by hand. The script refuses to write if the finding count would change.
- **The old files keep their format.** The guide format is used only for the new Fresh look section, which `merge_audit.py` generates.
- **Pat comes first; sutta and sbs-per follow together.** The owner sees the pat result after Phase 5, at the model switch.
- **The fresh read is given the old findings for its slice,** so it does not report them again.
- This file replaces the earlier draft plan in `kamma/audit/scratch/STATE.md`. `STATE.md` is now only the progress log.

## Model Strategy

| Phase | Tier / model label | Reason |
|---|---|---|
| 1 — Pat: mechanical prep | FAST (Sonnet) | Excerpt check, DPD lookups, slice and context dumps |
| 2 — Pat: judge and fresh read | PRO (Opus) main session; 2.1 judging = PRO (Opus) subagents; 2.2 fresh read = PRO (Fable) subagents | Judge with a different model than the one that wrote the audits (Fable 5.1); the hardest read, with no prior evidence, goes to Fable |
| 3 — Pat: candidate lookups | FAST (Sonnet) | `dpd_lookup.py`, `verify_rows.py` |
| 4 — Pat: finalise candidates | PRO (Opus) | Deciding against DPD output |
| 5 — Pat: merge and write | FAST (Sonnet) | `merge_audit.py`, status script, counts |
| 6 — Sutta and sbs-per: mechanical prep | FAST (Sonnet) | Same as Phase 1 |
| 7 — Sutta and sbs-per: judge and fresh read | PRO (Opus); MN 107 fresh read (3 slices) = PRO (Fable) | Same as Phase 2 |
| 8 — Sutta and sbs-per: candidate lookups | FAST (Sonnet) | Same as Phase 3 |
| 9 — Sutta and sbs-per: finalise | PRO (Opus) | Same as Phase 4 |
| 10 — Sutta and sbs-per: merge, write, final check | FAST (Sonnet) | Same as Phase 5, plus the end checks |

**Fable budget:** 10 slices in total (7 pat + 3 MN 107). Fallback if the owner's Fable allowance runs short: run the remaining slices on Opus; the structure does not change. Optional check (owner's call): after pat slice 1, rerun it on Opus and compare. If the findings are about equal, run the rest on Opus.

**Stage banner (owner rule):** at the start and the end of every phase, and after every subagent result, print one clear line naming the tier and model that did the work, e.g. `▶ PRO (Fable) — pat slice 3 fresh read done`, `▶ PRO (Opus) — judge chunk 2 done`, `▶ FAST (Sonnet) — Phase 3 started`. Subagent lines name the `model:` actually passed. Never leave the owner guessing which model ran.

## File conventions (all phases)

- **Precondition:** the owner commits the TSV edit of 2026-11-13 (approved pat items applied to `data/patimokkha_word_by_word.tsv`) before Phase 1. The `git status --short docs data` checks below then compare against that commit. `docs/` is stale against the TSV until the owner regenerates it; the thread does not touch it.
- Scratch files go in `kamma/audit/scratch/` (gitignored). Temporary scripts go in `temp/recheck/` and start with a one-sentence docstring.
- `<name>` is `pat`, `sutta` or `sbs`.
- A status file is `scratch/<name>-status-<n>.md`, one line per finding: `<old-file line> | <status>`. The status values are as in the spec: `owner-reviewed`, `gone`, `keep (n)`, `adjust: …`, `drop: …`, `undecided`.
- Source root and location form, by audit:
  - pat: root `data`, location `patimokkha_word_by_word.tsv:<line>`
  - sutta: root `docs/6-pali-class/suttas`, location `sn-22/22-94.md:<line>`
  - sbs: root `docs/6-pali-class/sbs-per-analysis`, location `<file>.md:<line>`

---

## Phase 1 — Pat: mechanical prep — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution

- [x] 1.0 DROPPED (owner, 2026-11-13): `kamma/audit/owner-decisions.md` deleted and all references removed, because such decisions differ from document to document.
- [x] 1.1 Excerpt check. Write `temp/recheck/check_pat.py`. It parses every `- TSV …` bullet of `kamma/audit/pat-audit/pat-audit-tsv.md`:
  - Cited lines are the integers after `TSV`. For `a … b`, use only the two endpoints. Ignore `(N rows)`.
  - Take the backtick excerpts before any `→` or `>`, and split them on ` | ` and `…`.
  - Search each part within ±2 lines of each cited TSV line. If it is not there, search the whole file.
  - Write `scratch/pat-mech.tsv` with the columns `audit_line`, `tsv_lines`, `status` (`present`, `moved:<l>`, `gone` or `no-excerpt`) and `missing`.
  - Mark a row owner-reviewed (status `undecided`) if it sits above the `### SA 11` heading. These are the 6 open `(?)` / `(??)` bullets. All other bullets are judged.
  → verify: the row count equals `grep -c '^- TSV' kamma/audit/pat-audit/pat-audit-tsv.md` (206). Spot-check 5 `present` and 5 `gone` rows with `sed -n`; all 10 agree.
- [x] 1.2 Context dumps. For every row that is not owner-reviewed, print the bullet and then its cited TSV lines (±2). Write them in chunks of about 80 findings to `scratch/pat-context-<n>.txt`.
  → verify: the findings across all chunks add up to the non-owner-reviewed count from 1.1.
- [x] 1.3 DPD lookups for the findings.
  - Collect lemmas from the non-owner-reviewed bullets: the word after `of `, suggested lemmas after `→`, and Pāḷi forms in backticks.
  - Run `uv run python kamma/audit/scripts/dpd_lookup.py` in batches of 40.
  - Write the output to `scratch/pat-dpd.txt`.
  → verify: the file exists, and every lemma has an output line or a `no headword` line.
- [x] 1.4 Slice dumps.
  - Cut the TSV at rule boundaries (`abbrev` column) into 7 slices:
    1. NI–SA
    2. AN–NP 15
    3. NP 16–PC 20
    4. PC 21–PC 50
    5. PC 51–PC 80
    6. PC 81–SE 20
    7. SE 21–AS
  - For each slice, write:
    - `scratch/pat-slice-<n>.txt`: `grep -n ""` output with the blank lines dropped
    - `scratch/pat-known-<n>.txt`: the old bullets whose TSV lines fall in that slice
  → verify: the slice ranges cover lines 2–6919 with no gap or overlap.
- [x] 1.5 Phase check. Mark Phase 1 done in `STATE.md`, with the list of files.
  → verify: every file named in 1.1–1.4 exists in `scratch/`, and `git status --short docs data` is empty.

## Phase 2 — Pat: judge and fresh read — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): judging findings and reading Pāḷi analysis

Run no scripts in this phase. Read the scratch files with the Read tool.

- [x] 2.1 Judge the findings. For each `pat-context-<n>.txt`, start one subagent with `model: "opus"`. Give it:
  - that chunk
  - the matching `pat-mech.tsv` rows
  - `pat-dpd.txt`
  - the status rules

  It returns `<audit_line> | <status>` for every finding in the chunk. Lemmas it cannot find in `pat-dpd.txt` it lists as `NEED: …`.
  - Save each reply as `scratch/pat-status-<n>.md`.
  - Write the owner-reviewed rows from 1.1 to `scratch/pat-status-0.md`.
  → verify: the `pat-status-*.md` lines total 206, with no duplicate audit line.
- [x] 2.2 Fresh read. For each slice 1–7, start one subagent with `model: "fable"`. Give it:
  - `pat-slice-<n>.txt`
  - `pat-known-<n>.txt`
  - the guide's categories and row format

  It returns candidate rows, with `Location` written as `patimokkha_word_by_word.tsv:<line>`, plus a list of lemmas for DPD.
  - Save them as `scratch/pat-fresh-<n>-cand.md` and `scratch/pat-fresh-<n>-lemmas.txt`.
  - Update `STATE.md` after each slice.
  - Owner rule (2026-11-13): from slice 2 on, each slice runs as two half-runs (two line ranges of `pat-slice-<n>.txt`), so a usage limit loses at most half a slice. Save the first half to the two files above, append the second half, and record in `STATE.md` which half is done. Slice 1 ran whole.
  - Paused 2026-11-13 by the owner after slice 3 half a ("no more Fable for now"). Slices 1, 2 and 3a are done on Fable. The owner will resume later in a fresh Opus session, with Fable subagents for 3b–7 as before (see `handoff.md`).
  - Resumed 2026-11-14 (Opus main session, Fable subagents): 3b, 4a/4b and 5a/5b are done. The session stopped for a usage limit while 6a was running. 6a was rerun and done later on 2026-11-14 (76 rows, 58 lemmas). 6b done too (slice 6: 137 rows, 97 lemmas). 7a done (lines 1–463, TSV 6021–6483; 64 rows, 52 lemmas). 7b done (lines 464–899, TSV 6484–6919; 58 rows, 36 lemmas). Verify passed 2026-11-14: 7 candidate files, 941 rows, all 6 cells; 12 A/B/C rows had no lemma, so the main session added the headword of each cited line (one per row) to the lemmas files. Owner rule (2026-11-14): start one subagent at a time and wait for the owner's explicit approval before the next.
  → verify: there are 7 candidate files; every table row has 6 cells; every A, B and C row has its lemmas in the lemmas file.

## Phase 3 — Pat: candidate lookups — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 3.1 Run `dpd_lookup.py` on each `pat-fresh-<n>-lemmas.txt` and write `scratch/pat-fresh-<n>-dpd.txt`. Also look up the `NEED:` lemmas from 2.1 and append them to `pat-dpd.txt`.
  - Done 2026-11-14 (Fast, deepseek-flash; script `temp/recheck/dpd_slices.py`). Unique lemmas per slice: 86, 64, 96, 59, 67, 89, 84 (545 total); every lemma has a headword row or a `no headword` line. The 12 `NEED:` terms are appended to `pat-dpd.txt` under a marker, followed by `-- ROOT √har …` lines from `dpd_roots` (√har 1 carry, 2 take/seize, 3 live, 4 be ashamed). Still no headword: `√har` (root, expected), `samaṇabhatta`, `pāpiyyasikā` (DPD has `tassapāpiyyasikā`).
  → verify: there is one DPD file per slice, and every listed lemma has output.
- [x] 3.2 For each slice, run `uv run python kamma/audit/scripts/verify_rows.py data kamma/audit/scratch/pat-fresh-<n>-cand.md` and save the output to `scratch/pat-fresh-<n>-verify.txt`.
  - Done 2026-11-14. 7 verify files. OK 978, FAIL 1: `pat-fresh-1-cand.md:75` (TSV 529) excerpt not found because the TSV line mixes NFC and NFD `ā`. Details and the 10 non-NFC TSV lines are in `STATE.md`. Fix the excerpt in 4.1; do not edit `data/`.
  → verify: there are 7 verify files. The failure count is noted in `STATE.md`.

## Phase 4 — Pat: finalise candidates — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): deciding findings against DPD evidence

- [x] 4.1 For each slice, start one subagent with `model: "opus"`. Give it the candidates, `-dpd.txt`, `-verify.txt` and the guide's step 2 rule:
  - Drop a row if DPD agrees with the text.
  - If DPD is silent, lower the confidence or put `DPD lookup` in Suggested.
  - Fix the excerpts that failed.

  - 2026-11-14: status `NEED:` lines revised by the main session (none left). Slice 1 done → `pat-fresh-1.md` (125 rows). Slice 2 done → `pat-fresh-2.md` (94 rows; 93 after the main session dropped `2458 B` during slice 3). Slice 3 done → `pat-fresh-3.md` (123 rows; 121 after two rows were dropped during the slice 4 review). Slice 4 done → `pat-fresh-4.md` (113 rows). Slice 5 done → `pat-fresh-5.md` (119 rows of 154). Slice 6 done → `pat-fresh-6.md` (112 rows of 137; the main session reversed row 5956 to follow DPD). Slice 7 done → `pat-fresh-7.md` (100 rows of 122). Verify passed 2026-11-14: 7 final files, 783 rows, no `NEED:` in the status files. Open for 5.1: `pat-fresh-7-verify.txt` counted 121 of 122 candidates; check that the slice 7 OK count equals 100.

  Save the final rows as `scratch/pat-fresh-<n>.md`. Revise the `pat-status-*.md` lines that had a `NEED:` lemma, using the new DPD output.
  → verify: there are 7 final files, and no `NEED:` remains in the status files.

## Phase 5 — Pat: merge and write — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 5.1 Run `verify_rows.py data` on all of `scratch/pat-fresh-<n>.md` (not on the `-cand` files). If any row fails, list the failures for the owner and stop. Do not fix them by script.
  - Done 2026-11-14 (Fast, Sonnet). 7 runs, all exit 0, FAIL 0; outputs in `scratch/pat-final-verify-<n>.txt`. OK counts count excerpt fragments, not rows (OK 136/104/130/113/119/112/99 for 125/93/121/113/119/112/100 rows). The script skips fragments under 3 characters: slice 7 row `AS` (TSV 6752) and slice 1 rows `8` … `e` (631, 633) and `PA ` (226). All three were checked by hand with `sed -n` against the TSV and agree. This resolves the 121/122 question.
  → verify: the command exits 0.
- [x] 5.2 Write `scratch/pat-merge.toml`:
  - `out = "pat-fresh.md"`
  - `mid = "pat-mid.md"` (3 lines: method and date)
  - `slices` = the 7 files, labelled by rule range

  Run `uv run python kamma/audit/scripts/merge_audit.py kamma/audit/scratch/pat-merge.toml`, then `verify_rows.py data kamma/audit/scratch/pat-fresh.md`.
  - Done 2026-11-14 (Fast, Sonnet). `pat-merge.toml`, `pat-mid.md`, `pat-fresh.md` written. Merge: 783 rows, `skipped rows: none`; verify OK 813 FAIL 0. Per category A 115, B 111, C 73, D 92, E 93, F 261, G 0, H 30, I 8; conf ≥ 8: 220.
  → verify: both exit 0, and the merge reports no skipped rows.
- [x] 5.3 Write `temp/recheck/apply_status.py <old file> <status files…> [--fresh <merged file>]`. It must:
  - back up the old file to `scratch/<name>-old-backup.md`
  - append ` — **re-check: <status>**` to bullet lines
  - add a `Re-check` cell to table lines (`Re-check` in the header, `---` in the separator)
  - append `## Fresh look (<date>)` followed by the merged content
  - exit non-zero, and write nothing, if a status line points at a line that is not a finding, or if the finding count would change

  Run it on `kamma/audit/pat-audit/pat-audit-tsv.md`.
  → verify:
  - `grep -c 're-check:'` returns 206.
  - `git diff kamma/audit/pat-audit/pat-audit-tsv.md` shows only the added markers and the appended section, and the owner's earlier edits are still there.
  - `git status --short docs data` is empty.
  - Done 2026-11-14 (Fast, Sonnet). `temp/recheck/apply_status.py` written (ruff, pyright, pyrefly clean; smoke-tested on a fixture with bullets, a table, and the three refusal cases). Run on `pat-audit-tsv.md` with `--bullet-re '^- TSV' --expect 206`. 206 `re-check:` markers on 206 `- TSV` bullets; the first 528 lines are identical to the backup once the markers are stripped; 848 lines appended (`## Fresh look (2026-11-14)`, merged headings demoted one level); `git status --short docs data` empty. Backup: `scratch/pat-old-backup.md`. Script usage for Phase 10: `uv run python temp/recheck/apply_status.py <old file> <status files…> --bullet-re <regex> --backup <path> [--fresh <merged>] [--expect N]`; table rows in a table that has any status must all have a status; legend tables with none stay untouched.
- [x] 5.4 Phase check. Record in `STATE.md` the count for each status and the number of fresh rows per category. Announce them to the owner.
  - Done 2026-11-14. Statuses: keep 80, adjust 97, drop 19, gone 2, undecided 8 (= 206; `owner-reviewed` unused, the 6 owner-open items are `undecided`). Fresh rows: A 115, B 111, C 73, D 92, E 93, F 261, G 0, H 30, I 8 (= 783); conf ≥ 8: 220.
  → verify: the status counts in `STATE.md` add up to 206, and the per-category fresh counts add up to the fresh-row total.

## Phase 6 — Sutta and sbs-per: mechanical prep — *Fast*

- [x] 6.1 Write `temp/recheck/check_sutta.py`.
  - Map the short locations to paths:
    - `22-94` → `sn-22/22-94.md`
    - `35-…` → `sn-35/`
    - `56-…` → `sn-56/`
    - `mn107` → `mn-107-ganakamoggallanasuttam.md`
    - a bare `:N` inherits the last file named
  - Check every table row and bullet in `kamma/audit/sutta-audit/sutta-audit.md` that names a location.
  - Write `scratch/sutta-mech.tsv`.
  - Pre-mark as `drop: owner pattern`: the "178 non-present verbs `+ ti`" bullet and the `ger`/`abs` label bullet.
  - Pre-mark as `undecided`: the bullets under Convention drift, Label vocabulary and Recommendation.
  - Done 2026-11-14 (Fast, Sonnet). `temp/recheck/check_sutta.py` → `scratch/sutta-mech.tsv` (same columns as `pat-mech.tsv`). Finding = a leaf list item or a data row of the five finding tables between `## Format findings` and `## Remaining work`: 205 (73 rows + 132 leaves). Parent bullets with sub-bullets (lines 41, 67, 72, 76, 175) are not findings. Result: present 128, moved 1, no-excerpt 35, no-location 41, gone 0. Status rule: `present` if ANY excerpt is found within ±2 lines of a cited line (±80 for the Translation findings section, because the cited line is the table start); `gone` if none is found in the cited file. Pre-marked 17: `drop: owner pattern` ×2 (`178 non-present verbs`, the Systematic-inconsistencies `ger`/`abs` bullet); `undecided` ×15 (Convention drift: Compound members, Multi-word cells, Quotes, Capitals; Label vocabulary: Synonyms, Variants, `chaṭṭhī tappurisa` mix, bahubbīhi notation, Construction column, two derivation notations; Recommendation ×5). Sandhi, Headings, Stray characters and the Typos/Impossible/Misspellings/Truncated/Prefix-dropped bullets stay with the judge because they contain plain errors. Checked: five `present` rows by `sed -n` agree; a negative test (two corrupted excerpts in a scratchpad copy) is reported `gone`.
  → verify: the row count equals the number of bullets and table rows with a location. Spot-check 5 `present` and 5 `gone` rows; all agree.
- [x] 6.2 Write `temp/recheck/check_sbs.py` for `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`.
  - Take the file name from the chant heading, and read the columns from the file's own legend.
  - Pre-mark as `undecided`: the Policies table rows and all ⚔ rows.
  - Write `scratch/sbs-mech.tsv`.
  - Done 2026-11-14 (Fast, Sonnet). `temp/recheck/check_sbs.py` → `scratch/sbs-mech.tsv`: 1,137 rows (1,110 chant rows + 27 Policies rows; an independent `grep` finds 1,110 chant rows). Result: present 965, moved 9, no-excerpt 121, gone 15, policy 27. Status rule: ALL tokens (the Word cell plus the backtick spans of Suggestion before the first `→`) must be found within ±2 lines of the cited line. The 15 `gone` rows are mostly descriptive backticks (`POS noun`, `A<br>(or)<br>B`, `than form/feeling/…`), not missing source; the source claims for the four I read (per-16:261, per-27:157, per-39:21–22, per-40:72) hold, so the judge must read the context. Pre-marked 43 `undecided`: 27 Policies rows + 16 ⚔ rows (the two other ⚔ lines are prose in How to use). Rows citing a file are used as the file name from the chant heading line.
  → verify: the row count equals the number of finding rows (table rows minus headers, separators and the legend and policy tables). Spot-check 10 rows.
- [x] 6.3 Context dumps and DPD lookups for both audits, as in 1.2 and 1.3.
  - Write `scratch/sutta-context-<n>.txt`, `sutta-dpd.txt`, `sbs-context-<n>.txt` and `sbs-dpd.txt`.
  - For each source, run `uv run python kamma/audit/scripts/mech_checks.py <source root>` and write the output to `scratch/<name>-mechchecks.txt`.
  - Done 2026-11-14 (Fast, Sonnet). `temp/recheck/prep_context.py <sutta|sbs>`: sutta 188 findings in 3 chunks (70/70/48), 319 lemmas; sbs 1,094 findings in 12 chunks (95 each, last 49), 1,116 lemmas; every lemma has a headword row or a `no headword` line. Context per finding = cited lines ±2, plus the preceding Pāli passage line and the next bold translation line for cited table lines. `mech_checks.py` exit 0 on both; `sutta-mechchecks.txt` 59 lines, `sbs-mechchecks.txt` 160 lines.
  → verify: the context counts equal the 6.1 and 6.2 totals minus the pre-marked rows, and both mechchecks files exist.
- [x] 6.4 Slice dumps.
  - Sutta: group the analysed files (`sn-22/`, `sn-35/`, `sn-56/`) into slices of about 800 lines. Split MN 107 into 3 slices: lines 1–700, 701–1400 and 1401–end.
  - Leave the stubs out of the slices; only their mechchecks output is used. The stubs are `nidana-samyutta-sn-12.md`, the four combined SN 43/45/46/47 files and the three index files.
  - sbs-per: take the files in name order and group them into slices of about 800 lines.
  - For each slice, write `scratch/<name>-slice-<n>.txt`, plus `scratch/<name>-known-<n>.txt` with the old findings that cite those files.
  - Write the slice list to `scratch/<name>-slices.txt`, and mark the MN 107 slices in it.
  - Done 2026-11-14 (Fast, Sonnet). `temp/recheck/dump_slices2.py <sutta|sbs>` (slices of about 800 lines, whole files; `per-19` and the Ṭhanuttamo file, both over 900 lines, are cut at a blank line near the middle). Sutta: 19 slices (16 SN slices on Opus, slices 17–19 = MN 107 lines 1–700 / 701–1400 / 1401–2062 on Fable). sbs: 22 slices on Opus. Besides `-slice-<n>`, `-known-<n>` (the sutta known files also list the 41 no-location GLOBAL findings) and `-slices.txt`, it writes `<name>-mechchecks-<n>.txt` (the mechchecks lines for that slice's files) for task 7.2. The new total is 41 fresh-read slices (the spec said about 45 for all three audits; pat took 7).
  → verify: every non-stub source file appears in exactly one slice list.
- [x] 6.5 Phase check. Update `STATE.md`.
  - Done 2026-11-14. All files exist; `git status --short docs data` is empty. Coverage check by script: sutta 50 of 50 files, sbs 77 of 77, no gap or overlap.
  → verify: all the files exist, and `git status --short docs data` is empty.

## Phase 7 — Sutta and sbs-per: judge and fresh read — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): judging findings and reading Pāḷi analysis

- [x] 7.1 Judge the findings, as in 2.1 (`model: "opus"`), for every `sutta-context-<n>` and `sbs-context-<n>`. Also write `<name>-status-0.md` with the pre-marked rows. The mechchecks output never changes a status; it is only used to raise new rows in 7.2.
  - Done 2026-11-15. `sutta-status-0..3.md` and `sbs-status-0..12.md`, one Opus subagent per chunk with owner approval per batch; each chunk diffed against its context file. Verify passed: sutta 205 lines and sbs 1,137 lines, no duplicates, audit-line sets equal to `-mech.tsv` column 1. Each status file ends with one `NEED:` line for Phases 8 and 9. Two `\|` remain in `sbs-status-1.md` (149, 191); handle them in 10.2.
  → verify: the status lines total the row counts from 6.1 and 6.2, with no duplicates.
- [x] 7.2 Fresh read, as in 2.2, for every sutta slice and every sbs slice.
  - 2026-11-15 owner change: Opus slices may run in parallel batches (first batch: sutta 1–10); one-at-a-time stays for Fable (MN 107) or when close to the limit. In parallel batches each subagent writes its own `scratch/sutta-fresh-<n>-cand.md` and `-lemmas.txt` (Write only to those two files, sources stay read-only); the main session checks them and writes STATE.md.
  - Progress: sutta 1–19 done (899 rows, checks pass; 17–19 on Fable). sbs 1–10 done (598 rows, checks pass; Opus, parallel batch of 10 approved by owner). sbs 11–22 done (811 rows; Opus, parallel batch of 12 approved by owner). Verify passed 2026-11-15: 41 candidate and 41 lemmas files, 2,308 rows, every row 6 cells, every A/B/C row has a lemma (the main session added missing ones). The sbs-17 agent reported 89 rows against 88 in the file; its recount was cut off by the usage limit (see STATE.md).
  - Use `model: "fable"` for the 3 MN 107 slices, and `model: "opus"` for all the others.
  - Also give each subagent the mechchecks lines for its files. It turns the real defects into E, F or G rows.
  - Update `STATE.md` after every slice.
  → verify: there is one candidate file and one lemmas file per slice, and every row has 6 cells.

## Phase 8 — Sutta and sbs-per: candidate lookups — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 8.1 As in 3.1 and 3.2, for both audits (source roots as in the conventions).
  - Done 2026-11-15 (Fast, Sonnet; `temp/recheck/dpd_phase8.py [sutta|sbs]`). 82 files: `-dpd.txt` and `-verify.txt` for 19 sutta and 22 sbs slices. `NEED:` lemmas appended to `sutta-dpd.txt` (95 terms) and `sbs-dpd.txt` (127). Verify: 2 failures, both excerpt-format defects (`sutta-fresh-9-cand.md:49`, `sbs-fresh-1-cand.md:25`); fix in 9.1, not by script. Details in `STATE.md`.
  → verify: there is one `-dpd.txt` and one `-verify.txt` per slice, and the `NEED:` lemmas have been looked up.

## Phase 9 — Sutta and sbs-per: finalise — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): deciding findings against DPD evidence

- [x] 9.1 As in 4.1 (`model: "opus"`), for both audits.
  - 2026-11-15: brief written to `scratch/final-brief.md` (template; same rules as 4.1; each subagent writes only `scratch/<name>-fresh-<n>.md`). Owner approved batch 1 = sutta 1–10 (Opus, parallel, default effort). Batch 1 done 2026-11-15: `sutta-fresh-1..10.md`, 398 rows of 426 candidates, 6 cells per row (details in `STATE.md`). Batch 2 done 2026-11-15 (owner-approved; Opus, parallel, default effort, MN 107 included): `sutta-fresh-11..19.md`, 471 rows of 473; sutta total 869 final rows. Batch 3 done 2026-11-15 (owner-approved; Opus, parallel): `sbs-fresh-1..11.md`, 714 rows from 672 candidates (rule-7 splits). Batch 4 (sbs 12–22, 11 Opus subagents, parallel) approved by the owner, done 2026-11-16: `sbs-fresh-12..22.md`, 732 rows of 811 candidates; sbs total 1,446 final rows; checks pass (details in `STATE.md`). All 41 final files exist. `NEED:` status revision approved by the owner 2026-11-16 and launched: 4 Opus subagents in parallel (sutta 1–3; sbs 1–4, 5–8, 9–12), brief `scratch/need-brief.md`; each rewrites only its own status files; status files backed up to the session scratchpad first. Done 2026-11-16: every status file keeps its audit-line set and order (sutta 205 lines, sbs 1,137), no `NEED:` remains; changed lines per file match the subagent reports (details in `STATE.md`). Verify passed: 41 final files, no `NEED:`.
  → verify: there is one final file per slice, and no `NEED:` remains.

## Phase 10 — Sutta and sbs-per: merge, write, final check — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 10.1 As in 5.1 and 5.2, for each audit. The output files are `sutta-fresh.md` and `sbs-fresh.md`.
  - Done 2026-11-16 (Fast, Sonnet). `verify_rows.py` on all 19 sutta and 22 sbs final files: exit 0, FAIL 0 (`scratch/<name>-final-verify-<n>.txt`). The one "no source file" count in `sbs-fresh-22.md` is its header separator `|---|` (no spaces), not a row. `sutta-merge.toml`, `sutta-mid.md`, `sbs-merge.toml`, `sbs-mid.md` written. Merge: sutta 869 rows (conf ≥ 8: 528; A 240 B 159 C 71 D 145 E 2 F 182 G 0 H 60 I 10), sbs 1,446 rows (conf ≥ 8: 738; A 424 B 63 C 114 D 511 E 65 F 213 G 0 H 56 I 0), `skipped rows: none` for sutta; sbs skipped only `sbs-fresh-22.md:2` (the separator). Verify on the merged files: sutta OK 905, sbs OK 1,485, FAIL 0. The three sbs-11 rows that cite two files were accepted.
  → verify: `verify_rows.py` and `merge_audit.py` exit 0 for both.
- [x] 10.2 Run `apply_status.py` on `sutta-audit.md` and on `sbs-per-analysis-review-by-chant.md`.
  - Done 2026-11-16 (Fast, Sonnet). Script extended first (`--lines-file`; pipes already escaped are no longer escaped again); ruff, pyright, pyrefly clean. Sutta: 205 statuses (132 bullets + 73 table cells), 5 table headers and separators extended. sbs: 1,137 table cells, 77 headers/separators (Source legend table untouched). Both dry-run first. `git diff` modifies lines only by appending (every old line is a prefix of its new line); backups in `scratch/`.
  → verify:
  - In each file, the `re-check:` count plus the `Re-check` cells equals the finding count.
  - `git diff` shows only additions to these two files and to `pat-audit-tsv.md`.
  - `sbs-per-analysis-audit.md` is unchanged.
  - `git status --short docs data` is empty.
- [x] 10.3 Final check. Record in `STATE.md` the count for each status and the fresh-row counts per category, for all three audits, and announce them. Leave `scratch/` in place for the owner's check.
  - Done 2026-11-16. Statuses (keep/adjust/drop/gone/undecided): pat 80/97/19/2/8 = 206; sutta 64/88/21/0/32 = 205; sbs 775/59/58/0/245 = 1,137. Fresh rows: pat 783, sutta 869, sbs 1,446 (per category in `STATE.md`). Smoke gate: no project test suite covers these audit files; checks run were the count/prefix script, `verify_rows.py` on the merged files, and `git status --short docs data` (empty). Awaiting the owner's check.
  → verify: the counts add up, and every task is `[x]`.
