# Handoff (2026-12-28, Opus 5.6)

**State:** All phases are done and the review passed on 2026-12-29 (`review.md`). Nothing is committed, in either repo.

**Next:** `/kamma:4-finalize`; the owner commits (messages under `plan.md` → 3.4, courses first; what not to stage: `plan.md` → Leftovers).

**Trial (2.9), checked again afterwards:** 27 rows in `kamma/audit/units/per-52.md`, `verify_rows.py` 46 OK, 0 FAIL; 13 old rows taken over + 1 dropped = 14 deleted; `docs/` and `data/` unchanged. Its rows are not applied in this thread. Rows 11, 12, 14 and 15 wait for the owner's answer when the unit is applied.

**Files changed in 2.1 to 2.8** (Phase 3 added `README.md` in both repos, and courses `AGENTS.md`, `kamma/tech.md`, `kamma/edits/guide.md`, `improvements.md`):
- courses: `kamma/edits/common.md`, `kamma/edits/guide.md`, `kamma/audit/audit-guide.md`, `kamma/audit/guide.md`, `kamma/audit/decisions.md` (head, and the source cell of two rows)
- study-tools: `kamma/audit/guide.md` and `kamma/audit/units/index.md` (new), `kamma/edits/guide.md`, `AGENTS.md`, `kamma/tech.md`

**Checked:** `decisions.py check` exits 0 in both repos; every "file → title" reference in the live guides exists; every link of the index resolves; 22 + 5 = 27 policies; no change in `docs/` or `data/`. **Not checked:** the apply modes in study-tools.

**For the owner:** M8 of the spec was wrong and is dropped (see `spec.md`). The seven questions of the index are answered (2026-12-28): `kamma/audit/decisions.md` → Many classes. Nothing of them is applied yet; the script work is in `kamma/drafts/sandhi-comp-parts-marking.md` and the index → Order of the work.
