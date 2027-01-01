# Project Rules

Apply these in addition to your global instructions.

## Project Overview

This project contains materials for Pāḷi language study.

**CRITICAL: DATA PRESERVATION:** Never remove data from the `docs/` folder. Only rearrange content without any loss. This is the MOST essential principle of this repository.

## Project Principles
- **Clean Markdown Sources:** Keep `.md` files extremely user-friendly and focused on content. NEVER use raw HTML, special symbols like `&nbsp;`, or complex `<div>` wraps in the source files. All necessary formatting fixes or UI elements (like navigation buttons or table adjustments) MUST be implemented via scripts or build hooks.
- **Reserved ` / ` (stacked table cell):** in `docs/6-pali-class/`, except `bhikkhu-patimokkha/`, a spaced slash `A / B` in a table cell is a line break: the build shows it as two lines on the web, in PDF and in DOCX. A tight slash (`of/when`) stays inline. So a spaced slash in a cell is never an inline separator. Alternatives in a cell are written ` / or / `. Implementation: `kamma/tech.md` → Clean markup conventions.
- **Data Integrity:** All automated changes must be verified against original meaning and structure.
- **Python Imports:** Prefer using a Hatch-based package structure (configured in `pyproject.toml`) for internal script and tool imports. Avoid `sys.path` hacks or `PYTHONPATH` exports in shell scripts.
- **No line numbers in lasting documents:** pali-class files change all the time, so guides, rules, skills and other kept documents never cite `file.md:123`. Name the file and, if needed, the chant or sutta, word or quoted text.
- **Temporary Files:** All temporary files, test fixtures, and newly created script logs MUST be placed in the `temp/` directory. Do not move existing legacy logs like `dpd_operations.log` unless explicitly asked.
- **Shared tools and rules live in dpd-pali-courses and are symlinked here:** whatever both repos need (scripts, shared modules, guide text) has one home in `../../dpd-pali-courses` and is linked into this repo, as `kamma/audit/` already is. Edit it there. This repo keeps locally only what is specific to its own files. Where a local adaptation cannot be avoided, both files carry a note naming the sibling and saying "change both". Exceptions: the six files listed in `SHARED` in `scripts/sync_shared_files.py` are real copies here, not links, because GitHub and people with one repo need them; edit them in dpd-pali-courses, and the pre-commit hook updates the copies.
- **Sibling scripts:** after a serious change to a script listed in `../../dpd-pali-courses/AGENTS.md` → Sibling scripts in study-tools, tell the owner and suggest the matching change in the other repo; do not edit it without approval. Code copied from the sibling is run over this repo's real pages, and the output compared before and after: a small sample is not enough.

## GitHub (upstream repository)
- Unless otherwise specified the repository in question is https://github.com/sasanarakkha/study-tools.

## Script Registry
If a script is intended to be run regularly (e.g., generators, verifiers, cleanup tools), it MUST be added to the project's root README.md with a brief explanation of how to use it.

## Files Used by dpd-db (check before renaming)
The Anki decks and CSVs are built in `../../dpd-db` and copied here for release by `../../dpd-db/scripts/bash/update_decks.sh` and the scripts it calls. Before renaming or moving any of these, search dpd-db for the old name and change both repos together:
- **Release files in `temp-push/`** (e.g. `ru-common-roots.csv`): copied and renamed by dpd-db `scripts/bash/move_class.sh` and `move_decks.sh`. The CSVs have no header line, because Anki would import it as a card; the two scripts remove it from the seven files that have one. The same names are in `tools/for_release.py` here and in the download links in `docs/`. No script copies `patimokkha-learning.apkg` and `sbs-daily-chanting.apkg`: replace them in `temp-push/` by hand.
- **`docs/5-anki/field-lists/field-list-*.md`**: written by dpd-db (`scripts/export/anki_csv.py`, `scripts/work_with_csv/anki_class_grammar.py`, `pat_for_anki.py`) and read by its `sbs_anki_fields_check.py`.
- **`docs/5-anki/templates/`** (the template and styling pages, not `index.md`): written by dpd-db `scripts/export/sbs_anki_templates.py`, headings included, so a manual edit there is overwritten.
- **`data/patimokkha_word_by_word.tsv`**: edited here, read by dpd-db `pat_for_anki.py`.
- **`scripts/upload.sh` and `scripts/upload_asset.sh`**: run by `update_decks.sh`.

The paths are set in dpd-db `tools/paths_dps.py` and at the top of the two move scripts.

## CLI Scripts (`scripts/cl/`)
All files placed in `scripts/cl/` MUST be made executable with `chmod +x` immediately after creation.

## One-Time Scripts
Scripts that run once (like data migrations or one-time transformations) MUST be moved to `scripts/archive/` after they complete successfully. This distinguishes them from permanent preprocessing or maintenance scripts. Place them in the active `scripts/` directory during development, then move to `scripts/archive/` during the finalize step.

## Material Audits (`kamma/audit/`)
- To audit pali-class material or apply audit findings, use the `audit` skill, i.e. follow `kamma/audit/guide.md` (units, files, checks, old audits). Default models: apply modes on Sonnet, audits on Opus (details in `kamma/audit/audit-guide.md` → Models). The owner's decisions are in `kamma/audit/decisions.md`.
- Audits are read-only (findings lists, never edit the source). Follow `kamma/audit/audit-guide.md` (process, row format, categories, limits). Output: one file per unit in `kamma/audit/units/`, and its `index.md` (decisions for the owner, last audit per unit). The old audits in `sbs-per-audit/` and `sutta-audit/` hold open rows until their unit is audited again. Work in progress and handoff state go in `kamma/audit/scratch/STATE.md` (gitignored).
- Linked from `../../dpd-pali-courses` (edit them there): `kamma/audit/audit-guide.md`, `kamma/audit/decisions.md`, `kamma/audit/scripts/`, `kamma/edits/common.md`, `kamma/edits/improvements.md`, `kamma/edits/feedback.tsv` (gitignored), `kamma/edits/scripts/`, and the agents `.claude/agents/audit-reader.md` and `audit-checker.md`. A change to one of them is committed in that repo. Local: `kamma/audit/guide.md`, `kamma/audit/units/`, `kamma/edits/guide.md`, and the skills `audit` and `edit-all` in `.claude/skills/`.
- This repo's code imports shared modules as `kamma.edits.scripts.<module>` (e.g. `sbs_sync`, and `dpd_check`, the DPD layer of `scripts/verify_key.py`). This repo's verifier is `scripts/verify_key.py`, not `kamma/edits/scripts/verify_key.py`; put nothing of this repo's own in `kamma/edits/scripts/`. Run the scripts from this repo's root, e.g. `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …`.
- `kamma/audit/site-audit/` is a different kind of audit and does not follow the guide; how to repeat it is in its `site-audit.md`.

## Pali-class Edits
- Any owner-requested change to pali-class material (`docs/6-pali-class/sbs-per-analysis`, `suttas`, the Pātimokkha TSV `data/patimokkha_word_by_word.tsv`): a table row, Pāli line, translation, SBS sync of a change, or applying approved audit fixes: use the `edit-all` skill, i.e. follow `kamma/edits/guide.md`.
- The owner's decisions go to `kamma/audit/decisions.md`. What is linked and what is local: → Material Audits.
- When you improve this skill, check whether the sibling skill in dpd-pali-courses needs the same change (see `kamma/edits/common.md`).
- The guide links to rules in this file by name and section (guide → Rules in AGENTS.md): data preservation, clean Markdown, reserved ` / ` (stacked table cell), no line numbers, chant names without spaces. When you rename, move, add or remove one of these rules, update those links.

## Script improvement (`kamma/improve/`)
- To review our own scripts or apply the saved suggestions, use the `pipeline-improvement` skill, i.e. follow `kamma/improve/guide.md`.
- Linked from `../../dpd-pali-courses` (edit them there): `kamma/improve/guide.md`, `kamma/improve/lessons.md` and `kamma/improve/scripts/`. Local: `kamma/improve/log.md`, `ideas.md`, `suggestions/` and the skill `.claude/skills/pipeline-improvement/`. The option `improve` runs only in dpd-pali-courses.

## Python Coding Standards
- Always import the printer instance from `tools.printer`: `from tools.printer import printer as pr`. Never import the `Printer` class directly for standard logging.
- Use `pr` for all script output: `pr.green_tmr("task")` → `pr.yes("ok")` on success (`green_tmr` prints the task and starts the timer, so "ok" and the timing stay on the same line; plain `pr.green` adds a newline and never starts the timer), `pr.no(f"{n} files")` + `pr.amber(f)` per item on failure. Collect per-item warnings during the step and print them after `pr.yes`/`pr.no`, never between `green_tmr` and the result. No bare `print()`. Shell scripts have no `echo` step labels. (Same rule in `../../dpd-pali-courses/AGENTS.md` → Output & Debugging and `../../dpd-db/AGENTS.md` → Tools/printer.py; change all three.)
- Use `icecream` (`from icecream import ic`) for debug output, not `print()`.
- When a change adds a Python dependency, also add it to the dependency list in `kamma/tech.md`, not only to the section describing the feature.

## Script-Only Changes

For a script-only change, run the verification commands yourself and report the output; ask the owner to test only where manual interaction is required. This replaces kamma's "ask the user to test" step.

## Pre-Completion Validation (MANDATORY)

**Before reporting ANY Python code changes as complete, run ALL of:**

1. `uv run ruff check --fix <file>`
2. `uv run ruff format <file>`
3. `uv run pyright <file>`
4. `uv run --with pyrefly pyrefly check --min-severity warn <file>`
5. `uv run pytest tests/test_<feature>.py -v` (for affected tests)

**Do NOT report completion until all checks pass.** This is non-negotiable. Do not skip or defer these. Pyrefly warnings count as failures unless explicitly approved by the user. Type safety is mandatory, not optional.
- **Never skip the pre-commit hooks** (e.g. with `--no-verify`). Fix what they report, then commit again.
- **Verification:** Write tests for accurate data output (not UI components). Update the README when a regularly run script is added or changed (see Script Registry).
- **Research:** Search the web for framework/OS quirks.
- **Pāli chant names never contain spaces:** write them hyphenated, e.g. `Cha-sāraṇīya-dhammā`, in the per pages, `sbs_index.csv` and the SBS table (`sbs_chant_pali_1/2`). Do not follow an epub spelling that has a space (`epub_check.py` still reports chant 27 as a `NAME` finding; it is intended).
