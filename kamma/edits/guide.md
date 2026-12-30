# Pali-class edit guide

Read `kamma/edits/common.md` first; this file adds what is specific to this repo. Entry point for agents: the `edit-all` skill (`.claude/skills/edit-all/SKILL.md`, local) and AGENTS.md → Pali-class Edits. `common.md`, `improvements.md` and `kamma/edits/scripts/` are symlinks into `../../dpd-pali-courses/kamma/edits/`, and `kamma/audit/decisions.md`, `audit-guide.md` and `kamma/audit/scripts/` into `../../dpd-pali-courses/kamma/audit/`; edit them there. A decision written here is therefore committed in dpd-pali-courses.

## Scope

- `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/` and `data/patimokkha_word_by_word.tsv` (and through it `docs/6-pali-class/bhikkhu-patimokkha/`).
- Other `docs/` folders are out of scope: do not edit them in an edit.
- Use this guide for: a table row, a Pāli line, a translation, the SBS sync of any such change, a feedback row (→ Feedback rows of this repo), and applying approved audit fixes.

## Places a change can touch

Check every place for every edit.

| Place | What must match |
| --- | --- |
| a per page (`sbs-per-analysis/`) | the table row (Pāli, POS, grammar, English), the Pāli line, the bold translation, the chant titles |
| a sutta page (`suttas/`) | the table row with its `ID` and Construction, the Pāli line above the table, the same words in the full sutta text at the top of the page (above the first `---`, where the page has one), the translation |
| `data/patimokkha_word_by_word.tsv` | the source of the Pātimokkha pages; edit it there |
| `docs/6-pali-class/bhikkhu-patimokkha/` | generated from the TSV (hook `patimokkha-regen`, or `bash scripts/pat_preprocessing.sh`); never edit by hand |
| SBS table in dpd-db | group `sbs_1` / `sbs_2` for per pages, `discourses` for sutta pages; these groups have no translation columns |
| `kamma/audit/decisions.md`, `kamma/audit/units/` | the decision is recorded; open audit rows for the same place are removed or corrected. If the unit has no file yet, its open rows are in the old audits (`kamma/audit/guide.md` → Old audits) |

- Stub pages (SN 12, 43, 45, 46, 47 in `suttas/`) have only the `ID` and word rows with an empty analysis. That is future work, not an error. When a stub row gets its analysis, the `ID` headword and its DPD example settle POS and gloss.
- Pātimokkha: the TSV is the source. dpd-db reads the TSV directly, so a Pātimokkha change is complete after the TSV edit and the regeneration; there is no SBS sync. `pat_*` fields of the SBS table are not this repo's data: never touch them. Details: `kamma/tech.md` → Pātimokkha Data.
- `class_*` fields of the SBS table hold the dpd-pali-courses key sentences. They are synced from that repo's edits, not from an edit here.

## Rules

**Notation on old pages.** An edit writes the notation of `common.md` (hyphens for parts, `instr`, `pr.3rd.sg`, `lit.`, …) in every row it touches, also when the rest of the page still has the old one (`\#`, `ins`, `pr.3.sg`, `lit:`). If the edit touches one part of a sandhi or compound, all part rows of that word get the hyphens. The other rows of the page wait for the re-audit. Exception until `pat_for_anki.py` in dpd-db reads the hyphens: in `data/patimokkha_word_by_word.tsv` the part marks in the `pali` column stay `- word`, because that cell is the key of the Anki note and a changed key deletes the note with its review history (`kamma/threads/20261229_notation_conversion/design.md` → Design, 3).

**TSV, regenerate, commit together.** After a TSV edit, regenerate the pages (the `patimokkha-regen` hook runs `scripts/pat_preprocessing.sh` when the TSV is committed) and commit the TSV and the regenerated pages together.

**SBS check of per and sutta pages.** `sbs_sync.py check` compares only the courses' `class_*` rows. Here use `uv run python scripts/sbs_check.py <page or folder> --since <rev>`: it lists what the pages differ in from the SBS table (`PALI`, `POS`, `ORPHAN`, `NO-SBS`, `META`) and with `--since` only the issues the page at that rev did not have. Per scope comes from `sbs_index.csv`, sutta scope from the page citations. It is read-only.

**SBS groups, commands.** The groups are `sbs_1`, `sbs_2` and `discourses`; the field names for `set` and `replace` are `sbs_source_1`, `discourses_source`, … (`common.md` → Rules, SBS sync).

**Words with `na`.** `common.md` → Rules, Words with `na`: there is no exception here.

**Record of decisions, sections.** The rule is in `common.md` → Rules, Record of decisions. The sections of the pali-class units in `kamma/audit/decisions.md` have the name of the unit (`kamma/audit/guide.md` → Units and files): `## per-03`, `## sn22.59`, `## patimokkha`. Add a section, after the classes, when a unit gets its first decision.

### Rules in AGENTS.md

AGENTS.md is always loaded; these rules apply to every edit. Read them there:

- **Data preservation**: AGENTS.md → Project Overview
- **Clean Markdown**: AGENTS.md → Project Principles → Clean Markdown Sources
- **Reserved ` / ` (stacked table cell)**: AGENTS.md → Project Principles
- **No line numbers in lasting documents**: AGENTS.md → Project Principles
- **Chant names without spaces**: AGENTS.md → Pre-Completion Validation → Pāli chant names never contain spaces

## Feedback rows of this repo

The process is in `common.md` → Feedback from the forms; the own repo is `sbs`. The start of the id says where a row comes from.

- **`vocab-…`, a card of the SBS or the sutta deck.** The place is the headword: `uv run python kamma/edits/scripts/sbs_sync.py show "<headword>" --group <group>`, with `sbs_1` and `sbs_2` for the type `SBS` in the details, `discourses` for `SUTTAS`. The page and SBS change together.
- **`pat-…`, the Pātimokkha pages and deck.** The place is the word in the `pali` column of `data/patimokkha_word_by_word.tsv`, sometimes with the rule (`iti (PC 57)`). The same word can stand in many rows: show all hits and ask, unless the row names the rule. Then change it as any Pātimokkha row (→ Places a change can touch).
- **`sbs-…`, the website.** Outside the scope of this skill: it goes to the owner.
- **`note-…`, a quick note of the owner.** The place is what the note or its picture shows; go on as for a row of that kind. How to treat it: `common.md`.

## Steps, pali-class commands

The steps are in `common.md` → Steps. Pali-class specifics:

- **Step 1, Request.** List each affected sentence as page (or TSV row), table row, group.
- **Step 2, Locate.** `uv run python kamma/edits/scripts/sbs_sync.py find "<text>" --group <sbs_1|sbs_2|discourses>` / `show <id> --group <group>`; the text sentence is the Pāli line above the table. A Pātimokkha change has no SBS rows to locate. Look for open audit rows on the same words in `kamma/audit/units/<unit>.md`, or in the old audit if the unit has no file yet.
- **Step 3, Proposal.** For a TSV change, name the TSV row and say that the pages are regenerated.
- **Step 5, Verify files.** `uv run python scripts/verify_key.py` exits 0; `git diff docs/ data/` shows only the approved lines.
- **Step 6, Apply SBS.** Re-check with `uv run python kamma/edits/scripts/sbs_sync.py find "<old text>" --group <group>` (must list nothing; `--source <source>` narrows it) and, for each touched page, `uv run python scripts/sbs_check.py <page> --since <pre-apply rev>`: no new issue.
- **Step 8, Record.** The check of the open audit rows: `uv run python kamma/audit/scripts/verify_rows.py docs/6-pali-class kamma/audit/units/<unit>.md` (for `patimokkha` the source root is `data`). In an old audit, remove the rows that the change resolves (another finding at the same place stays) and correct its counts; `verify_rows.py` cannot check most of its rows, so search for the quoted text.
