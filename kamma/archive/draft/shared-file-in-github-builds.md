# Draft: a shared file from dpd-pali-courses breaks the GitHub build

**Created:** 2026-12-30 · **Run with:** `/kamma:1-plan` on a Pro model · **Related issues:** none · **Waits for:** nothing · **Overlaps with:** `kamma/drafts/automatic-checks.md` (same root cause; decide both together)

**This draft describes the problem. The solution is not chosen yet.**

## Problem

The owner works in two repos, study-tools and dpd-pali-courses. `tools/clean_markup.py` is needed by both. Its real file is in dpd-pali-courses; study-tools has only a symlink to it.

- **On the owner's computer** the symlink always gives the current file, even a version that is not committed yet. So everything works.
- **On GitHub** only study-tools is checked out and the symlink points to nothing. `deploy_site.yaml` and `generate_documents.yaml` therefore download the file from dpd-pali-courses at a fixed commit number, written in both workflow files.

When the shared file changes and study-tools starts to use the change, somebody must remember to raise the number in both workflows. Nothing warns if it is forgotten: all local checks pass, and the error shows only after the push, when the deploy fails.

## What happened on 2026-12-30

1. dpd-pali-courses `29f430d0` added `mark_underlines` to `clean_markup.py`.
2. study-tools `3a7b50d0` used it in `tools/markup_hook.py`. The number in the workflows stayed at `94fbacdc` (2026-11-14).
3. After the push both workflows failed: `ImportError: cannot import name 'mark_underlines' from 'tools.clean_markup'`. The old site stayed online.
4. `209667c9` raised the number to `29f430d0` in both files, and both workflows passed. This repairs this one case, not the cause.

## What the owner wants

- Commit and push each repo in any order, at any time, with nothing to remember: no number to raise, no push order, no extra step.
- A simple solution. A new rule in `AGENTS.md` is not a solution.
- If something is still wrong, it should show before the push, not after it.

## Facts to use

- `clean_markup.py` is small (39 lines, imports only `re`) and has changed once since the workflows started to download it on 2026-12-24.
- In study-tools it is imported by `tools/markup_hook.py`, `scripts/generate_pdfs.py` and `scripts/generate_docx.py`. In dpd-pali-courses it is imported by the scripts of the same names and by `tests/test_clean_markup.py`.
- It is the only symlinked file that the two GitHub builds download. The others (`scripts/verify_pdf_content.py`, `kamma/edits/`, `kamma/audit/`, the audit agents) are used locally, but `automatic-checks.md` wants to run tests on GitHub that need some of them.
- dpd-pali-courses is public, so GitHub can download from it without a password.
- study-tools already has pre-commit hooks (`.pre-commit-config.yaml`), including one that regenerates files and adds them to the commit.
- The project rule in `AGENTS.md` is that shared code has one home in dpd-pali-courses and is linked here. A solution that changes this needs the owner's agreement.

## Ideas so far (none approved)

| Idea | Good | Bad |
|---|---|---|
| Download from `main` instead of a fixed commit | smallest change; no number to raise | push order still matters: study-tools pushed first fails. **The owner rejected it for this reason** |
| Keep a real copy in study-tools, refreshed by a pre-commit hook from the local dpd-pali-courses | any push order works; GitHub needs no download; each commit holds the version it was tested with | two copies; the hook must run also when only the shared file changed; a manual edit of the copy must be prevented |
| Real copy without automation, with a test that compares both files | simple | somebody must still copy the file by hand |
| Clone the whole dpd-pali-courses in the workflows (idea in `automatic-checks.md`) | all symlinks work, tests too; **not tested on GitHub** | with a fixed commit the same number problem; with `main` the same push order problem |
| Git submodule or a shared Python package | standard tools | more steps to remember; heavy for one small file |

First impression, to be tested and not a decision: the copy refreshed by a hook is the only idea in the table that meets the wish for any push order without manual steps.

## Questions for the planning session

- Does the chosen way also serve `automatic-checks.md`, or does that draft need its own?
- Does dpd-pali-courses have the same problem in the other direction? `scripts/grammar_check.py` and `scripts/rewrite_english.py` are real here and linked there. Not checked whether a build there needs them.
- What happens when the owner commits study-tools while the shared file in dpd-pali-courses is changed but not committed?

## To correct together with the solution

- `kamma/tech.md` and `README.md` describe the download at a fixed commit.
- dpd-pali-courses `AGENTS.md` → Sibling scripts in study-tools says that a change to `clean_markup.py` "also reaches the study-tools site at its next build". With the fixed number this is not true.

## Check

1. Change the shared file in dpd-pali-courses and use the change in study-tools. Push study-tools first: both workflows must pass.
2. Repeat in the other order.
3. Skip the step that brings the new version over (for example, switch off the hook): something must fail before the push.
