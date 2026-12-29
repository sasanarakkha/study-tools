# Spec: share the audit skill with study-tools, one rule system in both repos

**GitHub issue:** none. Related in study-tools: #22 (per), #23 (suttas), #24 (Pātimokkha): their audits are redone after this thread.

Paths: "courses" = `~/Documents/dpd-pali-courses` (`../../dpd-pali-courses` from this repo); "study-tools" = this repo.

## Overview

Courses has two working skills, `edit-all` and `course-audit`. study-tools has `edit-all`, but only the shared guide and scripts of the audit skill. This thread gives study-tools the full audit skill, renames it to `audit` in both repos, and makes both skills follow one set of rules. The re-audit of all pali-class material comes after it.

## Request lines

- **R1:** "we have skills edit and audit - we set them locally and now they work. before latest edits and reorganization one skill was shared partly with study-tools, now we need to share the same way audit skill and make sure edit skill also shared properly even with this current setup. this is mostly for study-tool repo, but if something locally need to be change for more bettre universal organization it is also in the scope"
- **R2:** "also somthing relevant may be in kamma/drafts in study-tools repo, or maybe not, if we use somthing from drafts - we clean drafts once plan is there"
- **R3** (what happens to the old per, sutta and Pātimokkha audits): "for the old outlet we keep them but once we done with this thread, we would do re-audit for all of them"
- **R4** (when to settle the 27 undecided per policies; A = this thread only lists them in the new index, each with a proposal, and they are settled in the first audit run): "2 - A"
- **R5:** "better we just call skill audit evwrywhere"
- **R6:** "we use one system everywhere - na- -atthi - and once we done, next step will be fix all study-tools docs accordinly - or it should be part of the next re-audit task"
- **R7:** "we build rules, and every re-audit make sure those rules are followed and applied everywhere - the fact that docs as not in line withy the rules is not the reason for some fully buisness!!!!!"
  - Answer (user, 2026-12-28): "yes, follow IPC, approved, write the plan" (to: should study-tools follow the IPC keys where BPC and IPC differ, with the fifth column as an exception, and is the rest of the spec approved)
- **R8:** "Also is part of this thread, I would like to revisit which things are located in the common guide, which things are project specific, because this may be there may be still gaps there, some things which located now only in the project, maybe  relevant to the to another project, or otherwise some things which located in the common may be really not relevant to both"
  - Answer (user, 2026-12-28): "Yes, it's so very solid." (to: do you approve this list and the plan)
- **R9:** "In addition, uh this what we done now to reevaluate different rules need to be part of the regilat helathcheck - we have something either in edit or audit skill, right? wheren it time after time check itself"

## Verified facts (2026-12-28; study-tools 62c51be8, courses 7a24f9e3)

- All links in study-tools work: `kamma/edits/{common.md,improvements.md,scripts}`, `kamma/audit/{audit-guide.md,scripts}`.
- Missing there: `kamma/audit/guide.md`, a decisions file, unit files, an index, the agents `audit-reader` and `audit-checker`, and the skill file. AGENTS.md → Material Audits says that the Modes do not apply yet.
- Claude Code loads agent files through a relative link (tested with a probe project).
- study-tools ignores all of `.claude` in git; courses tracks `.claude/skills/` and `.claude/agents/`.
- `decisions.py` knows only the folder `kamma/audit/classes`, the sections `Class N` and `Many classes`, and row numbers like `16-03`. In courses `check` exits 0 and its 33 tests pass.
- Pages not in line with the shared rules: about 2,200 `\#` part rows (136 per, 2,059 suttas); `ins` in 274 per rows; persons as `pr.3.sg` in the per pages (courses keys: `pr.3rd.sg`); `lit:` instead of `lit.` in about 570 lines (26 per, 543 suttas).
- study-tools `scripts/verify_key.py`: `clean_word` removes `\#` but keeps hyphens (`na-` stays `na-`), so the DPD layer cannot look such a part up.
- study-tools `scripts/generate_docx.py` lacks `escape_part_hyphens`. Courses has it because pandoc turns `--` and `---` into dashes, so new second-level parts would come out wrong in DOCX.
- The per audit has 561 rows in its chant tables, 175 of them undecided, plus the part "Fresh look (2026-11-16)" in another table format, sorted by category.
- `verify_rows.py` on the old audits: Pātimokkha 666 OK, 0 FAIL; per 382 OK, 41 FAIL, 804 rows without a source file; suttas 246 rows without a source file.
- About 20 open rows in the courses' class files, and one row in `decisions.md`, name the rule "Apostrophe inside a compound" or `kamma/edits/guide.md` as its place.

### Where the BPC and IPC keys differ (study-tools follows IPC)

| Topic | BPC keys | IPC keys |
| --- | --- | --- |
| `n'atthi` | one row: `verb`, `pr.3rd.sg` | `sandhi`, then `na-` and `-atthi` |
| `n'eva` | one row: `ind`, `neg+emph` | `sandhi`, then `na-` and `-eva` |
| `seyyathāpi` | one word: `ind`, `-` | `seyyathā'pi`: `sandhi` with part rows |
| `yāvadeva` | one word | `yāva'd'eva`, as a sandhi |
| word + `'ti` | one row with the tag of the word | `sandhi`, then the parts; the closing `ti` is `quotation mark` |
| split compounds | only the parts | the whole word first, then its parts |
| dvanda | no `[ca]` | `[ca]` on every member |
| fifth column | root (from class 5) | root in 16–22, construction in 23–29. **Exception: study-tools keeps the columns its pages have now.** |

## Where each rule belongs (R8)

Compared: the shared guides `common.md` and `audit-guide.md`, the local guides of both repos, and the audit, edit and link rules in both `AGENTS.md`. "Shared" = `C/kamma/edits/common.md` or `C/kamma/audit/audit-guide.md`.

| No. | Rule | Now | Goes to | Why |
| --- | --- | --- | --- | --- |
| M1 | Apostrophe inside a compound; sandhi apostrophes; prefix + root cells | courses edit guide | `common.md` | about Pāḷi, not about courses |
| M2 | English fixes, and sure E, F and G rows, need no approval | courses audit guide | `audit-guide.md` | the owner's rule for all audits |
| M3 | Start of an audit: ask for mode and unit, run `decisions.py status` | courses audit guide | `audit-guide.md` | the same in both |
| M4 | After an edit: remove open audit rows for the place, correct rows that quote the changed text, `verify_rows.py` shows no FAIL | courses edit guide, Step 8 | `common.md` → Step 8 | study-tools gets unit files too |
| M5 | Sutta links only to `s.dhamma.gift`, never written by hand | courses AGENTS.md; both `tech.md` | short rule in `common.md` beside the AN3 shift; the mapping stays in each `tech.md` | about 200 such links in study-tools |
| M6 | No two findings may edit the same source cell | study-tools AGENTS.md | `audit-guide.md` → Row format | the courses have only a check when rows are applied |
| M7 | `sbs_sync.py set` and `replace` take no `--group` | study-tools edit guide | `common.md` → SBS sync | a fact about a shared script |
| M8 | A paragraph that starts with `— ` is right-aligned | courses AGENTS.md | stays there (corrected 2026-12-28) | study-tools never calls `mark_attributions` (its hook, PDF and DOCX scripts use only `stack_table_cells`), and no page there has such a paragraph, so the rule would be false |
| L1 | Order of tables and jobs "lesson pages, key, exercise"; `key_vs_ex.py` | `audit-guide.md` | courses audit guide | study-tools has no exercises |
| L2 | Where the hyphen notation is explained in footnotes (bpc, ipc) | `common.md` → Parts of sandhi and compounds | courses edit guide; the notation stays shared | study-tools has almost no footnotes |
| L3 | Grammar TSV in the owner gate | `common.md` | "other synced data named in the local guide" | the TSVs belong to the courses' lesson pages |
| L4 | List of project-specific checks | `audit-guide.md` | each local audit guide | not shared by definition |
| D1 | Recurring owner decisions: raw HTML for layout | `audit-guide.md` | delete | settled; no `<br>` is left in the per and sutta pages |
| D2 | Translation brackets; check of forms in DPD | courses AGENTS.md and shared guides | shared guide only, with a pointer | stands twice |
| D3 | An audit lists only open work | study-tools AGENTS.md and `audit-guide.md` | `audit-guide.md` only | stands twice |

Checked and rightly local. Courses: exercise sync, exceptions for words with `na`, `class_*` fields, grammar TSV sync, two sandhi symbols, the known false report of `verify_roots.py`, moves between main and Extra, footnote numbers. study-tools: Pātimokkha TSV and its generated pages, `sbs_check.py`, SBS group names, stub pages, chant names without spaces.

## What it should do

1. **Skill name `audit` in both repos.** Rename it in courses, with every live reference (skill, two agents, AGENTS.md, README.md, `kamma/tech.md`, `kamma/audit/guide.md`, `improvements.md`, the ignored `.opencode` link). Archived threads stay as they are.
2. **Shared by link, edited only in courses:** the links that exist, plus the two agents and `kamma/audit/decisions.md`. One decisions file for both repos: a general decision for "all courses", "all keys" or the IPC keys also holds for study-tools; one for the BPC keys alone does not. study-tools units get their own sections there.
3. **Local in study-tools:** `kamma/audit/guide.md` (units, files, checks), the skill file, and `kamma/audit/units/` with `index.md` and one file per unit, created when the unit is audited. A unit is one per page, one sutta page, or the whole Pātimokkha TSV. Index-only pages are no unit.
4. **Rules win over the pages (R6, R7), written into the shared guides:**
   - An edit writes the shared notation, also on a page that still has the old one.
   - Every audit checks its unit against all rules in `common.md` and the general decisions. Each place that does not follow them is a finding, and applying it brings the page in line.
   - Old notation in a page is never a reason for an exception.
5. **Rules that are general move from the courses' local guides to the shared ones:** apostrophe inside a compound, sandhi apostrophes, prefix + root cells (to `common.md`); English fixes and sure E, F and G rows need no approval (to `audit-guide.md`). A pointer stays at each old place, so existing references still work. Rules about exercises and class numbers stay local. The full list, in both directions, is the table "Where each rule belongs" (R8).
6. **Scripts:** `decisions.py` also accepts `kamma/audit/units`, sections named after a unit file, and the row numbers of study-tools. It reports a stale "open audit row" note only for units of the repo it runs in. study-tools' `verify_key.py` accepts all part forms (`x-`, `-x`, `x--`, `--x`), and its `generate_docx.py` keeps them.
7. **Edit skill in study-tools:** its local guide gets the decision search, the recording of decisions, and the clean-up of open audit rows, as in courses.
8. **Policies (R4):** compare each of the 27 with the shared rules and general decisions. Settled ones are noted as settled, with the rule. Only the others become open questions in the index, each with a proposal. First estimate of what stays open: bold Pāḷi lines (D5), quote style (part of D8), `excl` (BP4), `prep` (BP5), part of `sandhi` for fused words (BP7).
9. **Old audits (R3):** the files stay. The local guide says that the re-audit of a unit starts from its old open rows, moves the valid ones into the unit file and removes them from the old file. An empty old file goes to `kamma/archive/audit/`.
10. **Git and docs:** study-tools tracks `.claude/skills/` and `.claude/agents/`. AGENTS.md and README.md of both repos describe the new setup. The study-tools line in `improvements.md` goes.
11. **Drafts (R2):** `org-7-open-audits.md` is used (its order of work goes into the index) and is deleted once the plan is written. `sandhi-comp-parts-marking.md` stays: it holds the method for converting `\#`, and the index names it as the first job of the re-audit. The others are unrelated.
12. **Regular health check (R9):** the maintenance round in `common.md` → Maintenance gets a step that repeats the comparison of "Where each rule belongs", and the round covers both repos. When a round is due stays as it is (`decisions.py status`).

## Assumptions & uncertainties

- The re-audit is its own work, after this thread. Converting `\#`, `ins` and the persons belongs to it.
- The re-audit of the Pātimokkha waits for the open thread `20261222_sheet_comments` (#31), which changes the same TSV.
- Not checked: how many pages break the rule on words with `na`; whether the Pātimokkha page generator and the Anki export in dpd-db accept hyphen parts in the TSV (the plan checks it, read-only).
- The trial audit of one per page is a real first re-audit of that page: its result is kept, not thrown away.

## Constraints

- Nothing in `docs/`, `data/` or dpd-db changes. No row of an old audit is lost.
- Links are relative and expect both repos side by side, as now.
- Commits only when the owner asks, separately in each repo.
- Subagents: at most 2 Opus and 5 Sonnet, medium effort. Tests: affected files by name, never the full suite.

## How we'll know it's done

- Every link in study-tools resolves, and `git ls-files` there lists the skills and agents once they are staged.
- No live file in either repo says `course-audit`.
- `decisions.py find`, `check` and `status` work from both repos; `check` exits 0 in both.
- The affected tests pass in both repos, and `verify_key.py` in study-tools passes as before.
- A new Claude Code session in study-tools lists the skill `audit` and both agents.
- The trial audit of `per-52` finds its rule breaks (`ins`, persons) and writes a unit file that passes `verify_rows.py`.
- All 27 policies are listed as settled or open.
- Every row of "Where each rule belongs" is done: each rule stands in one place, and nothing in a shared guide holds for one repo only.
- `common.md` → Maintenance has the step for the place of rules, and names both repos.

## What's not included

- The re-audit (apart from the trial page), and any change to pages, the TSV or the SBS table.
- The website audit (#19), which is a different kind of audit.
- The other points in `improvements.md`, and renaming `edit-all`.
