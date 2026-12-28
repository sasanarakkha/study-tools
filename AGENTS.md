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
- **Shared tools and rules live in dpd-pali-courses and are symlinked here:** whatever both repos need (scripts, shared modules, guide text) has one home in `../../dpd-pali-courses` and is linked into this repo, as `kamma/audit/` already is. Edit it there. This repo keeps locally only what is specific to its own files. Where a local adaptation cannot be avoided, both files carry a note naming the sibling and saying "change both". Exceptions: the real files of `scripts/grammar_check.py` and `scripts/rewrite_english.py` are in this repo, and dpd-pali-courses links to them.
- **Sibling scripts:** after a serious change to a script listed in `../../dpd-pali-courses/AGENTS.md` → Sibling scripts in study-tools, tell the owner and suggest the matching change in the other repo; do not edit it without approval.

## GitHub (upstream repository)
- Unless otherwise specified the repository in question is https://github.com/sasanarakkha/study-tools.

## Script Registry
If a script is intended to be run regularly (e.g., generators, verifiers, cleanup tools), it MUST be added to the project's root README.md with a brief explanation of how to use it.

## CLI Scripts (`scripts/cl/`)
All files placed in `scripts/cl/` MUST be made executable with `chmod +x` immediately after creation.

## One-Time Scripts
Scripts that run once (like data migrations or one-time transformations) MUST be moved to `scripts/archive/` after they complete successfully. This distinguishes them from permanent preprocessing or maintenance scripts. Place them in the active `scripts/` directory during development, then move to `scripts/archive/` during the finalize step.

## Material Audits (`kamma/audit/`)
- Read-only audits of source folders or data files (findings lists, never edit the source). Follow `kamma/audit/audit-guide.md` (process, row format, categories, limits). Work in progress and handoff state go in `kamma/audit/scratch/STATE.md` (gitignored).
- `kamma/audit/audit-guide.md` and `kamma/audit/scripts/` are symlinks into the sibling checkout `../../dpd-pali-courses/kamma/audit/`. `kamma/edits/scripts/` is a folder symlink into `../../dpd-pali-courses/kamma/edits/scripts/` in the same way. This repo's code imports shared modules as `kamma.edits.scripts.<module>` (e.g. `sbs_sync`, and `dpd_check`, the DPD layer of `scripts/verify_key.py`); they are linked into study-tools. Edit all of them (audit and edit scripts alike) in dpd-pali-courses. This repo's verifier is `scripts/verify_key.py`, not `kamma/edits/scripts/verify_key.py`; put nothing of this repo's own in `kamma/edits/scripts/`. Run the scripts from this repo's root, e.g. `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …`.
- `kamma/audit/site-audit/` is a different kind of audit and does not follow the guide.
- The Modes section of `kamma/audit/audit-guide.md` does not apply here yet: this repo has no `audit-reader` / `audit-checker` agents and no `kamma/audit/guide.md` or `decisions.md`. The setup is planned in `kamma/edits/improvements.md`.
- No two findings may edit the same source cell. Two rows on one cell (e.g. a `keep` and an `adjust`) make the second edit fail the implementing agent's grep-before-edit check, so scan for same-cell overlap before delivering an audit and merge or `drop` the duplicate.
- An audit lists only work still to apply or decide. When rows are implemented, or re-checked as `drop`/`gone`/✗, remove them (and fix the counts and any row references) rather than marking them done.

## Pali-class Edits
- Any owner-requested change to pali-class material (`docs/6-pali-class/sbs-per-analysis`, `suttas`, the Pātimokkha TSV `data/patimokkha_word_by_word.tsv`): a table row, Pāli line, translation, SBS sync of a change, or applying approved audit fixes: use the `edit-all` skill, i.e. follow `kamma/edits/guide.md`.
- `kamma/edits/common.md` and `improvements.md` are symlinks into `../../dpd-pali-courses/kamma/edits/`; edit them there. `kamma/edits/guide.md` and the `edit-all` skill (`.claude/skills/`, gitignored) are local.
- When you improve this skill, check whether the sibling skill in dpd-pali-courses needs the same change (see `kamma/edits/common.md`).
- The guide links to rules in this file by name and section (guide → Rules in AGENTS.md): data preservation, clean Markdown, reserved ` / ` (stacked table cell), no line numbers, chant names without spaces. When you rename, move, add or remove one of these rules, update those links.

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
- **Verification:** Write tests for accurate data output (not UI components). Update the README when a regularly run script is added or changed (see Script Registry).
- **Research:** Search the web for framework/OS quirks.
- **Pāli chant names never contain spaces:** write them hyphenated, e.g. `Cha-sāraṇīya-dhammā`, in the per pages, `sbs_index.csv` and the SBS table (`sbs_chant_pali_1/2`). Do not follow an epub spelling that has a space (`epub_check.py` still reports chant 27 as a `NAME` finding; it is intended).
