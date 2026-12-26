# Handoff 6 (runs in dpd-pali-courses, touches both repos): one shared edit guide (common.md) plus local specifics

**Created:** 2026-11-26 · **Revised:** 2026-11-27 (common part lives once in dpd-pali-courses and is symlinked; the DPD example rule moves into it; each repo keeps a local one-line skill) · **Run with:** kamma thread (`/kamma:1-plan`, no EGM), **started in `../../dpd-pali-courses`** (it owns the shared files). The thread edits study-tools too; the owner allowed changes in both repos. · **Order:** last (after 1–5), so it writes down the rules that 3–5 settled. It can run right after 2 if the owner wants the guide sooner; then 3–5 update it.
**Model to copy:** `../../dpd-pali-courses/kamma/edits/guide.md`, `.claude/skills/edit-all/SKILL.md` there, AGENTS.md → Course Edits there, and the thread `../../dpd-pali-courses/kamma/archive/20261126_course_edit_skill/` (commit `6fcf6a75`)
**Background:** `/Users/deva/Documents/sasanarakkha/study-tools/kamma/draft/0-overview.md`

## Problem

- **The courses repo has one home for its edit rules**: `kamma/edits/guide.md` plus a local `edit-all` skill.
- **Study-tools has none.** Its rules are spread across:
  - AGENTS.md → Material Audits;
  - the owner's untracked `kamma/audit/prompt.md` (the apply workflow);
  - the audit files;
  - `kamma/tech.md` → Pātimokkha Data;
  - and, after handoffs 3–5, the DPD-example rule and the SBS sync.
- **Much of the courses guide is not about course keys.** "SBS write safety", "Not in SBS", "Analysis and translation tell one story", the general SBS-sync procedure, the owner gate, Record / Handoff / Learnings / Improvements, and the session start hold for both repos.
- **A second guide that copies them** would mean two texts to keep in step.

## Design: one common part, symlinked; one local part per repo

| Part | Home (single source) | Study-tools gets it by |
| --- | --- | --- |
| Common rules and procedure: session start, owner gate shape, shared rules, SBS sync procedure, SBS write safety, Record / Handoff / Learnings / Improvements | **new** `dpd-pali-courses/kamma/edits/common.md`, written repo-neutrally like `audit-guide.md` ("the text", "the SBS group", examples from both repos) | symlink `kamma/edits/common.md` |
| DPD example owner rule, and the other rules shared with audits (e.g. "word gloss vs sentence translation") | `common.md` → Rules | the `common.md` symlink. `kamma/audit/audit-guide.md` → Process keeps only a one-line pointer to `kamma/edits/common.md` → Rules, plus the `dpd_lookup.py --sentence` command an auditor needs. The courses guide's copy is removed, so the text exists once |
| Scope, Places, repo-specific rules, Steps with this repo's commands | `kamma/edits/guide.md` in **each** repo (tracked, local) | n/a: a real file here |
| Skill | **local** in each repo: `.claude/skills/edit-all/SKILL.md` (gitignored), like the existing courses skill. The description names that repo's material; the body is one line: "Read `kamma/edits/guide.md` and follow it." | its own real file, not a link (the descriptions differ) |
| `learnings.md`, `improvements.md` | `dpd-pali-courses/kamma/edits/` (shared: lessons about the common part come from both repos; each entry names its repo) | symlinks `kamma/edits/learnings.md`, `kamma/edits/improvements.md` |
| `handoff.md`, `history/`, `backups/` | local per repo, gitignored | real local paths (gitignore lines from handoff 1) |

Each local `guide.md` starts with "Read `common.md` first; this file adds what is specific to this repo". A rule lives in exactly one of the two.

## Tasks

1. **Split the courses guide** into `common.md` (repo-neutral) and the courses' local `guide.md` (bpc/ipc places, exercise sync, main↔Extra moves, key-specific commands).
   - Coverage check: every rule sentence of the old guide is found in exactly one of the two files. Record it as a side-by-side table in the plan.
   - Reword course-only wording in `common.md` ("key sentence" → "the text sentence", `class_*` → "the SBS group of the text"). Keep the courses example and add a study-tools one where it helps.
   - The DPD example rule moves into `common.md` → Rules (repo-neutral: "the text sentence"). In `kamma/audit/audit-guide.md` → Process step 2, replace the rule text with a one-line pointer to `kamma/edits/common.md` → Rules and keep the `dpd_lookup.py --sentence` command. Drop both "keep in sync" notes. Check other rules duplicated between the audit guide and the courses guide (e.g. the SBS-sync and gloss-vs-translation rules added in `5076c9f5`) and treat them the same way.
   - The audit guide is used through a symlink in study-tools, so its pointer `kamma/edits/common.md` must resolve there too (task 4).
   - **Owner rules settled after this draft was written.** These go into `common.md` → Rules (repo-neutral; they hold for every Pāli text in both repos):
     - **Quotative `ti` (owner, 2026-11-28, epub alignment thread):** "ti should never be a separate word - it is always sandhi iti > ti and we should mark it with `'`". The text writes `X'ti` (`paramatāyā'ti`), never `X ti` or `X' ti`. A table never has its own `| ti |` row: the `'ti` joins the cell of the word before it (`| paramatāyā'ti |`, as `| phāsuvihāro cā'ti |`), and merging deletes the `ti` row, so a fix is an owner-approved edit. SBS examples follow the same rule. Study-tools instances still open on 2026-11-28 are listed in `kamma/threads/20261127_epub_alignment/plan.md` task 7.3 (or its archive).
2. **Skill (study-tools).** Create `.claude/skills/edit-all/SKILL.md` here, modelled on the courses one (`../../dpd-pali-courses/.claude/skills/edit-all/SKILL.md`: frontmatter `name: edit-all`, a description, one body line). Description: use for any owner-requested change to pali-class material (`docs/6-pali-class/sbs-per-analysis`, `suttas`, the Pātimokkha TSV) — a table row, Pāli line, translation, SBS sync of a change — and when applying approved audit fixes. Body: "Read `kamma/edits/guide.md` and follow it. It says which other files to read and what to do." `.claude/` is gitignored here (`.gitignore:3`), as there. The courses skill stays as it is.
3. **Study-tools local `kamma/edits/guide.md`.** Contents:
   - **Scope:** `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/`, and `data/patimokkha_word_by_word.tsv` (and through it `bhikkhu-patimokkha/`). Ask the owner whether other `docs/` folders belong.
   - **Places:**
     - per page: row, Pāli line, bold translation, chant titles;
     - sutta page: row with `ID` and Construction, Pāli paragraph, translation. Stub pages (SN 12, 43, 45, 46, 47) have only `ID` + word rows with empty analysis cells: future work, not errors. When a stub row gets its analysis, the `ID` headword and its DPD example settle the POS and gloss (owner rule);
     - TSV: the source. The pat pages are generated (`patimokkha-regen` hook / `scripts/pat_preprocessing.sh`), never edited by hand;
     - dpd-db reads the TSV directly (`pat_for_anki.py`), so a Pātimokkha change is complete after the TSV edit and the page regeneration: no SBS sync;
     - SBS groups: `sbs_1`/`sbs_2` (per pages) and `discourses` (sutta pages), with no translation columns. `pat_*` is not this repo's data; never touch it;
     - audit files are not edit places.
   - **Rules only here:** TSV → regenerate → commit together; the per/sutta specifics of the SBS check (`scripts/sbs_check.py <path> --since <rev>`); the pending decisions from handoffs 3–5.
   - **Steps 1–7** with this repo's commands (`scripts/verify_key.py`, `check_sutta_links.py`, `sbs_check.py`).
   - **Applying an audit:** the owner's `kamma/audit/prompt.md` workflow (confidence tiers, CST text in `/Users/deva/Documents/dpd-db/resources/dpd_submodules/cst/romn_txt/`, fork agents on disjoint file sets, row removal by a script that asserts one hit per row), plus the SBS step and the DPD-example check.
     - **Ask the owner first** whether `prompt.md` becomes part of the guide; it is their untracked file.
     - If the audit-apply workflow suits both repos, it belongs in `common.md` instead. Decide in the plan, with the owner.
4. **Symlinks in study-tools:** `kamma/edits/common.md`, `kamma/edits/learnings.md`, `kamma/edits/improvements.md`. Track the tracked ones as mode `120000`, as `kamma/audit/audit-guide.md` is.
5. **AGENTS.md in both repos.**
   - The edit section (Course Edits there; a new `## Pali-class Edits` here, after Material Audits) routes edit work to the skill and guide. It says that `common.md`, the learnings and the improvements live in dpd-pali-courses and are symlinked into study-tools; the skill is local.
   - Replace matching rule text elsewhere with pointers.
   - Owner decision: adopt the courses' **"No line numbers in lasting documents"** principle in study-tools too. If both repos have it, it could move to `common.md`.
6. **README.md** (study-tools): one line for `kamma/edits/`, next to `kamma/audit/`.

## Constraints

- No `docs/` or TSV edits. No new scripts.
- Moving rule text must lose no rule, in either repo (the coverage tables).
- Clean Markdown. Repo-neutral wording in every shared file.

## How we'll know it's done

- Every path and command in all three guide files resolves: links resolve with `readlink -f`, and `--help` shows the flags used.
- `git check-ignore -v` in study-tools: `handoff.md`, `history/` and `backups/` are ignored; `guide.md` and the `common.md` / `learnings.md` / `improvements.md` links are not.
- The DPD example rule text exists once: `grep -rn "strong evidence for" kamma/` in each repo shows only `kamma/edits/common.md`; the audit guide's pointer resolves in both repos.
- `edit-all` appears in a new session's skill list in study-tools (owner, manual); the courses skill is unchanged.

## Out of scope

- Merging the two local guides into one. The places and formats differ; that is why they stay local.
