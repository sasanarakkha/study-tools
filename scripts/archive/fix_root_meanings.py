"""Set the root meanings of the Patimokkha TSV to the DPD wording listed by verify_roots.py."""

import argparse
import csv
import io
import re
from collections import Counter
from pathlib import Path

from scripts.generate_patimokkha import strip_anki_number
from tools.printer import printer as pr

TSV = Path("data/patimokkha_word_by_word.tsv")
REPORT = Path("temp/bhikkhu-patimokkha_roots.tsv")
CHANGES = Path("temp/root_meanings_changes.tsv")
EXPECTED = 651

# Owner decisions of 2026-12-31: words the checker leaves ambiguous (word, root).
DECIDED = {
    ("samudācareyya", "√car"): "act, behave",
    ("-cāriṃ", "√car"): "act, behave",
    ("-cariyā", "√car"): "act, behave",
    ("cara-", "√car"): "move, walk",
    ("-nicchārakaṃ", "√car"): "move, walk",
    ("cārittaṃ", "√car"): "move, walk",
    ("obhāseyya", "√bhās"): "speak",
    ("bhāseyya", "√bhās"): "speak",
    ("bhāsati", "√bhās"): "speak",
    ("-dharaṃ", "√dhar"): "hold, carry, endure",
}
# Owner decision: the checker's finding on this word is a false alarm.
KEPT = {("kappiyaṃ-", "√kapp")}

Key = tuple[str, str, str]


def plain_word(cell: str) -> str:
    """Reduce a Pali cell of a page or of the TSV to the bare word."""
    return strip_anki_number(re.sub(r"</?b>|[*\\]", "", cell).strip()).strip()


def read_findings() -> tuple[dict[Key, str], Counter[Key], list[str]]:
    """Map (word, root, meaning) of each finding to its new meaning."""
    targets: dict[Key, str] = {}
    counts: Counter[Key] = Counter()
    errors: list[str] = []
    decided: set[tuple[str, str]] = set()
    pages: dict[str, list[str]] = {}
    with REPORT.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            path = row["file"]
            if path not in pages:
                pages[path] = Path(path).read_text(encoding="utf-8").split("\n")
            cells = pages[path][int(row["line"]) - 1].split("|")
            word = plain_word(cells[1])
            pair = (word, row["root"])
            if pair in KEPT:
                continue
            target = row["suggested"]
            if pair in DECIDED:
                decided.add(pair)
                if target and target != DECIDED[pair]:
                    errors.append(f"{pair}: checker says {target}")
                target = DECIDED[pair]
            key = (word, row["root"], row["current"])
            if not target:
                errors.append(f"{key}: no target")
            elif targets.setdefault(key, target) != target:
                errors.append(f"{key}: two targets")
            counts[key] += 1
    errors += [
        f"{pair}: decision without a finding" for pair in DECIDED.keys() - decided
    ]
    return targets, counts, errors


def plan_changes(
    raw: str, targets: dict[Key, str]
) -> tuple[str, list[list[str]], Counter[Key], list[str]]:
    """Return the new text, the changed rows and the number of rows per key."""
    lines = io.StringIO(raw, newline="").readlines()
    reader = csv.reader(lines, delimiter="\t")
    header = next(reader)
    word_at, root_at = header.index("pali"), header.index("root")
    abbrev_at = header.index("abbrev")

    output = lines[: reader.line_num]
    changes: list[list[str]] = []
    found: Counter[Key] = Counter()
    errors: list[str] = []
    abbrev = ""
    start = reader.line_num
    for row in reader:
        record = "".join(lines[start : reader.line_num])
        start = reader.line_num
        abbrev = row[abbrev_at].strip() or abbrev
        match = re.fullmatch(r"(√\S+) \((.+)\)", row[root_at])
        if match:
            root, current = match[1], match[2]
            key = (plain_word(row[word_at]), root, current)
            if key in targets:
                found[key] += 1
                old = f"\t{row[root_at]}\t"
                if record.count(old) != 1:
                    errors.append(f"line {start}: root cell not found once")
                record = record.replace(old, f"\t{root} ({targets[key]})\t")
                changes.append(
                    [str(start), abbrev, key[0], root, current, targets[key]]
                )
        output.append(record)
    return "".join(output), changes, found, errors


def main() -> int:
    """Check the report against the TSV and, with --apply, write the new meanings."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write the TSV")
    args = parser.parse_args()

    pr.green_tmr("match findings with TSV rows")
    targets, counts, errors = read_findings()
    raw = TSV.read_bytes().decode("utf-8")
    text, changes, found, row_errors = plan_changes(raw, targets)
    errors += row_errors
    errors += [
        f"{key}: {counts[key]} findings, {found[key]} rows"
        for key in counts
        if counts[key] != found[key]
    ]
    if len(changes) != EXPECTED:
        errors.append(f"{len(changes)} changes, expected {EXPECTED}")
    if errors:
        pr.no(f"{len(errors)} errors")
        for error in errors:
            pr.amber(error)
        return 1
    pr.yes(f"{len(changes)} cells")

    with CHANGES.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["line", "abbrev", "word", "root", "current", "new"])
        writer.writerows(changes)

    if args.apply:
        pr.green_tmr("write the TSV")
        TSV.write_bytes(text.encode("utf-8"))
        pr.yes("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
