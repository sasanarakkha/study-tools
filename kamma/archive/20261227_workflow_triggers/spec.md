# Spec: workflow triggers and shared code

Source: `kamma/draft/project-organization-audit.md`, step 2 only. No GitHub issue.

## Overview

The three GitHub workflows start at the wrong times and use shared code that nobody reviewed for this repo. This thread corrects the triggers, the release choice and the source of the two shared files, `tools/printer.py` and `tools/clean_markup.py`.

## Request lines

- R1: "@kamma/draft/project-organization-audit.md"
  - The audit asks for one thread per step. Step 1 is complete, so this thread is step 2. The owner approved this scope with the plan on 2026-12-27.

## Behavior before this thread

- `generate_documents.yaml` has no branch limit: a push to any branch that touches `docs/6-pali-class/` replaces the PDFs in the public release. It does not run when the PDF script, `tools/`, the PDF styles or the dependencies change.
- Its upload step uses `gh release list --limit 1`, which can pick an unpublished draft.
- `deploy_site.yaml` does not run when `tools/`, `scripts/`, `pyproject.toml` or `uv.lock` change, and builds without `--strict`.
- All three workflows replace the tracked `tools/printer.py` with the one from `dpd-db-sbs`.
- `deploy_site.yaml` and `generate_documents.yaml` download `clean_markup.py` from the courses' `main`. In this repo that file is a symlink into dpd-pali-courses, which GitHub does not check out.

## What it should do

1. PDFs are built only for a push to `main` that touches a listed path, for a pushed `artifacts-*` tag, or by hand.
2. The PDF path list also has `scripts/generate_pdfs.py`, `tools/**`, `identity/sbs-pdf*.css`, `identity/fonts/**`, `pyproject.toml`, `uv.lock` and the workflow file itself.
3. PDFs go to the release from `gh release view --json tagName -q .tagName`: the published latest release, which the site links to.
4. The site path list also has `tools/**`, `scripts/**`, `pyproject.toml` and `uv.lock`. The build uses `--strict`.
5. No workflow downloads or restores `tools/printer.py`.
6. Both `clean_markup.py` downloads use courses commit `94fbacdc61a21e31531d108bfee5331c6c4211ea`.
7. `kamma/tech.md` explains the fixed commit.

## Assumptions and uncertainties

Checked on 2026-12-27:

- The tracked `printer.py` has every method of the `dpd-db-sbs` version.
- `clean_markup.py` at the fixed commit equals the local file and the courses' `main`.
- `mkdocs build --strict` passes.
- The releases of 2026-07-11 and 2026-12-04 each started a PDF build by tag push, although the workflow has a path list.
- `gh release view` without a tag returned `artifacts-04.12.2026_00-27-42`, which is marked latest.
- `scripts/generate_patimokkha.py`, `scripts/fix_pali_tables.py` and their test do not import `clean_markup.py`, so the Pātimokkha workflow needs no download.

Not checked on GitHub:

- The tag trigger together with the new branch limit. Confirm it at the next release.
- `regen_patimokkha.yaml` is tested only locally. Its first real run is the owner's next one.

Cost of the fixed commit: the owner's Mac follows the courses folder, but GitHub uses the fixed version. After a courses change, the number must be raised in both workflows, or the two builds differ.

## Constraints

- Never add the branch limit without the tag limit: a new release would then get no PDFs.
- Do not change anything in `docs/`.
- Committing, pushing and deleting a remote branch each need the owner's yes. A push to `main` with these files deploys the site and replaces the PDFs in the public release.

## How we'll know it's done

- The local rehearsal of all three workflows passes, and a broken link makes the strict build fail.
- A push of the commit to a test branch starts no PDF run.
- After the push to `main`, both workflows pass and the three PDFs have a new date.

## What's not included

Steps 3 to 8 of the audit. This includes the `pr.warning` crash in `scripts/generate_docx.py` (step 3) and the checks workflow (step 5).
