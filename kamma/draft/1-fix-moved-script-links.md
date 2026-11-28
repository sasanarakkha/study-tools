# Handoff 1: symlink the moved DPD/SBS scripts

**Created:** 2026-11-26 · **Revised:** 2026-11-27 (plain symlinks only, as for `audit-guide.md` and `kamma/audit/scripts`; no packaging change) · **Run with:** `/kamma:quick` · **Order:** first; handoffs 3–6 depend on it (handoff 2 runs in the other repo and can go in parallel)
**Background:** `kamma/draft/0-overview.md`

**Status: implemented** on 2026-11-27 in commit `fix: link moved dpd/sbs scripts from dpd-pali-courses`. Tasks 1–5 are done. Task 6 was dropped by the owner (`key-link-test.md` is handled in another thread). `kamma/audit/prompt.md` is out of scope.

## Problem

Commit `6fcf6a75` in `../../dpd-pali-courses` moved `dpd_lookup.py` and `sbs_sync.py` from `kamma/audit/scripts/` to `kamma/edits/scripts/` with `git mv`, and left no symlink behind. In this repo `kamma/audit/scripts` is a folder symlink to `../../../../dpd-pali-courses/kamma/audit/scripts`, so three things now fail:

- `uv run python kamma/audit/scripts/dpd_lookup.py <lemma>` fails with `can't open file …/kamma/audit/scripts/dpd_lookup.py` (verified 2026-11-26).
- The shared `kamma/audit/audit-guide.md` (also a symlink) now tells agents to run `uv run python kamma/edits/scripts/dpd_lookup.py`. This repo has no `kamma/edits/`.
- This repo's own code (handoffs 3–5) needs to **import** functions from `sbs_sync.py`. The owner's rule is link, don't copy.

`kamma/audit/scripts/` still holds `mech_checks.py`, `key_vs_ex.py`, `verify_rows.py` and `merge_audit.py`. These keep working.

## Decision: two plain symlinks, the same kind as the existing ones

The owner works locally only, on one machine. Plain symlinks into the sibling checkout have worked for `kamma/audit/audit-guide.md` and `kamma/audit/scripts/`, so the same kind of link is used here:

```
kamma/edits/scripts  -> ../../../../dpd-pali-courses/kamma/edits/scripts       (folder link, for running)
scripts/sbs_sync.py  -> ../../../dpd-pali-courses/kamma/edits/scripts/sbs_sync.py   (file link, for importing)
```

The folder link is the twin of `kamma/audit/scripts`. It sits at the same depth, so it uses the same `../../../../` prefix; check it with `readlink -f`. It makes the commands in the shared audit guide work as written: `kamma/edits/scripts/dpd_lookup.py`, and `sbs_sync.py show/find/set/…`.

The file link is needed because a folder link only lets you *run* a script. To *import* from it, Python must find the module, and this repo's code imports from the `scripts` package (hatch `packages = ["tools", "scripts"]`). With `scripts/sbs_sync.py` linked, `scripts/verify_key.py`, `scripts/sbs_check.py` and the tests can write `from scripts.sbs_sync import example_matches`. No `sys.path` hack and no `pyproject.toml` change is needed.

**Tested 2026-11-27** on a throwaway hatch project in the scratchpad, with the same `packages` and a file link in `scripts/` pointing outside the project:
- the import works from the project root and from another folder;
- pyright resolves it, and its negative control (importing a name that does not exist) gives an error.
- pyrefly gave 0 errors on both the good file and the negative control, so it does not check this. That is not a failure under the gate, but say so in the report.

`sbs_sync.py` imports only the standard library, so it behaves the same whether it is run from `kamma/edits/scripts/` or imported as `scripts.sbs_sync`.

### Things to know about the folder link

- It also exposes the courses' own `kamma/edits/scripts/verify_key.py`. That script checks the course keys in dpd-pali-courses (its root is found from its real path), not this repo. The audit guide names it only under "Project-specific checks → dpd-pali-courses". AGENTS.md must say in one clause: this repo's verifier is `scripts/verify_key.py`.
- Nothing of this repo's own may be put in `kamma/edits/scripts/`, because through the folder link it would land in dpd-pali-courses. This repo's scripts go in `scripts/`.

### Things to know about the file link in `scripts/`

- It must be edited in dpd-pali-courses, never here. Editing it here edits the courses file anyway, because the link points there.
- The pre-commit hooks (ruff, ruff-format, …) use `types: [python]`. pre-commit tags a symlink as `symlink`, not as `python`, so the hooks skip it. Check this once with `uv run pre-commit run --files scripts/sbs_sync.py`: it should show "(no files to check)" for the Python hooks. Run the gate commands on files by name, as the project rule already says; never run `ruff format scripts/` on the whole folder.

## Tasks

1. **Links.** Create the two links. Check:
   - `readlink -f kamma/edits/scripts scripts/sbs_sync.py` points into dpd-pali-courses;
   - `git ls-files -s kamma/audit/scripts` shows how the existing link is tracked (mode `120000`). The new links are tracked the same way.
2. **Import check.** Run this from the repo root and again from `temp/`. It must print the courses path:

   ```
   uv run python -c "import scripts.sbs_sync as s; print(s.__file__, s.example_matches)"
   ```

   Then run `uv run python scripts/verify_key.py` (exit 0) and `uv run pytest tests/test_verify_key.py -v`, to show nothing else changed.
3. **Live references.** Update every live reference to `kamma/audit/scripts/dpd_lookup.py`, and any to `sbs_sync.py`.
   - `AGENTS.md` → Material Audits, the symlink bullet. Say that:
     - `kamma/edits/scripts/` is a folder symlink into `../../dpd-pali-courses/kamma/edits/scripts/`, like `kamma/audit/scripts/`;
     - `scripts/sbs_sync.py` is a file symlink to the same `sbs_sync.py`, so this repo's code can import it (`from scripts.sbs_sync import …`);
     - all of them are edited in dpd-pali-courses;
     - this repo's verifier is `scripts/verify_key.py`, not `kamma/edits/scripts/verify_key.py`.

     Change the example command to `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …`.
   - `README.md`: check whether the Script Registry names the audit/edit helpers. If it does, update them. If it does not, add `dpd_lookup.py` and `sbs_sync.py`, one line each, with the path and "symlinked from dpd-pali-courses".
   - `kamma/tech.md`: grep for the old path and update it.
   - Do **not** edit `kamma/archive/`, `kamma/lessons.md`, the audit files' historical method sections or `kamma/audit/scratch/`.
   - `kamma/audit/prompt.md` is the owner's untracked file. **Report** its stale path (step 5 "Verify before applying"); do not edit it.
4. **AGENTS.md principle** (one bullet under Project Principles):

   > **Shared tools and rules live in dpd-pali-courses and are symlinked here:** whatever both repos need (scripts, shared modules, guide text) has one home in `../../dpd-pali-courses` and is linked into this repo, as `kamma/audit/` already is. Edit it there. This repo keeps locally only what is specific to its own files. Where a local adaptation cannot be avoided, both files carry a note naming the sibling and saying "change both".

   Handoffs 2 and 6 add further links (`scripts/dpd_check.py`, `kamma/edits/common.md`). This bullet already covers them.
5. **`.gitignore`.** Add `kamma/edits/handoff.md`, `kamma/edits/history/` and `kamma/edits/backups/` now, as in the courses repo, so a later SBS backup can never be committed by accident. Handoffs 5 and 6 rely on these lines.

   Note: `kamma/edits/` is a real folder here; only `kamma/edits/scripts` is a link. So these paths are local to this repo. Today `git check-ignore kamma/edits/backups/x` finds nothing.
6. **Optional, owner gate.** `kamma/draft/key-link-test.md` looks used up by `a5a64aef`, and `uv run python scripts/verify_key.py` exits 0 today.
   - Run `uv run python scripts/check_sutta_links.py` (it needs the network; results are cached in `temp/`).
   - If it passes, propose to the owner: delete the draft (`git rm`), and change `kamma/tech.md` → Table Verification ("the current content baseline is tracked in `kamma/draft/key-link-test.md`") to say the baseline is 0 findings.
   - Do this only after a yes.

## Verification

- `uv run python kamma/edits/scripts/dpd_lookup.py kallaṃ --sentence "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallaṃ nu taṃ samanupassituṃ"`: the `kallaṃ | ind` line is prefixed `EXAMPLE`.
- `uv run python kamma/edits/scripts/sbs_sync.py show 20715 --group discourses`: prints the SN22.59 row.
- Run both again from another folder (`cd temp && uv run python ../kamma/edits/scripts/dpd_lookup.py kallaṃ`). The courses lesson from `6fcf6a75`: "moving scripts across folders changes repo-root detection and cross-repo symlinks; run the script from another cwd".
- The import check from task 2.
- The pre-commit check of the link from "Things to know".
- `git grep -n "kamma/audit/scripts/dpd_lookup\|kamma/audit/scripts/sbs_sync" -- ':!kamma/archive' ':!kamma/lessons.md' ':!kamma/audit/scratch'` finds nothing in live files. List any hits left in audit method sections for the owner.
- `git status --short`: only the intended files, plus the owner's untracked `kamma/audit/prompt.md` and the drafts.
- No Python file is written, so the ruff/pyright/pyrefly gate does not apply. Say so in the report.

## Out of scope

- Any change in dpd-pali-courses (handoff 2).
- The shared DPD-check core and `EXAMPLE-CONFLICT` (handoff 2).
