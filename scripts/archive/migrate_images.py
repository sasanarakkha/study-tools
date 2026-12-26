"""One-time script: rename images, update markdown refs, archive orphaned images."""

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
                pr.amber(f"already renamed: {old} → {new}")
            else:
                errors.append(f"missing source: {src}")
            continue
        git_mv(src, dst)
        updated = update_md_refs(old, new)
        pr.amber(f"  {old} → {new} ({updated} files updated)")
        renamed += 1
    if errors:
        pr.no(f"{len(errors)} errors")
        for e in errors:
            pr.amber(e)
        sys.exit(1)
    else:
        pr.yes(f"{renamed} renamed")

    pr.green("archive orphans")
    archived = 0
    for name in ORPHANS:
        src = IMAGES_DIR / name
        if not src.exists():
            pr.amber(f"already gone: {name}")
            continue
        git_mv(src, ARCHIVE_DIR / name)
        archived += 1
    pr.yes(f"{archived} archived")


if __name__ == "__main__":
    main()
