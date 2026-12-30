# Spec: shared scripts work in each repo alone

**Thread:** `20261230_shared_file_builds` · **Type:** bug fix · **GitHub issue:** none · **Draft:** `kamma/archive/draft/shared-file-in-github-builds.md`

## Overview

study-tools and dpd-pali-courses ("courses") share some scripts through symlinks that point from one repo into the other. The links work only on the owner's computer, where both repos are present. On GitHub, and for anyone who has one repo, they are broken.

`deploy_site.yaml` and `generate_documents.yaml` worked around this by downloading `tools/clean_markup.py` from courses at a fixed commit. On 2026-12-30 study-tools used a new function (`mark_underlines`), the commit number was old, and both builds failed after the push. No local check could see it, because the local file was not the file that GitHub used.

**Solution.** Six shared scripts become real files in both repos. Their home is courses. In study-tools a pre-commit hook compares each copy with the git history of its home and updates it, or stops the commit and says what to do.

## Request lines

- **R1** (user, 2026-12-30): "need to find the best way for the problem - without complicated order of push in repos etc"
- **R2** (draft, "What the owner wants"): "Commit and push each repo in any order, at any time, with nothing to remember: no number to raise, no push order, no extra step."
  - Answer (user, 2026-12-30): "yes" (accepts that R2, commit and push in any order, is checked on GitHub at the owner's push)
- **R3** (draft): "A simple solution. A new rule in `AGENTS.md` is not a solution."
- **R4** (draft): "If something is still wrong, it should show before the push, not after it."
- **R5** (user, 2026-12-30, dictated): "so Seah is good only we need to consider that poly course report as well as study tool rapper potentially can be used on as a machine where there's no such thing as two of them together. It's only locally I have both of them so what do you suggest in those case so what can be suggested so it would not harm the work of other users as well as it would implement that what you suggest - as well as can you please check anything else in those repos would not work if there is only one - so I don't speak about the skill like edit it audit - I must speak about the content so it's still possible and anyway can we maintain these things that we do synchronization of all things which right now synchronized and also we do not break the workflow of any anyone else"
  - Answer (user, 2026-12-30): "yes" (to real files for `clean_markup.py`, `verify_pdf_content.py`, `grammar_check.py`, `rewrite_english.py`; the skills keep their links; `verify_key.py` is left alone)
- **R6** (user, 2026-12-30): "How we know which copy has been changed latest and which to copy - We need to think about some good system which will help us to track that. There's no way I can keep it in mind because I may work with different agents on different projects and they may overlook whatever has been changed"
  - Answer (user, 2026-12-30): "Okay, looks good." (to one home in courses plus the sync check described below)
- **R7** (user, 2026-12-30): "Now I should know any other files in any of these repos affected by that and needed to be included in this new system?"
  - Result of the check: `tools/printer.py` and `scripts/fix_heading_hierarchy.py` are added; see Shared files.
- **R8** (user, 2026-12-30, after the review): "fix all leftovers"

## Shared files

| File | Today | Why it is in the list |
|---|---|---|
| `tools/clean_markup.py` | link in study-tools | imported by the site, PDF and DOCX builds |
| `scripts/verify_pdf_content.py` | link in study-tools | content check |
| `scripts/grammar_check.py` | link in courses | content check |
| `scripts/rewrite_english.py` | link in courses | content tool |
| `tools/printer.py` | real in both, identical | every shared script calls it |
| `scripts/fix_heading_hierarchy.py` | real in both, one line differs | part of both site builds; the `green_tmr` fix in courses never reached study-tools |

`tests/test_grammar_check.py` moves to courses with its script, as the tests of the other shared scripts already live there.

## What it should do

1. The six files are real files in both repos, with the same text.
2. The two workflows build from the checkout alone; the download step is gone.
3. At every commit in study-tools, `scripts/sync_shared_files.py` compares each copy with courses:

   | Found | Action |
   |---|---|
   | same as the committed or the on-disk version in courses | nothing |
   | an older committed version of courses | writes the committed version, stops the commit once |
   | edited only in study-tools | stops the commit: copy it to courses |
   | changed in both | stops the commit: merge by hand |
   | courses is not at `../../dpd-pali-courses` | nothing, exit 0 |

   It replaces a copy only if that exact text is in the history of courses, so an edit cannot be lost. It never takes uncommitted work and never writes into courses.
4. When `clean_markup.py` is in a study-tools commit, the four test files that use it run first.
5. The docs in both repos describe this.

## Assumptions and uncertainties

**Verified on 2026-12-30** (scratch clones, not the real repos):
- study-tools without courses: the link fails to import (`ModuleNotFoundError`), as on GitHub. With a real file, preprocessing, `mkdocs build --strict`, PDFs, DOCX and the 23 affected tests pass.
- courses without study-tools: preprocessing, `mkdocs build --strict` and `kamma/edits/scripts/verify_key.py` exit 0. Only the two links are broken. No courses workflow uses them.
- With a link, all pre-commit hooks passed on a commit that would fail on GitHub. With a real file that was not staged, pyright refused the commit.
- The sync script gave the right result in nine cases on real file history; in pre-commit it stopped an unrelated commit once, kept unstaged changes, and passed after `git add`. It takes about 0.15 s.
- A home version without a function that study-tools uses is stopped by the tests in point 4.
- `rewrite_english.py` as a real file fails pyrefly in courses with two findings; the two-line fix in the plan passes in both repos.
- All links that leave either repo were listed, also gitignored ones, and all files with the same path were compared. dpd-db has no links into either repo.

**Assumed:** the repos stay in their present folders. If one is moved, the check skips silently.

**Not verified:** a real GitHub run (needs the owner's push); `grammar_check.py` and `rewrite_english.py` in courses beyond `--help` and the grammar tests.

## Constraints

- Other users have only one repo: nothing may stop their builds or commits.
- Never write to a path while it is still a link: that changes the other repo.
- Do not touch files of other sessions. The owner commits and pushes.
- An unrelated study-tools commit may stop once and get one more file. The owner accepted this.

## How we'll know it's done

- A copy of study-tools alone builds the site, PDFs and DOCX; a copy of courses alone builds its site, and its two scripts start.
- The sync check updates an old copy, refuses an edit and is silent without courses.
- After the owner's push, in any order, both study-tools workflows pass.

## What's not included

- The links of the `edit-all` and `audit` skills (`kamma/edits/`, `kamma/audit/`, the two agents, `feedback.tsv`): they stay links.
- `scripts/verify_key.py`, `sbs_check.py`, `epub_check.py` and five test files in study-tools: they need the edit skill's code. No build or hook calls them. `kamma/drafts/automatic-checks.md` decides about them.
- Sibling scripts that differ on purpose (`check_sutta_links.py`, `generate_*.py`, `markup_hook.py` and others in courses `AGENTS.md`).
- Fonts and Anki images that are the same in both repos: nothing depends on the other repo.
