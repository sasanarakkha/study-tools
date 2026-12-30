# Plan: apply the last Pātimokkha sheet comments, then retire the sheet

**GitHub issue:** [#31](https://github.com/sasanarakkha/study-tools/issues/31). Read `spec.md` first; it has the file format, row matching and parsing facts.

**Do not start before the owner says the last 2 classes are finished.**

## Architecture Decisions

- **Logged-in `.xlsx`, not the Drive API:** it gives exact cells and the resolved flag without any login setup, and the sheet is being retired, so this runs once.
- **One-time script:** goes to `scripts/archive/` after use.
- **Script collects, people decide:** comments are free text, so the script never edits the TSV.
- **Exact old → new list as the handover:** the Fast model applies it without interpreting comments.
- **Sheet removed last:** it stays until the new links are live.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Collect | Fast | Mechanical extraction and lookups |
| 2 Discuss | Pro | Judging each comment with the owner; no data edits |
| 3 Apply | Fast | Applying an exact approved list |
| 4 Retire and close | Fast | Link edits and checks |

## Phase 1 — Collect — *Fast*

- [ ] Owner: after the last class, download the sheet while logged in (File → Download → Microsoft Excel) to `temp/patimokkha_comments.xlsx`. Keep the file: it is the only record of the comments once the sheet is gone.
  → verify: the file contains `xl/threadedComments/threadedComment1.xml`.
- [ ] Write `scripts/extract_sheet_comments.py` (one-sentence purpose at the top, output through `tools.printer`). It writes `worklist.md` in this thread folder: each open comment with its replies, cell, column name, rule, the TSV row, and the cell's value at the freeze (`8bbc16bb`) and now; then every cell edited directly in the sheet.
  → verify: the open count matches the website or the difference is explained; every commented row is matched by its frozen content; all Pre-Completion Validation commands in `AGENTS.md` pass, with a small pytest for open/resolved filtering, replies and column mapping.
- [ ] Add the DPD entry (`uv run python kamma/edits/scripts/dpd_lookup.py <lemma>`) to each comment on grammar, root, construction or meaning.
  → verify: each such comment has a DPD entry or "not found".
- [ ] Phase check: worklist entries = open comments in the file, plus every direct edit.
  → verify: the comment counts and the number of direct edits are recorded here.

## Phase 2 — Discuss — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): judging each comment with the owner

- [ ] Go through the worklist with the owner. In `decisions.md` in this thread folder, record for each comment: rule, `pali` cell, column, exact old text, exact new text; or "no change" with a reason. Point out where a comment would replace a later fix of ours.
  → verify: every open comment and every direct edit appears once; no two edits touch the same cell; nothing is left for the Fast model to interpret.
- [ ] Owner approves `decisions.md`.
  → verify: the approval and its date are recorded in `decisions.md`.

## Phase 3 — Apply — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [ ] Apply `decisions.md` to `data/patimokkha_word_by_word.tsv` with the `edit-all` skill: cell edits first, row insertions last. If an old text doesn't match, stop and report it. Then run `bash scripts/pat_preprocessing.sh`.
  → verify: `git diff data/ docs/` shows only the approved changes.
- [ ] Move the script to `scripts/archive/` and keep its test working.
  → verify: its test passes from the new location.
- [ ] Phase check.
  → verify: `uv run python scripts/verify_key.py` exits 0; `uv run pytest tests/test_patimokkha_generation.py tests/test_patimokkha_english.py -v` passes.

## Phase 4 — Retire the sheet and close — *Fast*

- [ ] In `docs/5-anki/2-patimokkha/1-patimokkha-word-by-word.md` and `docs/6-pali-class/2-patimokkha-class.md`, point the sheet links to the website pages and send corrections to the feedback form; keep all other content. Propose the `kamma/tech.md` change ("the Google Sheet is frozen" → retired) and wait for the owner's yes.
  → verify: searching `docs/` for the sheet ID finds nothing; the new links open in a local site build.
- [ ] Left for `/kamma:4-finalize`, after review: commit the TSV and pages together with `#31` in the message, archive the thread, post a summary on #31 and close it.
  → verify: #31 shows as closed.
- [ ] Owner: remove the sheet once the new links are live on the website and `temp/patimokkha_comments.xlsx` is stored somewhere permanent (`temp/` is not a safe place).
  → verify: the owner confirms.

## Trial run, 2026-12-22 (replaced by the final download)

- **Already in the TSV:** E6069, C6113.
- **Clear enough to propose:** C6099, I6103, C6107, E6117, H6117, C6125, Q6130, C6139, C6150, H6154, H6156, I6156, C6160, C6170, N6175, C6189, C6219, C6235, C6277, C6291. C6107 and C6139 would replace later fixes of ours.
- **Questions for the owner in Phase 2:**
  - A1 "remove brakets": all translations or only the commented ones? Only `[ ]`, or `( )` too?
  - N5955 `sakkaccaṃ` "kacca": construction `sat + kacca + aṃ`?
  - N6092 `nātimahantaṃ` "root": which root?
  - H6102 `parimaṇḍalaṃ 2` "keep 2": keep only the second meaning, "round"?
  - C6130 `sabbahatthaṃ` "separate": split into `sabbaṃ hatthaṃ`, with `sabbahatthaṃ` as the variant (Q6130)?
  - I6135 `pakkhipissāmi` "lit": add which literal meaning?
  - C6181 SE 47 "missing sentences": the full Pāli row before the rule number, which the audit also reports missing?
  - N6273 `thālakaṃ` "add": add the missing construction?
  - C6292 "here": only a bookmark?
