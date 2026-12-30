# Spec: leftovers from the releases quick run (2026-12-30)

> **Not approved:** confirm with the user before you start.

## What is wrong

1. **Dead `.ods` link.** `docs/5-anki/other/reading-common-pali-phrases.md`, "You can download ODS file of analysis here", returns 404. The file is in no release, and a search of `~/Documents` found no copy. Certain. The owner agreed to keep the sentence until the file is found. Never remove the sentence without the owner's approval.

Items 2 to 4 are CodeRabbit questions about other work already on `main`. **Not checked.**

2. `kamma/edits/guide.md`: the step that removes old-audit rows for the same place may also remove an unresolved second finding there.
3. `kamma/audit/units/per-52.md`: its findings quote the old notation, so they may stop matching after the notation conversion (`kamma/audit/units/index.md` describes the step).
4. `kamma/threads/20261222_sheet_comments/plan.md`: a cell edited directly in the sheet, with no open comment, may get no decision before the sheet is retired.
