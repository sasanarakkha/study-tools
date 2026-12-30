"""Keep this repo's copies of the shared scripts equal to their home, dpd-pali-courses (run by the pre-commit hook)."""

import os
import subprocess
import sys
from pathlib import Path

from tools.printer import printer as pr

ROOT = Path(__file__).resolve().parent.parent
HOME = ROOT.parent.parent / "dpd-pali-courses"
SHARED = [
    "tools/clean_markup.py",
    "tools/printer.py",
    "scripts/fix_heading_hierarchy.py",
    "scripts/verify_pdf_content.py",
    "scripts/grammar_check.py",
    "scripts/rewrite_english.py",
]

ADVICE = {
    "behind": "updated from dpd-pali-courses; add it and commit again",
    "edited": "differs from dpd-pali-courses; pull it first, then copy your edit there, its home",
    "both": "edited here and in dpd-pali-courses; merge by hand",
}


def git(repo: Path, *args: str) -> str:
    """Output of a git command in a repo."""
    cmd = ["git", "-C", str(repo), *args]
    # a hook may set these, and they would win over -C
    hook_vars = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
    env = {k: v for k, v in os.environ.items() if k not in hook_vars}
    return subprocess.run(
        cmd, capture_output=True, text=True, check=True, env=env
    ).stdout


def versions(repo: Path, name: str) -> set[str]:
    """Hashes of every committed version of a file."""
    return {
        line.split()[0]
        for line in git(repo, "rev-list", "--objects", "HEAD", "--", name).splitlines()
        if line.endswith(f" {name}")
    }


def state(
    mine: str, home: str, home_disk: str, my_past: set[str], home_past: set[str]
) -> str:
    """Compare version hashes: same, behind (older home version), edited (only here) or both."""
    if mine in (home, home_disk):
        return "same"
    if mine in home_past:
        return "behind"
    return "edited" if home == home_disk and home in my_past else "both"


def main() -> int:
    if not HOME.is_dir():
        return 0
    pr.green_tmr("shared scripts")
    messages: list[str] = []
    for name in SHARED:
        here, there = ROOT / name, HOME / name
        home = git(HOME, "rev-parse", f"HEAD:{name}").strip()
        result = state(
            git(ROOT, "hash-object", str(here)).strip(),
            home,
            git(HOME, "hash-object", str(there)).strip(),
            versions(ROOT, name),
            versions(HOME, name),
        )
        if result == "behind":
            here.write_text(git(HOME, "cat-file", "blob", home), encoding="utf-8")
        if result != "same":
            messages.append(f"{name}: {ADVICE[result]}")
    if not messages:
        pr.yes("ok")
        return 0
    pr.no(f"{len(messages)} files")
    for message in messages:
        pr.amber(message)
    return 1


if __name__ == "__main__":
    sys.exit(main())
