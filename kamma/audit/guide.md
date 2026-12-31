# Pali-class audit guide

Read `kamma/audit/audit-guide.md` first; this file adds what is specific to this repo. Entry point for agents: the `audit` skill (`.claude/skills/audit/SKILL.md`, local) and AGENTS.md → Material Audits. The audit guide, the scripts, `kamma/audit/decisions.md` and the two agents are links into `../../dpd-pali-courses`; edit them there.

## Start of a run

See `kamma/audit/audit-guide.md` → Modes, Start of a run. A unit is one per page, one sutta page, or the whole Pātimokkha TSV.

## Units and files

| Unit | Source | Name of the unit |
| --- | --- | --- |
| a numbered per page | `docs/6-pali-class/sbs-per-analysis/per-NN-….md` | `per-NN`, e.g. `per-03` |
| a per page without a number | `pubbakicca-analysis.md`, `post-patimokkha.md`, `word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md` in the same folder | `pubbakicca`, `post-patimokkha`, `anumodana` |
| a sutta page | `docs/6-pali-class/suttas/sn-22/22-59.md`, `mn-107-….md` | `sn22.59`, `mn107` |
| a stub page | `nidana-samyutta-sn-12.md`, `asankhata-…-sn-43.md`, `maggasamyutta-…-sn-45.md`, `bojjhangasamyutta-…-sn-46.md`, `satipatthana-…-sn-47.md` in `suttas/` | `sn12`, `sn43`, `sn45`, `sn46`, `sn47` |
| the Pātimokkha | `data/patimokkha_word_by_word.tsv` | `patimokkha` |

- The name is the same everywhere: the unit file, the section in `decisions.md` (`## per-03`) and the row number (`per-03-01 F`).
- No unit: the index pages `khandha-samyutta-sn-22.md`, `salayatana-samyutta-sn-35.md` and `sacca-samyutta-sn-56.md` in `suttas/`, which hold only links, and `docs/6-pali-class/bhikkhu-patimokkha/`, which is generated from the TSV.
- Unit file: `kamma/audit/units/<unit>.md`, made when the unit is audited for the first time. It is updated in place and never archived.
- Index: `kamma/audit/units/index.md`.
- Old rows that were dropped, with the reasons: `kamma/audit/units/dropped.md`. It is not a unit file.
- Decisions file: `kamma/audit/decisions.md`. Print what concerns `per-03`, with the general decisions: `awk -v u=per-03 '/^## /{p=($2=="Many"||$2==u)} p' kamma/audit/decisions.md`. Which general decisions hold here: `kamma/edits/common.md` → Record of decisions, What holds where.
- Improvements: `kamma/edits/improvements.md`, one file for both skills and both repos.
- State of a run: `kamma/audit/scratch/STATE.md`.
- Source root of the locations: `docs/6-pali-class` for pages (`sbs-per-analysis/per-03-homage-to-the-buddha.md:45`), `data` for the TSV (`patimokkha_word_by_word.tsv:5827`).
- Order of the tables in a unit file: the rows of the page by line; one change in many lines. In `patimokkha` there is one table per section of the rules.

## Pali-class checks

- Edit guide: `kamma/edits/guide.md` (apply modes). What to record as a decision: `kamma/edits/common.md` → Rules, Record of decisions.
- Mechanical checks: `uv run python kamma/audit/scripts/mech_checks.py docs/6-pali-class/sbs-per-analysis` and the same for `docs/6-pali-class/suttas`.
- Tables and TSV: `uv run python scripts/verify_key.py` (must exit 0). For DPD also the advisory report `uv run python scripts/verify_key.py --folder <per|sutta|tsv> --dpd --report temp/<name>.tsv` (IMPOSSIBLE, NOT-FOUND and other rows).
- Root meanings: `uv run python kamma/edits/scripts/verify_roots.py --folder docs/6-pali-class/<sbs-per-analysis|suttas> --report temp/<name>_roots.tsv`.
- SBS: `uv run python scripts/sbs_check.py <page or folder>`. The Pātimokkha has no SBS sync.
- Sutta links: `uv run python scripts/check_sutta_links.py <page or folder>`.
- Excerpts: `uv run python kamma/audit/scripts/verify_rows.py docs/6-pali-class kamma/audit/units/<unit>.md`; for `patimokkha` the source root is `data`.

## Columns

Each page keeps the columns it has (`kamma/edits/common.md` → Which key style). A missing construction or root column is no finding.

## Stub pages

The pages of SN 12, 43, 45, 46 and 47 hold mostly the `ID` and the words, with an empty analysis. That is future work, not an error: audit only the rows that are filled in.

## Pātimokkha

- The whole TSV is one unit, read by section of the rules (columns `abbrev` and `source`), one slice per section or part of a section. Every finding is about the TSV, never about the generated pages.
- **Applying waits for #31** (thread `kamma/threads/20261222_sheet_comments`), which changes the same TSV, and for the notation scripts (`units/index.md` → Order of the work). The audit itself was done on 2026-12-30.

## Old audits

The first audit of a unit under this guide takes over what is still open for it in the old audits:

| Old file | Units | Where the rows of a unit are |
| --- | --- | --- |
| `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md` | per pages | the table of the chant (`## 52 — …`), and the rows with the name of the page in "Fresh look" |
| `kamma/audit/sutta-audit/sutta-audit.md` | sutta pages | every row or line that names the page, in the first part and in "Fresh look" |
| `kamma/archive/audit/pat-audit-tsv.md` | `patimokkha` | closed on 2026-12-30: all rows are in `units/patimokkha.md` or dropped |

1. Count the old open rows of the unit.
2. Find each place again by the quoted word or text, not by the line number: the numbers are old, and many rows have none that `verify_rows.py` can check.
3. Decide each row against the rules of `common.md`, the general decisions and DPD. A status `undecided` that a rule or decision now settles is not asked again; for the policies see the table "Policies of the old per audit" in the index. A status `keep` or `adjust` is a hint, not an answer of the owner.
4. A row that is still valid becomes a row of the unit file, with a new number, `(old: 52-08)` at the end of `Problem`, and the exact new text in `Suggested`. Several old rows for one cell become one row.
5. A row that is not valid any more is dropped. Write it with its reason in `kamma/audit/units/dropped.md`, in the section of the unit.
6. Delete all rows of the unit from the old file, and correct its counts (in the per audit also the numbers in the table "Policies"). A row that concerns several units stays until the last of them is audited; take only this unit out of it. If the whole old file is one unit, its rows are not deleted: they stay in the file, with a line "Closed on <date>" under the title, because the `(old: …)` marks point to them.
7. Prove by count: rows taken over + rows dropped = rows deleted (or closed). Count the rows taken over by the `(old: …)` marks, each old number once, because one old row can be marked on several new rows: a plain search for `52-08` also finds the new number `per-52-08`. Write the three numbers in the index line of the unit.

When an old file has no open row left, it goes to `kamma/archive/audit/`.

## Rows that need no approval

`kamma/audit/audit-guide.md` → English fixes; Sure E, F and G rows. Here the synced data is the SBS table; for the TSV the pages are regenerated (`kamma/edits/guide.md` → TSV, regenerate, commit together).
