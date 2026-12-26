# Overview: what the 8 dpd-pali-courses commits of 2026-11-26 mean for study-tools

**Created:** 2026-11-26 · **Revised:** 2026-11-27, re-checked against the whole picture and changed to the owner's rule: **link, don't copy**
**Read this first.** It explains why there are six handoffs (two of them started in dpd-pali-courses), the order to run them in, and how to run each one (kamma thread or kamma-quick).

## Sources read

Commits in `../../dpd-pali-courses` (oldest first):

| Commit | What it did | Matters here because |
| --- | --- | --- |
| `5076c9f5` | Added `sbs_sync.py`: search, check and edit the SBS table in dpd-db. Added the SBS-sync rule and the "word gloss vs sentence translation" rule to the audits | The SBS table also holds **this repo's** sentences (see below) |
| `d01f73c1` | Course footnotes, vocab exports | Nothing |
| `f762bea8` | `dpd_lookup.py` lists every headword the DPD `lookup` table gives for an inflected form | It reached this repo through the symlink, but the script has since moved (see `6fcf6a75`) |
| `ffa1b5a0` | DPD example-sentence matching (`example_coverage` / `example_matches`, 0.80 / 4 words), `dpd_lookup.py --sentence`, `EXAMPLE-CONFLICT` in the courses' `verify_key.py --dpd`, the **owner rule** in the shared audit guide, and the applied verdicts | The owner rule already applies here through the shared `audit-guide.md`, but nothing here checks it |
| `beb9af44`, `cd79dad4` | Vocab exports | Nothing |
| `e44bf98d` | One-time sync of old SBS ↔ key mismatches (1257 DB commands): RULE/JUDGE gather, Pro verdicts, one owner gate | The model for handoff 5 |
| `6fcf6a75` | `kamma/edits/guide.md` and a local `edit-all` skill. **Moved `dpd_lookup.py` and `sbs_sync.py` to `kamma/edits/scripts/`.** Added the "no line numbers in lasting documents" rule | **Breaks this repo**; the model for handoff 6 |

Archived threads read: `kamma/archive/20261126_dpd_example_match`, `20261126_sbs_sync_preexisting` and `20261126_course_edit_skill`. The course-edit spec says outright, in "Cross-repo breakage is accepted", that a later study-tools thread fixes the links.

## Facts checked in this repo (2026-11-26/27)

- **The link to `dpd_lookup.py` is broken.**
  - `kamma/audit/scripts` is a symlink to `dpd-pali-courses/kamma/audit/scripts/`, which no longer has `dpd_lookup.py`. Running it fails with `can't open file`.
  - AGENTS.md, `kamma/audit/prompt.md` (untracked, the owner's) and `kamma/draft/key-link-test.md` still name the old path.
  - The shared `audit-guide.md` now says `kamma/edits/scripts/dpd_lookup.py`, a path this repo lacks.
- **The SBS table holds this repo's data.**
  - Groups:
    - `sbs_1`/`sbs_2` for the chants of `sbs-per-analysis/` (3 559 + 426 rows);
    - `discourses_*` for the suttas (3 773 rows, 162 sources).
  - `pat_*` is **not** this repo's data (owner, 2026-11-27): those columns belong to something else. Never compare or sync them from here.
  - Neither group has a translation column. Only the Pāli example, the source, the headword the row sits on, and the chant titles can drift.
- **Sutta tables carry DPD ids.** The `ID` column is the DPD headword id = `sbs.id` (e.g. `20715 | kallaṃ`, SN22.59).
- **Five sutta files are stubs** (checked 2026-11-27): `nidana-samyutta-sn-12.md`, `asankhata-samyutta-sn-43.md`, `maggasamyutta-samyutta-sn-45.md`, `bojjhangasamyutta-samyutta-sn-46.md` and `satipatthana-samyutta-sn-47.md` hold the Pāli text plus `ID` + word lists, with POS/Grammar/English empty. Their analysis is future work, not an error. `mn-107` is partly analysed (118 of 1448 rows have an empty POS). A stub row (POS, Grammar and English all empty) has nothing to check or sync. Every handoff that reads sutta tables must skip such rows or pair them by `ID` only.
- **The Pātimokkha TSV is the single source.** `data/patimokkha_word_by_word.tsv` generates the `bhikkhu-patimokkha/` pages, and dpd-db reads it directly for the Anki export (`pat_for_anki.py`). A Pātimokkha change is complete when the TSV is edited and the pages are regenerated; there is no SBS sync for it.
- **Four audit-apply commits came before any SBS or DPD-example rule:** `a5a64aef` (22:38 on 11-25), then `2b258083`, `c3abb294` and `082cd756` (11:00–11:23 on 11-26). They changed thousands of table lines. `sbs_sync.py` only appeared at 13:46 on 11-26.
- **This repo's `scripts/verify_key.py` is an adapted fork of the courses' `verify_key.py`, and neither file says so** (measured 2026-11-27).
  - Of 36 shared top-level names, 7 are byte-identical and 29 have diverged. 13 names exist only here and 16 only there.
  - The courses file also copies the example matcher from `sbs_sync.py` (marked "twin").
  - So copied code already exists in three places and is drifting.
- **Plain symlinks are enough, for running and for importing.** The owner works locally only, and the `audit-guide.md` / `kamma/audit/scripts` links already work.
  - A folder link `kamma/edits/scripts` (the twin of `kamma/audit/scripts`) makes the audit guide's commands run.
  - The same folder link is enough for **importing**: the editable install puts the repo root on the import path, so `from kamma.edits.scripts.sbs_sync import …` works from any folder (namespace package, no `__init__.py`). The same line works in dpd-pali-courses. Tested 2026-11-27 in this repo: pyright resolves it and its negative control fails; pyrefly does not check it either way.
  - Handoff 1 also added a file link `scripts/sbs_sync.py` for `from scripts.sbs_sync import …`. It is redundant, and handoff 2 removes it.
  - No `pyproject.toml` change is needed.
- **The courses one-off sync script (`sbs_preexisting.py`) is local-only.** It sits in their gitignored `kamma/audit/scratch/`. It is tied to course keys and loads `sbs_sync` by path with `importlib`.
- **The courses `tests/` folder is gitignored; this repo's is tracked.**
- `kamma/draft/key-link-test.md` looks used up by `a5a64aef`, and `verify_key.py` exits 0. `check_sutta_links.py` was not run (it needs the network).

## The big picture

The courses repo built four things in one day:
1. an SBS sync tool;
2. the DPD-example rule;
3. a one-time sync of the old drift;
4. one edit guide.

This repo has the same data dependencies but got none of the four, and it applied four large audits first.

The second picture is **ownership**. Every tool and rule this repo needs already exists in dpd-pali-courses: the DPD lookup, the SBS commands and pairing, the example matcher, the DPD-check layer, the edit rules and the skill. The owner's rule: **whatever both repos need lives once, in dpd-pali-courses, and is plainly symlinked into study-tools** (local machine only, as `kamma/audit/` already is). Each repo keeps locally only what is specific to its own files. Both repos may be changed to get there.

| Shared, one home in dpd-pali-courses | Local in each repo |
| --- | --- |
| `sbs_sync.py` (with a reusable `compare` / `load_rows` / `--since`), `dpd_lookup.py` | the format front ends: how per/sutta/TSV pages or course keys are parsed |
| `dpd_check.py`: one DPD layer (tags, readings, buckets, `EXAMPLE-CONFLICT`) for both verifiers | `verify_key.py` structural checks and parsers; study-tools `sbs_check.py` (+ `META`) |
| `audit-guide.md` + audit scripts (already shared; rules shared with edits, like the DPD example rule, move to `common.md` and the audit guide links there) | the audits themselves |
| `kamma/edits/common.md` (repo-neutral edit rules and procedure, incl. the DPD example rule), `learnings.md`, `improvements.md` | `kamma/edits/guide.md`: scope, places, steps with this repo's commands; `.claude/skills/edit-all` (one line: read `guide.md`); `handoff.md`, `history/`, `backups/` |

A local adaptation is allowed only where it cannot be avoided, and then both files name each other ("change both"). After handoffs 2 and 6, no such pair should be left except the one-off sync script, which is archived after use.

The order:

1. Make the tools reachable by symlink (otherwise every later step fails).
2. Build the shared core in dpd-pali-courses and switch both verifiers to it. Study-tools gets `EXAMPLE-CONFLICT` from it.
3. Re-judge this repo's applied rows and pending audit rows with the DPD-example rule. A row reverted here must not then be synced to SBS in its wrong form.
4. Build the SBS check here as a thin front end on the shared pairing.
5. Run the one-time SBS sync.
6. Split the edit guide into a shared common part and a local part; add this repo's one-line skill.

**Until 3 and 5 are done, every applied audit row adds drift that has to be undone later.** Recommendation: pause the `kamma/audit/prompt.md` audit applications until handoff 5 is done, or at least until handoff 3.

## Handoffs

| # | File | Started in | What | Run with | Why that tool |
| --- | --- | --- | --- | --- | --- |
| 1 | `1-fix-moved-script-links.md` | study-tools | Folder symlink `kamma/edits/scripts` (like `kamma/audit/scripts`) + file symlink `scripts/sbs_sync.py` for imports, references, the shared-home principle in AGENTS.md, `.gitignore` lines | **`/kamma:quick`** | Small, mechanical, checked by running and importing |
| 2 | `2-courses-shared-core.md` | **dpd-pali-courses** (edits both) | `sbs_sync` split (`load_rows`, `compare`, `--since` helpers, optional `backup`); new shared `dpd_check.py` (union of both DPD layers); both verifiers become front ends; study-tools gets `Row.sentence` + `EXAMPLE-CONFLICT`; byte-identical proofs in both repos | **kamma thread** | An architecture decision (core vs local table, owner gate) and a refactor across two repos with diverged code. Too big for quick |
| 3 | `3-dpd-example-rule.md` | study-tools | Calibration on this repo's data; re-judge the four applied commits and the pending audit rows; Pro verdicts; apply | **kamma thread** | Data work with Pro verdicts and an owner gate before `docs/` changes |
| 4 | `4-sbs-check-study-tools.md` | study-tools | Read-only `scripts/sbs_check.py`: shared `compare` / `load_rows` / `--since`, `verify_key.py` parsers, plus `META` | **kamma thread** | Design decisions (per pairing, NO-SBS limit), tests, real-data regression |
| 5 | `5-sbs-sync-preexisting.md` | study-tools (writes dpd.db) | One-time sync: gather, Pro verdicts, owner approval, backup, apply, sweep | **kamma thread** (Pro for verdicts) | Many DB writes behind one owner gate |
| 6 | `6-edit-guide.md` | **dpd-pali-courses** (edits both) | Split the courses guide into shared `common.md` + local `guide.md`; DPD example rule moves into `common.md`, audit guide links there; shared learnings/improvements; study-tools local guide + local one-line `edit-all` skill | **kamma thread** (light, no EGM) | Moves rules across two repos; needs coverage tables |

**Dependencies:**
- 1 is done (`acf0c7f9`). Handoff 2's study-tools part needs its `kamma/edits/scripts` folder link.
- 3 and 4 both need 2 and can run in parallel: 3 is data work, 4 is a front end.
- 5 needs 3 and 4.
- 6 comes last, or after 2 if the owner wants the guide sooner; 3–5 then update it.

**What changed in the revisions of 2026-11-27:**
- **Plain symlinks.** Handoff 1 had proposed a `pyproject.toml` packaging setting. The owner asked for plain symlinks, as for `kamma/audit/`, so it now uses a folder link plus a file link, `scripts/sbs_sync.py`. Later the same day the file link proved redundant: shared code is imported as `kamma.edits.scripts.<module>` through the folder link, and handoff 2 removes the file link.
- **No SBS sync for the Pātimokkha.** The owner clarified that `sbs.pat_*` is not this repo's data; the TSV is the single source (pages and Anki). Handoffs 4, 5 and 6 no longer include `pat`.
- **Shared core instead of fork notes.** The owner asked that common code have one home. Handoff 2 changed from "small courses changes + fork notes" to a real shared `dpd_check.py`, so the two verifiers stop being a fork. The tool work moved out of handoff 3, which is now data only, and 3 and 4 can run in parallel again.
- **Shared guide.** Handoff 6: `common.md`, learnings and improvements shared from dpd-pali-courses; the DPD example rule lives in `common.md` and the audit guide links to it; each repo keeps a local one-line `edit-all` skill.

## Not covered by any handoff (owner may decide)

- **Stale audit line numbers.** The four apply commits moved the lines cited in the three open audits. Handoffs 3 and 5 locate rows by their `Current` excerpt, so they don't depend on this.
- **`kamma/draft/key-link-test.md`**: an owner-gated optional task in handoff 1.
- **Untracked file present before this work: `kamma/audit/prompt.md`** (the owner's). No handoff edits it. Handoff 1 reports the stale path in it, and handoff 6 asks whether it becomes part of the guide.
