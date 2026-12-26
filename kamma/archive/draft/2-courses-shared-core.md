# Handoff 2 (runs in dpd-pali-courses, touches both repos): one shared core for the edit tools

**Implemented:** dpd-pali-courses `db06a7df`, study-tools `dd4c0a66` (thread `20261127_shared_dpd_core`, 2026-11-27).

**Created:** 2026-11-27 · **Run with:** kamma thread (`/kamma:1-plan`), **started in `../../dpd-pali-courses`**. Copy this file there, or point the plan at it by absolute path. The thread edits study-tools too; the owner allowed changes in both repos. · **Order:** after or in parallel with handoff 1. Handoffs 3 and 4 need it.
**Background:** `/Users/deva/Documents/sasanarakkha/study-tools/kamma/draft/0-overview.md`

## Principle

Code and rules that both repos need live **once**, in dpd-pali-courses, and study-tools gets them by **plain symlink** (local machine only, as `kamma/audit/` already does). Each repo keeps locally only what is specific to its own files: how its pages are parsed, its paths, its scope.

- Shared core in `dpd-pali-courses/kamma/edits/scripts/`.
- Front ends per repo:
  - courses: `kamma/edits/scripts/verify_key.py`;
  - study-tools: `scripts/verify_key.py` and `scripts/sbs_check.py`.
- The shared modules take paths and data as arguments and never look at their own location (the audit guide's rule for shared scripts).

## Why

- **The two `verify_key.py` files are a fork.**
  - Study-tools `scripts/verify_key.py` (added 2026-11-25, `80ce02c1`, 1003 lines) was adapted from the courses file (added 2026-11-04, `ce99ea08`, 940 lines).
  - Measured 2026-11-27: 36 top-level names are shared. 7 are byte-identical (`Tag`, `Reading`, `bare_root`, `open_db`, `pos_agrees`, `split_cells`, `write_report`) and 29 have diverged (`reading_matches` 0.97, `DpdDb` 0.78, `classify_row` 0.70, …). 13 names exist only in study-tools, 16 only in the courses.
  - Neither file names the other. `EXAMPLE-CONFLICT` exists only in the courses file.
- **The courses `verify_key.py` also copies the example matcher from `sbs_sync.py`** (marked "twin").
- **`sbs_sync.check_key` is tied to course keys** (SQL on `class_*`, `parse_key` inside it). Its pairing and issue logic are generic.
- **`cmd_check`'s `--since` logic** is inline, not a function.
- `tools/printer.py` is byte-identical in both repos (checked 2026-11-27), so shared code may use `from tools.printer import printer as pr`. Prefer that the core returns data and the front ends print.

## Tasks

### A. `sbs_sync.py`: make the check reusable

1. Split `check_key` into:
   - `load_rows(con, group, where, params)`: rows in one shape (id, lemma, pos, source, example, translation or `""`, example_1, example_2) for any group in `GROUPS`;
   - `compare(sentences, rows, label) -> (issues, summary)`: the pairing and issue logic, unchanged. TRANS is skipped when both translations are empty.

   `check_key` stays as a thin wrapper.
2. Move the `--since` logic into `new_since(issues_now, issues_then)` (plus the git read as `text_at(path, rev)`), so study-tools' `sbs_check.py` imports it instead of copying it.
3. `Sentence` stays the public input type. Add a docstring line saying that study-tools builds it too, so its fields must stay stable.
4. Optional (owner): `sbs_sync.py backup <ids…> --out <file>`, a guarded JSON backup of whole `sbs` rows that refuses to overwrite. Both repos' guides then name one command.

### B. `dpd_check.py`: one DPD layer for both verifiers

1. **Read both files first.** Write a table in the plan with every function of both verifiers' DPD layers, marked `core` / `courses-only` / `study-only`, with a reason for each. Expected core:
   - `Tag`, `Reading`, `DpdFinding`, `slot`, `norm_token`, `parse_tag`;
   - `reading_matches`, `eligible_word`, `key_pos_tokens`, `pos_agrees`, `bare_root`;
   - `DpdDb` (with `example_headwords`), `classify_row`, `example_conflict`;
   - `report_line`, `sort_key`, `write_report`, `open_db`.

   The core is the **union** of both versions' behaviour. Where they differ, take a parameter, not a branch on the repo:
   - study-tools' `dialect` (`tag` / `dpd`);
   - `dpd_grammar_problems`;
   - the root group;
   - the sutta `ID` cell as an extra headword id.
2. Define a minimal row protocol the core reads: word, pos, grammar, root, sentence, extra ids, key. Each front end's `Row` satisfies it. Study-tools' `Row` gains `sentence`, `sutta_id` and the source label, filled by `page_rows` / `tsv_rows`. Handoff 4 reuses those fields.
3. The example matcher comes from `sbs_sync` (sibling import). Delete the copy in the courses `verify_key.py` and its twin comments.
4. Both front ends import the core with the same line, `from kamma.edits.scripts.dpd_check import …`. In study-tools this goes through the existing folder link `kamma/edits/scripts`; no file link is needed (corrected 2026-11-27; handoff 1's redundant `scripts/sbs_sync.py` link is removed). Study-tools' structural layer and parsers stay local. So do the courses' numbering check and key parser.
5. **Study-tools gets `EXAMPLE-CONFLICT` from the core.** Its docstring bucket list, README entry and `kamma/tech.md` → Table Verification are updated. The data work that follows (re-evaluating applied rows, verdicts) is handoff 3, not this thread.
6. **Tests.**
   - Courses: `tests/test_verify_key.py` loads the script by path, where the sibling import fails. Either run the CLI as a subprocess (as `tests/test_dpd_lookup.py` does), or set a pytest `pythonpath`. That repo's `tests/` is gitignored, so say so in the report.
   - Study-tools: `tests/test_verify_key.py` (tracked) imports `scripts.verify_key` and `scripts.dpd_check`. Add the fixtures:
     - `kallaṃ` in SN22.59 as `adj nt.nom.sg` gives EXAMPLE-CONFLICT, as `ind` gives none, and the adj row with an unrelated sentence gives none;
     - a per verse row and a TSV row each have one positive and one negative case.

### C. Proof that nothing changed

- **Courses:** before and after, run `verify_key.py --course all` and `--course all --dpd --report` and `sbs_sync.py check` on every key file. The outputs must be **byte-identical**.
- **Study-tools:** before and after, run `uv run python scripts/verify_key.py` and `--dpd --report temp/…`. The outputs must be byte-identical **except for the new EXAMPLE-CONFLICT rows**. Report those as a count per source, and spot-check 5.
- If a difference shows up, the core lost a behaviour of one side. Fix the core; never "accept the new output".

## Constraints

- No DB writes. No `docs/` or TSV changes in either repo.
- The Python gate in each repo, on each touched file: ruff check --fix, ruff format, pyright, pyrefly `--min-severity warn`, and targeted pytest by path.
- Run the gate on a shared file from **one** repo only (the courses). Never run ruff on study-tools' `scripts/` folder as a whole; it would follow the links.
- Get the owner's approval before the plan's core/local table is implemented. That table is the architecture decision of this thread.
- No commits by the agent. Draft one commit message per repo.

## How we'll know it's done

- `grep -n "twin of" kamma/edits/scripts/*.py` is empty.
- Neither verifier defines a function that is in `dpd_check.py`. Check with an AST name diff.
- The proof outputs in section C pass.
- `readlink -f kamma/edits/scripts` (study-tools) points at the courses folder, and `git ls-files -s scripts/ | grep ^120000` (study-tools) is empty.
- AGENTS.md in both repos names the shared modules and says "edit in dpd-pali-courses; it is linked into study-tools".

## Out of scope

- Shared rules / guide / skill (handoff 6).
- The study-tools data work: handoffs 3 and 5.
- A single verifier CLI for both repos. The formats differ too much; the front ends stay local.
