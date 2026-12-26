"""Insert missing column header rows into Pāli grammar tables across three class directories."""

import argparse
import re
from pathlib import Path

from tools.printer import printer as pr

HEADER_4 = "| Pāli | POS | Grammar | English |"
HEADER_5 = "| Pāli | POS | Grammar | English | Construction |"
HEADER_6 = "| ID | Pāli | POS | Grammar | English | Construction |"

DIVIDER_RE = re.compile(r'^\|\s*---\s*(\|\s*---\s*)+\|$')


def count_columns(line: str) -> int:
    return line.count('---')


def correct_header(cols: int) -> str:
    if cols >= 6:
        return HEADER_6
    if cols >= 5:
        return HEADER_5
    return HEADER_4


def process_file(path: Path, dry_run: bool) -> int:
    content = path.read_text(encoding='utf-8')
    lines = content.splitlines()
    new_lines: list[str] = []
    changes = 0

    for line in lines:
        if DIVIDER_RE.match(line.strip()):
            prev_content = ''
            prev_idx = -1
            for j in range(len(new_lines) - 1, -1, -1):
                if new_lines[j].strip():
                    prev_content = new_lines[j]
                    prev_idx = j
                    break

            cols = count_columns(line)
            header = correct_header(cols)

            if not prev_content.startswith('|'):
                # No header at all — insert one
                new_lines.append(header)
                changes += 1
            elif prev_content.strip() != header and 'Pāli' in prev_content:
                # Wrong-column header — fix it in place
                new_lines[prev_idx] = header
                changes += 1

        new_lines.append(line)

    if changes == 0:
        return 0

    new_content = '\n'.join(new_lines)
    if content.endswith('\n'):
        new_content += '\n'

    if not dry_run:
        path.write_text(new_content, encoding='utf-8')

    return changes


def main():
    parser = argparse.ArgumentParser(description='Add or fix column header rows in Pāli grammar tables.')
    parser.add_argument('--dry-run', action='store_true', help='Preview without writing files')
    args = parser.parse_args()

    target_dirs = [
        Path('docs/6-pali-class/advanced'),
        Path('docs/6-pali-class/sbs-per-analysis'),
        Path('docs/6-pali-class/suttas'),
    ]

    total_files = 0
    total_changes = 0

    for d in target_dirs:
        files = sorted(d.glob('*.md'))
        pr.green(f"{d} ({len(files)} files)")
        for f in files:
            changes = process_file(f, dry_run=args.dry_run)
            if changes > 0:
                total_files += 1
                total_changes += changes
                label = 'DRY RUN: ' if args.dry_run else ''
                pr.amber(f"  {label}{f.name} — {changes} header(s)")

    if total_files == 0:
        pr.yes("All table headers correct — nothing to do.")
    elif args.dry_run:
        pr.amber(f"DRY RUN: {total_changes} changes across {total_files} files")
    else:
        pr.yes(f"Done: {total_changes} headers fixed/added across {total_files} files")


if __name__ == '__main__':
    main()
