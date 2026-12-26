# Plan: Image Rename, SBS Study Restoration, and Asset Verification

## Architecture Decisions

- **Two-script separation**: `migrate_images.py` is one-time (not wired into preprocessing); `verify_assets.py` is permanent and added to `web_preprocessing.sh`. Mixing them would require stripping migration logic later.
- **Phase order**: Phase 1 writes the new SBS file using the new image names so the migration script (Phase 2) never needs to touch it — images referenced in new files are immediately correct.
- **Manual HTML rewrite before running migration**: `study-ways.md` (DHP) and `1-ru-pali-vocab.md` are rewritten by hand (Tasks 2.2–2.3) because regex replacement of nested `<ul>/<li>/<p>` HTML is fragile. The migration script only handles bulk string-replace of filenames and `git mv`.
- **`git mv` for all moves**: Preserves git history for renamed and archived images.
- **`archive/images/` at project root**: Outside `docs/` (not included in built site) and outside `kamma/` (not workflow-specific).
- **`verify_assets.py` matches markdown `![]()` only**: After migration, no HTML img tags remain in docs/, so no need to parse HTML in the permanent script.

---

## Phase 1 — Restore SBS Study Ways Content

### Task 1.1 — Create `docs/5-anki/1-sbs/study-ways.md`
- [x] Create file at exact path `docs/5-anki/1-sbs/study-ways.md`.
  Write this exact content (note: uses NEW image names — already correct, migration won't touch it):

```markdown
# Recommended ways of studying SBS Pāḷi-English Vocab

## 1. Use the order of the Recitation Book

- Read analysis of the first chant.
- Then study words from this chant.
- After this, go to the next chant.
- Better to go with the order of the Recitation Book.

Benefits: you will cover all words consistently.

## 2. Study chants that you are interested in

Using this method you are at risk of missing some words, because they have been added in the order of the Recitation Book, and if a word appears later it is not always added again.

- Read the analysis of the chant that you like to study.
- In Anki go to **Browse**

![Anki Browse SBS Vocab deck](../../assets/images/anki-browse-sbs-vocab-deck.png)

- Select deck **SBS Pāḷi-English Vocab** in the left panel
- Select all cards with **Ctrl + A**
- Right click and choose **Toggle Suspend** (Ctrl + J)

Now all cards are inactive for study.

![Anki Browse SBS chant tags](../../assets/images/anki-browse-sbs-chant-tags.png)

- Select the chant you want to study among the tags in the left panel
- Select all cards with **Ctrl + A**
- Right click and choose **Toggle Suspend** (Ctrl + J)

![Anki Browse SBS chant selected](../../assets/images/anki-browse-sbs-chant-selected.png)

Now all cards from the selected chant will appear in your Anki daily routine. After you finish them, you may repeat the process with another chant and so on.

If English is not your first language, it is recommended to translate words into your native language. There is an empty field called "native" that you can fill in — it is preserved across updates. See [available language add-ons](../9-native.md).

[Back to this deck](1-sbs-vocab.md)
```

  → verify: `grep "anki-browse-sbs-vocab-deck" docs/5-anki/1-sbs/study-ways.md` returns a match; `grep "<img\|<ul\|<li" docs/5-anki/1-sbs/study-ways.md` returns nothing

### Task 1.2 — Update link in `docs/5-anki/1-sbs/1-sbs-vocab.md`
- [x] In `docs/5-anki/1-sbs/1-sbs-vocab.md`, find the line:
  `- [Recommended ways of studying this deck](../5-dhp/study-ways.md)`
  Change to:
  `- [Recommended ways of studying this deck](study-ways.md)`
  → verify: `grep "study-ways" docs/5-anki/1-sbs/1-sbs-vocab.md` prints `(study-ways.md)` with no `5-dhp` in the result

### Phase 1 verification
- [x] `grep -r "5-dhp/study-ways" docs/5-anki/1-sbs/` — must return nothing

---

## Phase 2 — One-Time Image Migration

### Task 2.1 — Create `archive/images/`
- [x] Run: `mkdir -p archive/images`
  → verify: `ls archive/images` — directory exists (empty)

### Task 2.2 — Rewrite `docs/5-anki/5-dhp/study-ways.md` to pure markdown
- [x] Replace the entire content of `docs/5-anki/5-dhp/study-ways.md` with:

```markdown
# Recommended way of studying this deck

- First read a selected vagga from the Dhammapada in the Pāḷi and in [the analysis](https://buddhism.lib.ntu.edu.tw/DLMBS/en/lesson/pali/lesson_pali3.jsp)
- In Anki go to **Browse**

![Anki Browse DHP deck](../../assets/images/anki-browse-dhp-deck.png)

- Select the deck **DHP Vocab** in the left panel
- Select all cards with **Ctrl + A**
- Right click and choose **Toggle Suspend** (Ctrl + J)

Now all cards are inactive for study.

![Anki Browse DHP vagga selected](../../assets/images/anki-browse-dhp-vagga.png)

- Select the deck **DHP Vocab** in the left panel
- Select the vagga by searching for the name of the vagga (e.g. appamādavaggo) in this deck or just the number of the Dhammapada verse (e.g. 016)
- Select all cards with **Ctrl + A**
- Right click and choose **Toggle Suspend** (Ctrl + J)

Now all cards from the selected vagga will appear in your Anki daily routine. After you finish them, you may repeat the process with another vagga and so on.

[Back to this deck](1-dhp-vocab.md)
```

  → verify: `grep "<img\|<ul\|<li\|<p>" docs/5-anki/5-dhp/study-ways.md` — returns nothing

### Task 2.3 — Fix raw HTML img tag in `docs/5-anki/10-dps/1-ru-pali-vocab.md`
- [x] In `docs/5-anki/10-dps/1-ru-pali-vocab.md` at line 16, replace:
  `<img width="895" height="382" alt="image" src="../../assets/images/asset-7a09c7f7.png" />`
  With:
  `![Anki Russian Pali import settings](../../assets/images/anki-ru-pali-import-settings.png)`
  → verify: `grep "<img" docs/5-anki/10-dps/1-ru-pali-vocab.md` — returns nothing

### Task 2.4 — Write `scripts/migrate_images.py`
- [x] Create `scripts/migrate_images.py` with this exact content:

```python
"""One-time script: rename images, update markdown refs, archive orphaned images."""

import re
import subprocess
import sys
from pathlib import Path

from tools.printer import printer as pr

PROJECT_ROOT = Path(__file__).parent.parent
IMAGES_DIR = PROJECT_ROOT / "docs/assets/images"
DOCS_DIR = PROJECT_ROOT / "docs"
ARCHIVE_DIR = PROJECT_ROOT / "archive/images"

RENAMES = {
    "2022-04-17-20-04.png": "anki-browse-dhp-deck.png",
    "2022-04-19-15-03.png": "anki-browse-dhp-vagga.png",
    "2024-01-01-15-10.png": "anki-browse-outdated-cards.png",
    "2024-10-25-16-36.png": "anki-import-field-mapping-native.png",
    "2024-10-25-16-38.png": "anki-import-overview-new-notes.png",
    "2024-10-25-16-40.png": "anki-browse-extra-notes-delete.png",
    "2024-10-26-12-11.png": "anki-custom-study-create.png",
    "2024-10-26-12-12.png": "anki-custom-study-options.png",
    "2024-10-26-12-12-1.png": "anki-custom-study-search-filter.png",
    "2024-12-03-18-33.png": "anki-browse-test-filter.png",
    "asset-7a09c7f7.png": "anki-ru-pali-import-settings.png",
    "asset-61687980.png": "anki-ru-pali-csv-import.png",
    "cloumn-for-your-native-language.png": "anki-import-file-dialog.png",
    "additions.png": "dpd-sbs-additions.png",
    "gh-e976350e79.png": "anki-browse-sbs-vocab-deck.png",
    "gh-48a4c95587.png": "anki-browse-sbs-chant-tags.png",
    "gh-52849fb72d.png": "anki-browse-sbs-chant-selected.png",
}

ORPHANS = [
    "gh-050557d294.png",
    "gh-1479678aef.png",
    "gh-480af08e5a.png",
    "gh-5c58acf41d.png",
    "gh-5e369ffd50.png",
    "gh-7be6a4c41f.png",
    "gh-7fda63aca1.png",
    "gh-80da8fc1d0.png",
    "gh-ad61ef3180.png",
    "gh-b263566c3e.png",
    "gh-c1a2792747.png",
    "gh-c6926c0417.png",
    "gh-f190a1b637.png",
    "dpd_sbs_dark.png",
    "dpd_sbs_light.png",
]


def git_mv(src: Path, dst: Path) -> None:
    subprocess.run(["git", "mv", str(src), str(dst)], check=True)


def update_md_refs(old: str, new: str) -> int:
    count = 0
    for md in sorted(DOCS_DIR.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        if old in text:
            md.write_text(text.replace(old, new), encoding="utf-8")
            count += 1
    return count


def main() -> None:
    errors = []

    pr.green("rename images")
    renamed = 0
    for old, new in RENAMES.items():
        src = IMAGES_DIR / old
        dst = IMAGES_DIR / new
        if not src.exists():
            if dst.exists():
                pr.warning(f"already renamed: {old} → {new}")
            else:
                errors.append(f"missing source: {src}")
            continue
        git_mv(src, dst)
        updated = update_md_refs(old, new)
        pr.warning(f"  {old} → {new} ({updated} files updated)")
        renamed += 1
    if errors:
        pr.no(f"{len(errors)} errors")
        for e in errors:
            pr.warning(e)
        sys.exit(1)
    else:
        pr.yes(f"{renamed} renamed")

    pr.green("archive orphans")
    archived = 0
    for name in ORPHANS:
        src = IMAGES_DIR / name
        if not src.exists():
            pr.warning(f"already gone: {name}")
            continue
        git_mv(src, ARCHIVE_DIR / name)
        archived += 1
    pr.yes(f"{archived} archived")


if __name__ == "__main__":
    main()
```

  → verify: file exists at `scripts/migrate_images.py`

### Task 2.5 — Run migration script
- [x] Run: `uv run python scripts/migrate_images.py`
  → verify:
  - `ls docs/assets/images/` — shows only new names; no date-named, hash-named, or `gh-*` files
  - `ls archive/images/` — shows 15 files
  - `grep -r "2022-04-17-20-04\|asset-7a09c7f7\|cloumn-for\|additions\.png\|gh-e976" docs/` — no results

### Task 2.6 — Final HTML check
- [x] Run: `grep -r "<img" docs/`
  → verify: command returns no output

### Phase 2 verification
- [x] `git diff --stat` — shows 17 renames in `docs/assets/images/` and 15 moves to `archive/images/`

---

## Phase 3 — Permanent Asset Verification Script

### Task 3.1 — Write `scripts/verify_assets.py`
- [x] Create `scripts/verify_assets.py` with this content:

```python
"""Verify all image references in docs/ point to existing files."""

import re
import sys
from pathlib import Path

from tools.printer import printer as pr

PROJECT_ROOT = Path(__file__).parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
IMG_REF_RE = re.compile(r"!\[.*?\]\(([^)]+)\)")


def main() -> None:
    pr.green("verify assets")
    broken = []

    for md_file in sorted(DOCS_DIR.rglob("*.md")):
        content = md_file.read_text(encoding="utf-8")
        for match in IMG_REF_RE.finditer(content):
            path_str = match.group(1)
            if path_str.startswith(("http://", "https://")):
                continue
            resolved = (md_file.parent / path_str).resolve()
            if not resolved.exists():
                broken.append(f"{md_file.relative_to(PROJECT_ROOT)}: {path_str}")

    if broken:
        pr.no(f"{len(broken)} broken")
        for item in broken:
            pr.warning(item)
        sys.exit(1)

    pr.yes("ok")


if __name__ == "__main__":
    main()
```

  → verify: `uv run python scripts/verify_assets.py` exits 0 and prints `ok`

### Task 3.2 — Add to `scripts/web_preprocessing.sh`
- [x] Append to `scripts/web_preprocessing.sh` after the last `uv run` line:

```bash
# Verify all image assets are intact
uv run python scripts/verify_assets.py
```

  → verify: `tail -4 scripts/web_preprocessing.sh` shows the new line

### Task 3.3 — Add `scripts/verify_assets.py` to README.md script registry
- [x] In `README.md`, add an entry for `verify_assets.py` in the script registry section.
  → verify: `grep "verify_assets" README.md` returns a match

### Phase 3 verification
- [x] `bash scripts/web_preprocessing.sh` — completes without error, last line of output includes `ok`
