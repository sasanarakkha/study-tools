"""Replace outdated SBS per-analysis footer navigation with internal prev/index/next links."""

import argparse
import re
from pathlib import Path

from tools.printer import printer as pr

DIR = Path('docs/6-pali-class/sbs-per-analysis')
INDEX = '../sbs-per-analysis.md'
FEEDBACK = 'https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY/viewform?'

NAV_PATTERNS = [
    re.compile(r'next chant', re.IGNORECASE),
    re.compile(r'docs\.google\.com'),
    re.compile(r'\[table of content\]', re.IGNORECASE),
    re.compile(r'^\s*\\\>'),
    re.compile(r'ovāda-pāṭimokkha gāthā', re.IGNORECASE),
]


def is_nav_line(line: str) -> bool:
    return any(p.search(line) for p in NAV_PATTERNS)


def strip_footer(lines: list[str]) -> list[str]:
    i = len(lines) - 1
    while i >= 0 and not lines[i].strip():
        i -= 1
    changed = True
    while changed and i >= 0:
        changed = False
        while i >= 0 and is_nav_line(lines[i]):
            i -= 1
            changed = True
        while i >= 0 and not lines[i].strip():
            i -= 1
            changed = True
    return lines[:i + 1]


def make_nav(prev_path: Path | None, next_path: Path | None) -> str:
    parts = []
    if prev_path:
        parts.append(f'[← previous chant]({prev_path.name})')
    parts.append(f'[index]({INDEX})')
    parts.append(f'[Feedback]({FEEDBACK})')
    if next_path:
        parts.append(f'[next chant →]({next_path.name})')
    return ' | '.join(parts)


def process_file(path: Path, prev_path: Path | None, next_path: Path | None, dry_run: bool) -> bool:
    content = path.read_text(encoding='utf-8')
    lines = content.splitlines()

    stripped = strip_footer(lines)
    nav = make_nav(prev_path, next_path)
    new_lines = stripped + ['', nav, '']
    new_content = '\n'.join(new_lines)

    if new_content == content:
        return False

    if not dry_run:
        path.write_text(new_content, encoding='utf-8')
    return True


def main():
    parser = argparse.ArgumentParser(description='Update SBS per-analysis navigation footers.')
    parser.add_argument('--dry-run', action='store_true', help='Preview without writing')
    args = parser.parse_args()

    per_files = sorted(DIR.glob('per-*.md'))
    post = DIR / 'post-patimokkha.md'
    sequence = per_files + ([post] if post.exists() else [])

    pr.green(f"Updating navigation in {len(sequence)} files")
    changed = 0

    for i, path in enumerate(sequence):
        prev_p = sequence[i - 1] if i > 0 else None
        next_p = sequence[i + 1] if i < len(sequence) - 1 else None
        updated = process_file(path, prev_p, next_p, args.dry_run)
        if updated:
            changed += 1
            label = 'DRY RUN: ' if args.dry_run else ''
            pr.amber(f"  {label}{path.name}")

    if args.dry_run:
        pr.amber(f"DRY RUN: {changed} files would be updated")
    else:
        pr.yes(f"Done: {changed} files updated")


if __name__ == '__main__':
    main()
