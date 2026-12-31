"""One-time script: put borderless word rows of the APC key pages back into their tables."""

import re
import sys
from pathlib import Path

from tools.printer import printer as pr

PAGES = sorted(Path("docs/6-pali-class/advanced").glob("apc-key-to-*.md"))
HEADER = ["| Pāḷi | POS | Grammar | English |", "| --- | --- | --- | --- |"]
LOST_ROW = re.compile(r"^(\S+) (pron|noun|verb) ((?:1st|2nd|3rd)\.\S+)(?: (.+?))?\s*$")


def words(text: str) -> list[str]:
    """All words in order, without table borders and header rows."""
    lines = [line for line in text.split("\n") if line.strip() not in HEADER]
    return "\n".join(lines).replace("|", " ").split()


def restore(text: str) -> tuple[str, int, list[str]]:
    """Return the text with restored rows, their number and the rows with no table beside them."""
    source = text.split("\n")
    out: list[str] = []
    orphans: list[str] = []
    count = 0
    i = 0
    while i < len(source):
        if not LOST_ROW.match(source[i]):
            out.append(source[i])
            i += 1
            continue
        rows: list[str] = []
        while i < len(source) and (not source[i].strip() or LOST_ROW.match(source[i])):
            if match := LOST_ROW.match(source[i]):
                rows.append(f"| {' | '.join(g or '' for g in match.groups())} |")
            i += 1
        count += len(rows)
        before = next((line for line in reversed(out) if line.strip()), "")
        after_table = before.startswith("|")
        before_table = source[i : i + 2] == HEADER
        if after_table:
            while not out[-1].strip():
                out.pop()
        else:
            if not before_table:
                orphans += rows
            if out[-1].strip():
                out.append("")
            out += HEADER
        out += rows
        if before_table:
            i += 2
        else:
            out.append("")
    return "\n".join(out), count, orphans


def main() -> None:
    total = 0
    for page in PAGES:
        pr.green_tmr(page.name)
        old = page.read_text(encoding="utf-8")
        new, count, orphans = restore(old)
        if words(old) != words(new):
            pr.no("words changed, page not written")
            sys.exit(1)
        page.write_text(new, encoding="utf-8")
        total += count
        pr.yes(f"{count} rows")
        for row in orphans:
            pr.amber(f"own table, check by hand: {row}")
    pr.green(f"{total} rows restored")


if __name__ == "__main__":
    main()
