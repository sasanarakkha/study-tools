# Handoff 4: SBS check for chants and suttas

**Implemented:** study-tools `e2b22da3`, dpd-pali-courses `28b5bf76` (thread `20261127_sbs_check`, 2026-11-27).

**Created:** 2026-11-26 · **Revised:** 2026-11-27 (a local front end only: the shared core from handoff 2 does the pairing; reuse `verify_key.py`'s parsers) · **Run with:** kamma thread (`/kamma:1-plan`) · **Order:** after handoffs 1 and 2; can run in parallel with handoff 3; before handoff 5
**Model to copy:** `sbs_sync.py check` (`../../dpd-pali-courses/kamma/edits/scripts/sbs_sync.py`, functions `parse_key`, `check_key` → after handoff 2: `load_rows`, `compare`), commit `5076c9f5`
**Background:** `kamma/draft/0-overview.md`

## Problem

The SBS table in dpd-db feeds the Anki decks and other exports. It holds this repo's sentences in two column groups (verified 2026-11-26):

| Group (`--group`) | Columns | This repo's source | Filled rows |
| --- | --- | --- | --- |
| `sbs_1`, `sbs_2` | `sbs_source_N`, `sbs_sutta_N`, `sbs_example_N`, `sbs_chant_pali_N`, `sbs_chant_eng_N`, `sbs_chapter_N` | `docs/6-pali-class/sbs-per-analysis/per-*.md` | 3 559 / 426 |
| `discourses` | `discourses_source`, `discourses_sutta`, `discourses_example` | `docs/6-pali-class/suttas/**` | 3 773 (162 sources) |

**Not the Pātimokkha** (owner, 2026-11-27). The SBS `pat_*` columns are not this repo's data. `data/patimokkha_word_by_word.tsv` is the single source: it generates the `bhikkhu-patimokkha/` pages, and dpd-db reads it directly for Anki. So there is nothing to check against SBS for it, and this script must never read `pat_*`.

`sbs_sync.py` can already `show` / `find` / `replace` / `set` / `move` / `clear` / `restore` on any of these groups (`--group`). Only `check` is limited: it parses course key files (`class_*` group) and nothing else. So nothing can tell whether this repo and SBS agree. Four large audit-apply commits (see the overview) have certainly put them out of step.

## Design: only the study-tools-specific parts are new code

| Part | Where it comes from | New code here? |
| --- | --- | --- |
| Pairing + PALI / POS / ORPHAN / NO-SBS issues, DPD-example flag on POS | `sbs_sync.compare()` (handoff 2), imported | no |
| Loading SBS rows of a group/source | `sbs_sync.load_rows()` (handoff 2), imported | no |
| `norm`, `pos_ok`, `connect`, `GROUPS`, `_ikey` | `sbs_sync`, imported | no |
| Reading tables, the Pāli sentence, sutta `ID` | `scripts/verify_key.py` `read_doc` / `page_rows` with `Row.sentence` and `Row.headword_ids` (handoff 2), imported as `scripts.verify_key` | no |
| Source label of per/sutta pages (`SN22.59`, chant) | not built by handoff 2 (deferred here); add it to `verify_key.py`'s `page_rows`, with a test there | yes, small |
| Grouping `Row`s into `sbs_sync.Sentence(line, source, pali, translation="", table=[(pāli cell, pos cell)])` | here | yes, small |
| `META` (chant titles, chapter, source spelling) | here: SBS has these columns, the courses do not | yes |
| `--since <rev>` | `sbs_sync.text_at` / `new_since` (handoff 2), imported | no |

If handoff 2's split was not done, **stop and ask the owner**. Do not copy `check_key`'s pairing.

A new parser for the per/sutta/TSV formats would be a second parser for the same files next to `verify_key.py`. Extend `verify_key.py`'s parser if it lacks something (e.g. the per chant titles), and give it a test there.

## What it should do

A read-only checker `scripts/sbs_check.py`:
- in this repo's normal script place, registered in README.md;
- starts with a one-sentence purpose docstring;
- imports `kamma.edits.scripts.sbs_sync` (through the folder link; handoff 2 removed the redundant `scripts/sbs_sync.py` file link) and `scripts.verify_key`;
- uses no `sys.path` hacks and no `importlib` by path.

```
uv run python scripts/sbs_check.py <path> [--since <rev>] [--only PALI POS META ORPHAN NO-SBS]
```

`<path>` is a per page or a sutta page or folder. The path decides which group is compared. The TSV and the `bhikkhu-patimokkha/` pages are refused with a message (no SBS group). Final flags are decided in the plan.

### Pairing per format (verify by reading real files and real SBS rows first)

- **per:** `sbs_1` and `sbs_2` (a word can be carded twice).
  - Rows are filtered by `sbs_source_N` from the page's link line (`[sn 2.8](…)` → `SN2.8`), or by chant when there is no link.
  - Some pages hold several chants or no source link. Find out how SBS stores those before designing the filter.
- **sutta:** `discourses`, filtered by `discourses_source` from the H1 link (`[SN 22.59](…)` → `SN22.59`).
  - The `ID` cell is the DPD headword id = `sbs.id` when filled, a direct pairing aid.
  - Mind the `---` separator and the full-text block at the top of the page, which has no table.
  - **Stub rows** (POS, Grammar and English all empty; the five stub files, see `0-overview.md`) have no POS or gloss to compare. Skip them, or pair them by `ID` only, so a run over all sutta pages is not swamped by empty-cell issues.

### Issue kinds

There are no translation columns in these groups, so there is no TRANS kind: build each `Sentence` with `translation=""`, and `compare` never gives TRANS (handoff 2 tests that). `compare(sentences, rows, label, scope)` takes a `scope` string for the ORPHAN message (e.g. the source). The kinds that apply:
- `PALI`, `POS` (with ` | DPD example = this sentence: question the text`) and `ORPHAN`: from `compare`, unchanged.
- `NO-SBS`: report only. Most text rows are not carded, so this is noise unless limited, e.g. to sutta rows with a filled `ID` that has no `discourses_*` row. Decide in the plan. If the limit needs a change in `compare`, it belongs in the courses repo (owner gate), not in a wrapper that re-implements it.
- **New `META`:**
  - per: `sbs_chant_pali` / `sbs_chant_eng` / `sbs_chapter` / `sbs_source` against the page's titles/link;
  - sutta: `discourses_source` spelling against the page's source.

### Known `check` limits (from the courses thread)

- The bold word is not always the text's form. SBS may card another inflection under the headword (`abhinanduṃ` / `abhinandi 1`); see the "Not in SBS" rule.
- `<b>`-split rows and spelling variants are not grouped, so a leftover sweep (same source, old value) is needed after any write.
- A word that occurs twice in one sentence is not handled.
- Counts are lower bounds; say so in the output.

## Constraints

- Read-only: `connect(write=False)`. No `--apply` exists in this script.
- **Unify the two DPD-POS maps (deferred here from handoff 2).** `sbs_sync.pos_ok` (with its own `NOUN_POS`, `VERB_POS`, `POS_ALIAS`) and `dpd_check.headword_key_pos` (with `NOUN_POS`, `VERB_POS` that also hold `imperf` and `cs`) map a DPD headword pos to a text POS in two different ways. This script's POS kind relies on `pos_ok`. Make `sbs_sync` use one map from `dpd_check` (or the reverse), in dpd-pali-courses, behind the owner gate. Re-prove the courses outputs: `sbs_sync.py check` on all 29 key files and `verify_key.py --course all --dpd`. Report every changed line and get the owner's yes before accepting it.
- If `compare`, `load_rows` or another shared function needs a change, make it in dpd-pali-courses (allowed by the owner), behind the owner gate, and re-prove that repo's outputs as in handoff 2 → section C. Never work around it locally.
- Tests in `tests/test_sbs_check.py`:
  - use a fixture DB with a few `sbs` + `dpd_headwords` rows, and fixture pages;
  - each test fails for a distinct reason;
  - run by path: `uv run pytest tests/test_sbs_check.py -v`.
  - If `verify_key.py` changes, also run `uv run pytest tests/test_verify_key.py -v`.
- Python gate: ruff check --fix, ruff format, pyright, pyrefly `--min-severity warn`.
- Register the script in README.md (Script Registry) and `kamma/tech.md`.

## How we'll know it's done

- Fixture tests for each kind and each format. One test proves the pairing comes from `sbs_sync.compare`, e.g. by monkeypatching it.
- **Real-data regression run by the agent, not the owner.** The courses lesson: "for CLI/data tools, run the real-data regression before Stop 2".
  - Run over all 77 per pages and all sutta pages.
  - Report counts per kind and per group, and 5 examples per kind spot-checked against the DB.
- Pairing sanity check: for `suttas/sn-22/22-59.md`, sbs 20715 (`kallaṃ`, SN22.59) is paired and gives no issue.
- The counts are written where handoff 5 can quote them as its baseline (the thread's handoff, and `kamma/draft/5-sbs-sync-preexisting.md` → Inputs).

## Out of scope

- Any DB write (handoff 5). Any `docs/` or TSV change.
