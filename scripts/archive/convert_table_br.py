"""Rewrite <br> in pali-class table rows as ` / `; a dry run unless --apply is given."""

import argparse
import re
from pathlib import Path

from tools.markup_hook import in_scope
from tools.printer import printer as pr

FENCE = re.compile(r"^\s*(```|~~~)")
TAG = re.compile(r"<br\s*/?>")
LEADING = re.compile(r"((?<!\\)\|) *(?:<br\s*/?> *)+")
TRAILING = re.compile(r" *(?:<br\s*/?> *)+((?<!\\)\|)")
MIDDLE = re.compile(r"\s*<br\s*/?>\s*")
IGNORED = re.compile(r"<br\s*/?>|/|\s")


def convert(text: str) -> tuple[str, int]:
    """Return the text with table-row <br> written as ` / `, and how many tags were handled."""
    out: list[str] = []
    fenced = False
    count = 0
    for line in text.split("\n"):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and line.lstrip().startswith("|") and TAG.search(line):
            count += len(TAG.findall(line))
            line = LEADING.sub(r"\1 ", line)
            line = TRAILING.sub(r" \1", line)
            line = MIDDLE.sub(" / ", line)
        out.append(line)
    return "\n".join(out), count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write the changes")
    args = parser.parse_args()

    pr.green_tmr("converting table <br>")
    changes: list[tuple[Path, str, int]] = []
    for path in sorted(Path("docs").rglob("*.md")):
        if not in_scope(path.as_posix()):
            continue
        old = path.read_bytes().decode("utf-8")
        new, count = convert(old)
        if not count:
            continue
        if IGNORED.sub("", old) != IGNORED.sub("", new):
            raise ValueError(f"text would change in {path}; nothing written")
        changes.append((path, new, count))

    if args.apply:
        for path, new, _ in changes:
            path.write_bytes(new.encode("utf-8"))
    total = sum(count for _, _, count in changes)
    mode = "converted" if args.apply else "dry run"
    pr.yes(f"{mode}: {total} tags in {len(changes)} files")
    for path, _, count in changes:
        pr.amber(f"{count:5} {path}")


if __name__ == "__main__":
    main()
