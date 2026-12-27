# Pali-class edit guide

Read `kamma/edits/common.md` first; this file adds what is specific to this repo. Entry point for agents: the `edit-all` skill (`.claude/skills/edit-all/SKILL.md`, local) and AGENTS.md → Pali-class Edits. `common.md`, `improvements.md` and `kamma/edits/scripts/` are symlinks into `../../dpd-pali-courses/kamma/edits/`; edit them there.

## Scope

- `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/` and `data/patimokkha_word_by_word.tsv` (and through it `docs/6-pali-class/bhikkhu-patimokkha/`).
- Other `docs/` folders are out of scope: do not edit them in an edit.
- Use this guide for: a table row, a Pāli line, a translation, the SBS sync of any such change, and applying approved audit fixes.

## Places a change can touch

Check every place for every edit.

| Place | What must match |
| --- | --- |
| a per page (`sbs-per-analysis/`) | the table row (Pāli, POS, grammar, English), the Pāli line, the bold translation, the chant titles |
| a sutta page (`suttas/`) | the table row with its `ID` and Construction, the Pāli line above the table, the same words in the full sutta text at the top of the page (above the first `---`, where the page has one), the translation |
| `data/patimokkha_word_by_word.tsv` | the source of the Pātimokkha pages; edit it there |
| `docs/6-pali-class/bhikkhu-patimokkha/` | generated from the TSV (hook `patimokkha-regen`, or `bash scripts/pat_preprocessing.sh`); never edit by hand |
| SBS table in dpd-db | group `sbs_1` / `sbs_2` for per pages, `discourses` for sutta pages; these groups have no translation columns |
| `kamma/audit/` | audit files are not edit places; an approved row is applied to the pages through the normal Steps |

- Stub pages (SN 12, 43, 45, 46, 47 in `suttas/`) have only the `ID` and word rows with an empty analysis. That is future work, not an error. When a stub row gets its analysis, the `ID` headword and its DPD example settle POS and gloss.
- Pātimokkha: the TSV is the source. dpd-db reads the TSV directly, so a Pātimokkha change is complete after the TSV edit and the regeneration; there is no SBS sync. `pat_*` fields of the SBS table are not this repo's data: never touch them. Details: `kamma/tech.md` → Pātimokkha Data.
- `class_*` fields of the SBS table hold the dpd-pali-courses key sentences. They are synced from that repo's edits, not from an edit here.

## Rules

**TSV, regenerate, commit together.** After a TSV edit, regenerate the pages (the `patimokkha-regen` hook runs `scripts/pat_preprocessing.sh` when the TSV is committed) and commit the TSV and the regenerated pages together.

**SBS check of per and sutta pages.** `sbs_sync.py check` compares only the courses' `class_*` rows. Here use `uv run python scripts/sbs_check.py <page or folder> --since <rev>`: it lists what the pages differ in from the SBS table (`PALI`, `POS`, `ORPHAN`, `NO-SBS`, `META`) and with `--since` only the issues the page at that rev did not have. Per scope comes from `sbs_index.csv`, sutta scope from the page citations. It is read-only.

**SBS groups, commands.** Pass `--group sbs_1`, `sbs_2` or `discourses` to `find`, `show`, `move` and `clear`. `set` and `replace` take no `--group`: `set <id> <field>=<value>` and `replace <old> <new> --field <field>` use the group's own field names (`sbs_source_1`, `discourses_source`, …).

### Rules in AGENTS.md

AGENTS.md is always loaded; these rules apply to every edit. Read them there:

- **Data preservation**: AGENTS.md → Project Overview
- **Clean Markdown**: AGENTS.md → Project Principles → Clean Markdown Sources
- **Reserved ` / ` (stacked table cell)**: AGENTS.md → Project Principles
- **No line numbers in lasting documents**: AGENTS.md → Project Principles
- **Chant names without spaces**: AGENTS.md → Pre-Completion Validation → Pāli chant names never contain spaces

## Steps, pali-class commands

The steps are in `common.md` → Steps. Pali-class specifics:

- **Step 1, Request.** List each affected sentence as page (or TSV row), table row, group.
- **Step 2, Locate.** `uv run python kamma/edits/scripts/sbs_sync.py find "<text>" --group <sbs_1|sbs_2|discourses>` / `show <id> --group <group>`; the text sentence is the Pāli line above the table. A Pātimokkha change has no SBS rows to locate.
- **Step 3, Proposal.** For a TSV change, name the TSV row and say that the pages are regenerated.
- **Step 5, Verify files.** `uv run python scripts/verify_key.py` exits 0; `git diff docs/ data/` shows only the approved lines.
- **Step 6, Apply SBS.** Re-check with `uv run python kamma/edits/scripts/sbs_sync.py find "<old text>" --group <group>` (must list nothing; `--source <source>` narrows it) and, for each touched page, `uv run python scripts/sbs_check.py <page> --since <pre-apply rev>`: no new issue.
