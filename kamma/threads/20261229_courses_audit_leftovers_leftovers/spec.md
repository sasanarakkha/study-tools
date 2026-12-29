> **Not approved:** confirm with the user before you start.

# Spec: leftovers of the courses audit leftovers thread

No GitHub issue. Both items come from thread `20261229_courses_audit_leftovers` (in `kamma/archive/`).

## Items

1. README.md (`web_preprocessing.sh` entry) and `kamma/tech.md` (Build Workflow, step 1) say the script localizes assets. It has no such step. Sure: the script was read in full.
2. `scripts/generate_pdfs.py`: `mark_wide_tables`, `remove_empty_thead` and `process_footnotes_for_pdf` have no callers; `post_process_html` does the same work itself. Sure of no callers: searched `scripts/`, `tools/` and `tests/` by name.
