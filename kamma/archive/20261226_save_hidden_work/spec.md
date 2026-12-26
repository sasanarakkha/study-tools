# Spec: save hidden work in Git

Source: `kamma/draft/project-organization-audit.md`, step 1 only. No GitHub issue.

**Overview.** `.gitignore` hides 108 files that exist only on this Mac: 83 in `kamma/archive/`, 20 in `scripts/archive/`, 4 tests and the `CLAUDE.md` link. The thread makes Git track them.

**Verified on 2026-12-26**
- The rules that hide them are `tests/`, `archive` (matches at any depth) and `ClAUDE.md` (matches because this Mac ignores case).
- The 4 hidden tests pass (90 tests), and ruff is clean on them. Pre-commit skips `scripts/archive/`, so its 6 lint errors do not block a commit.
- Pattern search: no keys, passwords or email addresses in the three folders. The repo is public.
- A push of these files starts no workflow: none of their paths is in a trigger.

**Changes from the audit draft**
- **One more hidden file.** `tests/test_dpd_example_rule.py` imports `kamma/audit/scratch/dpd_example_rule.py`, which is also ignored, so the test would fail in a new clone. It is a finished one-time tool: move it to `scripts/archive/`. Total: 109 files.
- **No owner check of Google links.** The 3 documents and forms linked by ID are already in tracked public files. The remaining link is only a `...` placeholder.
- **Leave the `/Users/deva/` paths as they are.** They are in 19 hidden files, but 6 tracked public files already show the same path. Editing old records would hide nothing.

**Assumptions**
- **Open, owner decides before the commit:** may all of `kamma/archive/` be public? Recommended: yes. The pattern search cannot judge private remarks in the text. If no: add `/kamma/archive/` to `.gitignore`, commit only the other files, and back the folder up elsewhere.
- Commits alone do not protect against losing the Mac. The work is safe only after a push.

**Done when** an export of the staged files contains `CLAUDE.md`, all 16 test files and both archives, the 4 tests pass there, and the commits are on GitHub.

**Not included:** the rest of `kamma/audit/scratch/` (over 600 working files, ignored on purpose), lint fixes in archived scripts, the changed `pat-audit-tsv.md`, the untracked drafts and `20261222_sheet_comments/` (audit step 6).
