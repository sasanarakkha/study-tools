# Spec: courses audit leftovers (20261229_courses_audit_leftovers)

No GitHub issue.

## Overview

Bring three fixes from the dpd-pali-courses project audit (its commit `7a24f9e3`, thread `20261227_project_audit_fixes`) into this repo. "courses" = `../../dpd-pali-courses`.

## Request lines

From `kamma/drafts/project-audit-leftovers.md` (deleted after this spec was saved, with the owner's approval):

- R1: "`scripts/web_preprocessing.sh` still calls `scripts/clean_dead_links.py`, which can delete text: it removes the whole line of a list item with a broken link. The courses repo removed that script. Suggested: the same removal."
- R2: "`scripts/generate_pdfs.py`: the courses version now stops with a clear message when a font file is missing. Suggested: the same check."
- R3: "`scripts/verify_key.py`: the default database path contains a home folder. The courses version defaults to `../dpd-db/dpd.db` from the repo location and also reads `$DPD_DB`. Suggested: the same default."
  - Question: also fix the two home-folder paths in `scripts/epub_check.py`? (recommended: yes)
  - Answer (user, 2026-12-29): "yes"
- R4: "The PDF footer may have no font set in `@page` → `@bottom-center`, as was the case in the courses repo. Not checked."

## What it should do

1. (R1) Delete `scripts/clean_dead_links.py` and its call in `scripts/web_preprocessing.sh`. Remove "link repair" from the script's description in README.md.
   Effect: a broken link is no longer deleted silently. MkDocs warns about it, and the deploy (`mkdocs build --strict`) stops until it is fixed.
2. (R2) `scripts/generate_pdfs.py` stops with `Missing font file: <path>` when a font named in `identity/sbs-pdf-fonts.css` does not exist. It is the same function as in courses (`check_font_files`), and `--html-only` skips it.
3. (R3) `DEFAULT_DPD` in `scripts/verify_key.py` becomes the shared `sbs_sync.DB`, and the docstring is updated. `sbs_sync` already reads `$DPD_DB`, else uses `dpd-db/dpd.db` beside the courses repo. `scripts/sbs_check.py` already gets its path this way.
4. (R3, answer) `INDEX` and `CORPUS` in `scripts/epub_check.py` are built from the repo location instead of a home folder. They are not the database, so `$DPD_DB` does not apply.
5. (R4) No change: there is nothing to fix (see Verified facts).

## Verified facts

- R1: the script is called only from `web_preprocessing.sh`, which the deploy workflow and `scripts/cl/sbs-build-website` run.
- R1: `docs/` has 0 broken local links now (2026-12-29), so the removal changes no page.
- R1: the script also has a bug. It takes feedback URLs ending in `.md` for broken links (136 now). None is in a list item, so nothing is deleted today, but such a list line would be.
- R1: in a small test site, MkDocs warned about a broken link in a list item.
- R2: all 4 Inter font files exist in `identity/fonts/` and are tracked in git.
- R3: `../dpd-db` would be wrong here, because this repo is one folder deeper. `sbs_sync.DB` gives the right existing file.
- R4: the PDF CSS has no `@bottom-center` and no page counter, so the PDFs have no footer. The three built PDFs contain only Inter fonts.

## Assumptions & uncertainties

- Not run while planning: a full `web_preprocessing.sh`, because it writes to `docs/`. The plan runs it and checks the diff.

## Constraints

- No text in `docs/` may be lost.
- Nothing is edited in courses.
- The validation commands in AGENTS.md must pass for each changed Python file.

## How we'll know it's done

- `web_preprocessing.sh` and `mkdocs build --strict` pass, with no lost text in `docs/`.
- No reference to `clean_dead_links` remains outside `kamma/`.
- A new test fails before the font check exists and passes after it. A normal PDF build still works.
- `verify_key.py --dpd` finds the database by default and follows `$DPD_DB` when it is set.
- `epub_check.py` gives the same output as before, and no `/Users/` path remains in `scripts/` outside `scripts/archive/`.

## What's not included

- Page numbers or a footer in the PDFs (a new feature).
- Old mentions of `clean_dead_links` in `kamma/archive/`.
