# Draft: housekeeping

Two steps of the organization audit, not planned yet: finished threads and stashes, and small cleanups.

## finished threads and stashes (organization audit, step 6)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:3-review` and `/kamma:4-finalize` on the named threads · **Related issues:** #21 · **Waits for:** the owner's look at the PDFs · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

- `20260520_pdf_docx_pali_class`: review PASSED. Finalize it.
- `20260619_pdf_docx_improvement_loop`: all cycles are done, but it was never reviewed. Run `/kamma:3-review`, then finalize. After that, ask the owner whether #21 can be closed, since DOCX generation is switched off in the workflow.
- Both produce files for the owner, so the owner must confirm the look of the PDFs before archiving.
- The stash of 2026-06-02 (18 files, mostly the first PDF and DOCX scripts) looks replaced by later commits. Compare it with `HEAD` and ask the owner before dropping it.

### Decisions for the owner

1. Is the look of the PDFs confirmed?
2. Can #21 be closed after the review?
3. Can the stash of 2026-06-02 be dropped, after the comparison with `HEAD`?

## small cleanups (organization audit, step 8)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:quick` · **Related issues:** none · **Waits for:** nothing; can be done at any time · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

- `temp/pali-english-recitations` (641 MB) is a clean clone with nothing uncommitted. Delete it if the owner no longer uses it.
- `temp/site_nohook` and `temp/site_check` (46 MB each) look like old test builds. Ask first.
- `dpd_operations.log` is 9.4 MB and grows with every script run. Empty it, or limit its size in `printer.py`.
- In `pyproject.toml`, move ruff, pyright, pyrefly, pytest and pre-commit to a `dev` dependency group, and remove the blank lines.
- Three videos in `docs/assets/videos/` (17 MB) are not used by any page. Link them or leave them; do not delete them (data preservation rule).

### Decisions for the owner

1. Can `temp/pali-english-recitations` be deleted?
2. Can `temp/site_nohook` and `temp/site_check` be deleted?
