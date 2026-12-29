# Plan: share the audit skill with study-tools, one rule system in both repos

**GitHub issue:** none. Related in study-tools: #22, #23, #24 (re-audits after this thread).

Read `spec.md` first. Paths: `C` = `~/Documents/dpd-pali-courses`, `S` = `~/Documents/sasanarakkha/study-tools` (this repo). Run every command from the root of the repo it belongs to. Read `AGENTS.md` of both repos before editing.

## Architecture Decisions

- **One decisions file, linked.** `S/kamma/audit/decisions.md` links to the file in C. A separate file would need the same general decisions twice. Cost: a decision made in S is committed in C, as already with `improvements.md`.
- **One name per unit, used everywhere:** unit file, section in `decisions.md`, row numbers. Names in S: `per-03`; `pubbakicca`, `anumodana`, `post-patimokkha` for the three per pages without a number; `sn22.59`, `mn107`, `sn12` for suttas; `patimokkha`. So `kamma/audit/units/per-03.md`, `## per-03`, row `per-03-01 F`.
- **Courses keep `kamma/audit/classes/`, `## Class N` and `17-03 F`.** Renaming them would touch about 30 files for no gain. `decisions.py` reads whichever of the two folders exists.
- **`## Many classes` keeps its name** and is the section for many units in both repos.
- **General rules live in the shared guides, with a pointer at the old place,** because about 20 open audit rows cite the old place.
- **The skill files stay local** (their descriptions name local folders); the agents have no paths and are linked.
- **No list of exceptions for old notation (R7).**
- **Not built:** a script that converts notation. That is the first job of the re-audit (`kamma/drafts/sandhi-comp-parts-marking.md`).

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 | Fast | Sonnet | Rename, links, small script changes with tests |
| 2 | Pro | Opus | Wording of shared rules, comparing policies with decisions, trial audit |
| 3 | Fast | Sonnet | README and AGENTS text, reference sweep, final checks |

## Phase 1 — Names, links and scripts — *Fast*

- [x] 1.1 Record the start state in this file: `git status --short` and `git rev-parse --short HEAD` of both repos. Files that are already changed belong to someone else: do not touch or stage them, and tell the owner if one of them is needed here.
  → verify: both outputs stand under this task.
  - S (`62c51be8`): ` D kamma/drafts/org-7-open-audits.md` (this thread), `?? kamma/drafts/project-audit-leftovers.md` (another session), `?? kamma/threads/20261228_shared_audit_skill/`.
  - C (`7a24f9e3`), all another session's, do not touch: ` M kamma/archive/20261227_project_audit_fixes/plan.md`, ` M kamma/drafts/project-audit-leftovers.md`, `?? tests/test_npc3_check.py`.
  - Baseline: C `test_decisions.py` 33 passed, `decisions.py check` ok; S `test_verify_key.py` + `test_sbs_check.py` 124 passed, `verify_key.py` exit 0 (output in `temp/verify_key_before.txt`).
- [x] 1.2 **C: rename the skill.** `git mv .claude/skills/course-audit .claude/skills/audit`; `name: audit` in its SKILL.md. Replace "course-audit skill" with "audit skill" in `.claude/agents/audit-reader.md` and `audit-checker.md`, and "course material" with "source material" in the first one, so both fit both repos. Replace the name in `AGENTS.md`, `README.md`, `kamma/tech.md`, `kamma/audit/guide.md` and the header of `kamma/edits/improvements.md`. Replace the ignored link `.opencode/skills/course-audit` with `.opencode/skills/audit`.
  → verify: in C, `grep -rn 'course-audit' .claude AGENTS.md README.md kamma/tech.md kamma/audit/*.md kamma/edits/*.md` shows only the study-tools line of `improvements.md` (removed in 3.2); `ls -L .opencode/skills/audit/SKILL.md` works.
- [x] 1.3 **C: `kamma/edits/scripts/decisions.py`**, tests first in `tests/test_decisions.py`:
  - folder: `kamma/audit/classes` if it exists, otherwise `kamma/audit/units`
  - section to file: `Class N` → `class_NN.md` (as now), any other section → `<section>.md`, `Many classes` → all unit files (never `index.md`)
  - open rows: also numbers like `per-03-01 F` and `sn22.59-01 F`; `per-03` must not match `per-30`
  - stale notes: skip a section that has no unit file in this repo; skip `Many classes` when `decisions.md` is a link, because those notes belong to the courses
  - correct the docstring (one file for both repos)
  → verify: the new tests fail before the change and pass after it: `uv run pytest tests/test_decisions.py -v`; `uv run python kamma/edits/scripts/decisions.py check` still exits 0; ruff check, ruff format, pyright and pyrefly pass for both files.
- [x] 1.4 **S: git and links.** In `.gitignore` replace the line `.claude` with `.claude/*`, `!.claude/skills/`, `!.claude/agents/`. Create the links:
  - `.claude/agents/audit-reader.md` and `audit-checker.md` → `../../../../dpd-pali-courses/.claude/agents/<name>`
  - `kamma/audit/decisions.md` → `../../../../dpd-pali-courses/kamma/audit/decisions.md`
  - `.opencode/skills/audit` → `../../.claude/skills/audit` (ignored, local)
  Create `.claude/skills/audit/SKILL.md`: same body as in C; the description names `docs/6-pali-class/sbs-per-analysis`, `docs/6-pali-class/suttas`, `data/patimokkha_word_by_word.tsv` and `kamma/audit/units`, and says "one unit or all units" and "one unit or in bulk".
  → verify: `find . -type l -not -path './.venv/*' ! -exec test -e {} \; -print` prints nothing; `git status --short --untracked-files=all .claude` lists the two skills and two agents but not `settings.local.json`; `uv run python kamma/edits/scripts/decisions.py find natthi` prints the decision on `n'atthi`; `… check` exits 0.
- [x] 1.5 **S: `scripts/verify_key.py`.** `clean_word` removes the hyphens of a part (`na-`, `-atthi`, `--cariyassa`, `x---`) and a trailing `[ca]`. A cell that is only `-` keeps its result of today. Tests in `tests/test_verify_key.py`, one per form.
  → verify: the new tests fail before and pass after; `uv run python scripts/verify_key.py` exits 0 with the same counts as before the change; the four Python checks pass.
  - Done. The default run has the same counts. The `--dpd` run now looks up hyphenated parts, as intended, so its per counts changed (IMPOSSIBLE 72→76, NOT-FOUND 33→46, EXAMPLE-CONFLICT 112→122, SKIPPED 2176→2010); sutta, pat and tsv are unchanged.
- [x] 1.6 **S: `scripts/generate_docx.py`.** Copy `HYPHEN_RUN_RE` and `escape_part_hyphens` from `C/scripts/generate_docx.py`, called at the same step (after stacked cells, before links). Copy its test into a new `tests/test_generate_docx.py`.
  → verify: the test passes; a DOCX made in `temp/` from a small table with `brahma--` and `---samudaya` contains these strings unchanged; the four Python checks pass.
- [x] 1.7 **Read-only check of the TSV path.** Does `scripts/generate_patimokkha.py` keep `sammā-` / `-sambuddhassa` from the `pali` column, and does the Anki export in dpd-db (`scripts/export/sbs_anki_deck_config.py` and its callers) depend on the `- ` prefix? Use a copy of the TSV in `temp/`. Change nothing in dpd-db.
  → verify: the answer stands under this task, with file and function. If something depends on the prefix, add it to Leftovers.
  - Generator: yes, it keeps them. Run on a `temp/` copy of the TSV, `scripts/generate_patimokkha.py` (`load_data`, `generate_rule_page`, `strip_anki_number`) wrote `| sammā- |` and `| -sambuddhassa |` unchanged.
  - Anki: no code reads the `- ` syntax (`dpd-db/scripts/work_with_csv/pat_for_anki.py` → `_filter_input_rows` takes the whole `pali` cell). But `scripts/export/sbs_anki_updater.py` → `update_from_csv` and `delete_stale_csv_notes` key each note on the whole cell, so a changed cell means a new note and the old one deleted (see Leftovers).
- [x] 1.8 **Phase check.**
  → verify: in C `uv run pytest tests/test_decisions.py -v`, in S `uv run pytest tests/test_verify_key.py tests/test_generate_docx.py tests/test_sbs_check.py -v`: all pass. `git diff --stat` in both repos shows only files named in this phase.
  - Done 2026-12-28: C 42 passed, S 135 passed, no broken link in S, only files of this phase changed (plus those noted in 1.1). **Phase 1 complete; Phase 2 is Pro (Opus).** Nothing committed.

## Phase 2 — Shared rules, local guides, policies, trial — *Pro*

- [x] 2.1 **C: `kamma/edits/common.md`.**
  - First paragraph: the list of shared files also names `kamma/audit/decisions.md`, `audit-guide.md`, the audit scripts and the two agents.
  - New first rule, **Rules win over the pages (owner rule)**: the three points of spec → What it should do, item 4.
  - New rule, **Which key style (owner rule)**: pali-class pages follow the IPC keys where BPC and IPC differ, with the table of the spec in short form; exception: each page keeps its columns.
  - Move here from `kamma/edits/guide.md`: "Apostrophe inside a compound", "Sandhi apostrophes, IPC" (the key part, for IPC keys and pali-class pages) and "Prefix + root cells". In `guide.md` each keeps its bold title with "see `common.md` → Rules" and what is only about exercises and courses.
  - Record of decisions: one file for both repos; remove "A repo without this file skips …"; section names of units; which general decisions hold for study-tools.
  - "Supplied words in square brackets": also in the pali-class pages.
  - Spec → Where each rule belongs: M4, M5, M7 come in; L2 and L3 go out to `C/kamma/edits/guide.md`.
  - Maintenance (R9): a new step, **Place of the rules**. Compare the shared guides (`common.md`, `audit-guide.md`) with the local guides and the audit, edit and link rules in `AGENTS.md` of both repos. Look for: a local rule that both repos need, a shared rule that holds for one repo only, a rule that stands twice, a rule that is outdated, two rules that contradict each other. Show the owner one list (rule, now, goes to, why) and move nothing before the answer; leave a pointer where other files cite the old place. The round covers both repos: open improvements, "Noticed" and "Postponed" lines, and index questions of each. Renumber the steps and check the references to them.
  → verify: `git diff` shows that each moved rule is complete in its new place; every "`guide.md` → …" and "`common.md` → …" reference in both repos names a title that exists.
  - Done. The part-notation footnotes (L2) stand in `C/kamma/edits/guide.md` → Part notation, footnotes. New step in Maintenance: 4, Place of the rules; no other file cites the step numbers.
  - Reference check by script over the live guides of both repos: every "`x.md` → title" exists.
- [x] 2.2 **C: `kamma/audit/audit-guide.md`.**
  - Output layouts: "one file per unit" for both repos, with the folder and name of each; "one file per source" stays for other sources (the site audit).
  - Process: a step for the check against all rules in `common.md` and the general decisions; a break of a rule is a finding (F, or its own category), and the same change in many lines is one row in the table "one change in many lines".
  - Row format: unit names as row numbers (`17-03 F`, `per-03-01 F`).
  - Move here from `kamma/audit/guide.md`: "English fixes need no approval" and "Sure E, F and G rows need no approval", with a pointer at the old places.
  - Spec → Where each rule belongs: M3 and M6 come in; L1 and L4 go out to `C/kamma/audit/guide.md` (the study-tools part of L4 goes into 2.4); D1 is deleted.
  → verify: as in 2.1; `grep -n 'per class\|class file' kamma/audit/audit-guide.md` shows only places that mean the courses.
  - Done. The check against the rules is step 3 of Process; the later steps and the references to them are renumbered. "Recurring owner decisions" held only D1, so the section is gone.
- [x] 2.3 **C: head of `kamma/audit/decisions.md`:** one file for both repos, which general rows hold for study-tools, and the command that prints one unit: `awk -v u=per-03 '/^## /{p=($2=="Many"||$2==u)} p' kamma/audit/decisions.md`.
  → verify: the command prints the general section in both repos; `decisions.py check` exits 0 in both.
  - Done. Two rows (`yāvadeva`, apostrophe inside a compound) now cite `common.md`, because study-tools reads them too and its local guide has no such rule. `check` exits 0 in both repos.
- [x] 2.4 **S: `kamma/audit/guide.md`**, with the same headings as in C: start of a run; units and files (table: unit, source, unit file); names of units; checks (`verify_key.py`, `sbs_check.py`, `check_sutta_links.py`, `verify_rows.py docs/6-pali-class` or `data`, `mech_checks.py`); stubs (SN 12, 43, 45, 46, 47: only what is filled in is audited); the Pātimokkha (whole TSV is one unit, read by section of rules; waits for #31); old audits: how a re-audit takes over the open rows of the unit from `sbs-per-audit/` (chant table and "Fresh look"), `sutta-audit/` or `pat-audit/`, decides each against the rules, moves the valid ones to the unit file and deletes all of them from the old file, proven by a count. An old `undecided` that a rule now settles is not asked again.
  → verify: every command in the guide runs; every unit in the table has an existing source; a script finds no per or sutta page without a unit except the named index pages.
  - Done. All commands were run. Script: 55 sutta units and 77 per units, no page without a unit except the three named index pages.
- [x] 2.5 **S: `kamma/audit/units/index.md`**, on the model of `C/kamma/audit/classes/index.md`: how to use, decisions for the owner, units with last audit and last applied, what was not checked. Order of the re-audit: (1) convert the notation (`\#` to hyphens, `ins` to `instr`, persons, `lit:` to `lit.`) by script, with the method of `kamma/drafts/sandhi-comp-parts-marking.md`; (2) suttas (#23), (3) per (#22), (4) Pātimokkha (#24), only after #31. The website audit (#19) is the shortest open one and runs outside this skill.
  → verify: every unit of 2.4 has one line; all links resolve.
  - Done. All links resolve. Two questions were added to the owner's table: 6 (the open points of the parts draft) and 7 (Anki notes, from Leftovers).
- [x] 2.6 **The 27 policies** of `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md` → Policies. Compare each with `common.md`, the general decisions, the IPC keys and `C/docs/generated/abbreviations.md`. In the index: one table "settled" (policy, rule or decision, resulting form) and one "open" (No., question, where, proposal). Note a policy that goes against a rule as settled by the rule (e.g. A5.2 `ins`: the rule says `instr`).
  → verify: 27 different policy names in the two tables together; each settled one cites a rule or decision that `decisions.py find` or `grep` finds.
  - Done: 22 settled, 5 open (D5, D8, BP4, BP5, BP7), 27 different names. The open ones are questions 1 to 5 of the index.
- [x] 2.7 **S: `kamma/edits/guide.md`.** Add, as in C: a row for `kamma/audit/decisions.md` and `kamma/audit/units/` in "Places"; Record of decisions, sections (unit names); Step 2: look for open audit rows in the unit file, or in the old audit if the unit has none; Step 8: record the decision, then remove or correct open rows. Say that edits write the shared notation also on old pages. Correct the first paragraph (linked files).
  → verify: read both local guides side by side: each step in C has its counterpart in S, or a reason why not stands under this task.
  - Done. No counterpart in S, because they are about exercises, classes or lesson pages: exercise sync, `class_extra`, main ↔ Extra, grammar TSV sync, sandhi symbols, footnote numbers, exceptions for words with `na`. New in S: how much of an old page an edit converts (all part rows of the word it touches, not the page).
- [x] 2.8 **S: `AGENTS.md` → Material Audits and Pali-class Edits.** Use the `audit` skill; list what is linked and what is local; remove "The Modes section … does not apply here yet" and "(…, gitignored)" for the skills. Spec → Where each rule belongs: remove the rules that are now shared (M6, D3). M8 is dropped (see below).
  → verify: every path named there exists.
  - Done, without M8: study-tools does not right-align `— ` (spec → M8, corrected). `kamma/tech.md` (old audit statuses) was corrected too; it was not in the plan.
- [x] 2.9 **Trial: audit `per-52` with the new skill** ("Audit one unit"), in a new session in S. Read-only for `docs/`. It takes over the 14 rows of chant 52 and the "Fresh look" rows for that page. Afterwards correct the guides where they were unclear.
  → verify: the session lists the skill `audit` and the agents `audit-reader` and `audit-checker`; `kamma/audit/units/per-52.md` has findings for `ins` and for the persons; `verify_rows.py docs/6-pali-class kamma/audit/units/per-52.md` shows FAIL 0; rows taken over + rows dropped with a reason = rows removed from the old file; `git diff docs/ data/` is empty.
- [x] 2.10 **Phase check:** read all changed guides once as an agent without context: is there an order that cannot be followed, a rule that stands in two places, a shared rule that holds for one repo only, or a local rule that both need? A new case that is not in the spec's table goes to the owner as a list before anything is moved.
  → verify: each row M1 to D3 of the spec's table is marked done here with its new place (D2 and the AGENTS.md part of M5: in 3.1); further findings and what was done with them stand under this task.
  - Read on 2026-12-28 in a new session (Opus): `common.md`, `audit-guide.md`, both edit guides, both audit guides, both `AGENTS.md`, the skills and agents, the head and general section of `decisions.md` (long rows in part), the index of study-tools. Every "file → title" reference exists; `decisions.py check` exits 0 in both repos; no change in `docs/` or `data/`.
  - The spec's table, checked by search in all eight guide files:
    - M1 done: `common.md` → Rules (three rules); pointers in `C/kamma/edits/guide.md`
    - M2 done: `audit-guide.md`, two sections; pointers in `C/kamma/audit/guide.md`
    - M3 done: `audit-guide.md` → Modes, Start of a run
    - M4 done: `common.md` → Steps, 8
    - M5 done in `common.md` → Sutta links; the pointer in `C/AGENTS.md` is 3.1
    - M6 done: `audit-guide.md` → Row format, One cell, one row; gone from `S/AGENTS.md`
    - M7 done: `common.md` → SBS sync
    - M8 dropped: stays in `C/AGENTS.md` only
    - L1 done: `C/kamma/audit/guide.md` (order of tables; `key_vs_ex.py`)
    - L2 done: `C/kamma/edits/guide.md` → Part notation, footnotes
    - L3 done: `common.md` → Owner gate says "other synced data"; the TSVs are named in `C/kamma/edits/guide.md`
    - L4 done: checks in both local audit guides
    - D1 done: deleted
    - D2 open until 3.1: still twice, in `C/AGENTS.md` and the shared guides
    - D3 done: `audit-guide.md` → Row format only; gone from `S/AGENTS.md`
  - **New findings.** Owner, 2026-12-28: "yes, apply all nine". All nine proposals are applied, in `common.md` (N1, N2, N7, N8), `audit-guide.md` (N2 to N7) and `C/kamma/audit/guide.md` (N9).
    - N1, contradiction, `common.md`: "Quotative `ti`" says a table never has its own row for `ti`; "Which key style" wants the closing `ti` as a part row. The IPC keys have 88 rows `-iti | ind | quotation mark`. Proposal: `X'ti` is one word in the sentence and in its whole-word row, never a separate `| ti |` row; in the IPC keys and pali-class pages the part row `-iti` follows; correct "closing `ti`" to `-iti` in the table.
    - N2, contradiction: `common.md` → Record of decisions asks for a separate question for every change of notation in many places; `audit-guide.md` → Process 3 makes it one row, and a sure F row is applied without asking. Proposal: the separate question is only for a notation that no rule or decision settles yet.
    - N3, contradiction: `audit-guide.md` → Scope says open rows of a replaced audit move with `Suggested` word for word and none is lost; `S/kamma/audit/guide.md` → Old audits decides each row again and may drop it. Proposal: add to the shared rule "unless the local guide has its own way for old audits".
    - N4, cannot be followed: `audit-guide.md` → Audit one unit, step 2 needs the diff since the last audit; at a first audit there is none (all units of study-tools but per-52). Proposal: "At a first audit skip this, and take over the old rows as the local guide says".
    - N5, order: `audit-guide.md` → Process 3 (rules) stands between reading a slice (2) and saving that slice (4). Proposal: say in step 3 that it is done for each slice, before saving; script checks once for the whole unit.
    - N6, stands twice inside `audit-guide.md`: what counts as English, "not sure: no row", and old D rows with a number are both in "English rows (category D)" and in "English fixes need no approval". Proposal: keep them in the first section; the second keeps only the approval rule and a pointer.
    - N7, outdated: `audit-guide.md` → What to look for says "straight apostrophes and quotes among curly ones", as if curly were right; `common.md` → Straight apostrophe covers only Pāḷi. The decision of 2026-12-28 is straight everywhere in both repos. Proposal: turn the bullet round, and widen the rule in `common.md` to all quotation marks and apostrophes.
    - N8, holds for one repo: `common.md` → Record of decisions and Maintenance 2 compare "with the lesson pages", which study-tools does not have. Proposal: "with the lesson pages (courses) or the IPC keys (study-tools)".
    - N9, local rule both need: only `S/kamma/audit/guide.md` lists `verify_roots.py` as a check. Proposal: add it to `C/kamma/audit/guide.md` → Course checks.
  - For 3.1: `C/AGENTS.md` → Course Audits says that `kamma/audit/guide.md` tells how rows are approved; that is now only in `audit-guide.md`.

## Phase 3 — Docs and final checks — *Fast*

- [x] 3.1 **README.md in both repos, `AGENTS.md` and `kamma/tech.md` in C:** the skill `audit`, the shared files (also the decisions file and the agents), the unit folder, `decisions.py` for both repos. In C → AGENTS.md, "Shared files" no longer calls `decisions.md` local, and the rules on translation brackets, DPD checks and sutta links become pointers to the shared guides (D2, M5); update the links to them in `C/kamma/edits/guide.md` → Rules in AGENTS.md.
  → verify: every path named in the changed lines exists.
- [x] 3.2 **C: `kamma/edits/improvements.md`:** delete the study-tools line of 2026-12-27; add what this thread found and did not do.
  → verify: `grep -rn 'course-audit'` in all live files of both repos (without `kamma/archive`, `kamma/sessions`, `kamma/audit/scratch`, `kamma/edits/history`, this thread) finds nothing.
- [x] 3.3 **Final check in both repos.**
  → verify: the tests of 1.8 pass again; `verify_key.py` of both repos exits 0; `decisions.py check` exits 0 in both; no broken link in S; `git status --short` lists only files of this thread and those noted in 1.1; `git diff --stat -- docs data` is empty in both.
  - Done 2026-12-29: C `test_decisions.py` 42 passed; S 135 passed; `decisions.py check` exit 0 in both; `verify_key.py` exit 0 in both (S: the same 28 count lines as before the thread); no broken link in S; no `course-audit` left; no `docs/` or `data/` diff.
  - Since 1.1, C has two more folders of other sessions: `kamma/threads/20261228_course_feedback/`, `kamma/threads/20261229_docx_exercise_tables/`. Do not stage them.
- [x] 3.4 Draft two commit messages, one per repo (courses: `ref #6`). The owner commits: C first, because S links to it.
  → verify: both messages stand under this task.
  - C, commit first:
    ```
    refactor(kamma): rename audit skill and share its rules with study-tools (ref #6)

    - rename the course-audit skill to audit
    - move general audit and edit rules into the shared guides
    - share decisions.md and the audit agents; decisions.py reads both repos
    - record the owner's new decisions for the pali-class pages
    ```
  - S, commit second:
    ```
    feat(kamma): add the shared audit skill and one set of rules

    - add the audit skill, its local guide and unit index; link agents and decisions.md
    - track .claude skills and agents
    - first unit audit: per-52
    - verify_key.py accepts hyphenated parts; generate_docx.py keeps them
    ```

## Leftovers

- TSV hyphens and Anki keys; TSV exception in the edit guide. Saved: kamma/threads/20261229_shared_audit_skill_leftovers/, item 1.
- Per NOT-FOUND and IMPOSSIBLE findings of `verify_key.py --dpd`. Saved: item 3.
- Content of the deleted draft `org-7-open-audits.md`. Done: `kamma/audit/units/index.md` → Order of the work.
- Remove the `\#` support. Saved: item 4, and courses `kamma/drafts/remove-hash-part-support.md`.
- Old audit rows without a checkable location. Saved: item 7.
- Table header `Pāli` in `scripts/fix_pali_tables.py` and test samples. Saved: item 2.
- Courses commit: other sessions' hunks and files. Done: named with the commit message at finalize.
- `HYPHEN_RUN_RE` in courses. Saved: courses `kamma/drafts/docx-separator-rows.md`.
- `kamma/drafts/project-audit-leftovers.md` (another session). Dropped: not of this thread.
- Apply modes and "Audit all" not run here. Saved: item 5.
- `per-52` rows not applied, content not judged, four rows wait for the owner. Saved: item 6.
- The answered questions of the index, nothing applied yet; the re-audit itself. Done: tracked in GitHub #22, #23, #24 and `kamma/audit/units/index.md`.
- New files not seen by CodeRabbit. Dropped: the reviewing agent read them, limits stated in `review.md`.
- `--dpd` run not repeated in review. Dropped: advisory report, looked at under item 3.
