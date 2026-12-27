# Draft: finished threads and stashes (organization audit, step 6)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:3-review` and `/kamma:4-finalize` on the named threads · **Related issues:** #21 · **Waits for:** the owner's look at the PDFs · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

- `20260520_pdf_docx_pali_class`: review PASSED. Finalize it.
- `20260619_pdf_docx_improvement_loop`: all cycles are done, but it was never reviewed. Run `/kamma:3-review`, then finalize. After that, ask the owner whether #21 can be closed, since DOCX generation is switched off in the workflow.
- Both produce files for the owner, so the owner must confirm the look of the PDFs before archiving.
- The stash of 2026-06-02 (18 files, mostly the first PDF and DOCX scripts) looks replaced by later commits. Compare it with `HEAD` and ask the owner before dropping it.
- Commit the untracked `kamma/draft/sandhi-comp-parts-marking.md` and `kamma/threads/20261222_sheet_comments/`.

## Decisions for the owner

1. Is the look of the PDFs confirmed?
2. Can #21 be closed after the review?
3. Can the stash of 2026-06-02 be dropped, after the comparison with `HEAD`?
