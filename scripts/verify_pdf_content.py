"""
Verification script for PDF content integrity.
Extracts text from generated PDFs and compares it with source Markdown to ensure no data loss.
"""

# Shared with study-tools. Edit it in dpd-pali-courses; study-tools gets the new version at its next commit.

import os
import re
import argparse
import unicodedata
from collections.abc import Iterator

from pdfminer.high_level import extract_pages, extract_text
from pdfminer.layout import LTChar, LTContainer
from tools.printer import printer as pr


def normalize_pali(text):
    """Robust normalization for Pāḷi text comparison."""
    if not text:
        return ""
    text = unicodedata.normalize("NFD", text)
    # Remove diacritics
    text = "".join([c for c in text if not unicodedata.combining(c)])
    text = text.lower()
    # Strip all non-alphanumeric
    text = re.sub(r"[^a-z0-9]", "", text)
    return text


def is_ignored(word):
    """Words to ignore in verification (UI, metadata, artifacts)."""
    ignored = {
        "feedback",
        "provide",
        "suitable",
        "viewform",
        "google",
        "usp_url",
        "entry",
        "http",
        "https",
        "html",
        "mailto",
        "target",
        "blank",
    }
    return word.lower() in ignored or len(word) < 6


def verify_content(pdf_path, md_files, fuzzy=True):
    """Return source words absent from the PDF.

    `fuzzy` also accepts a word whose every 2nd letter occurs in order anywhere in
    the PDF. That hides real losses, so checking one PDF turns it off.
    """
    try:
        pdf_raw = extract_text(pdf_path)
        pdf_compact = normalize_pali(pdf_raw)
    except Exception as e:
        return [f"Error reading PDF: {e}"]

    missing_report = []

    for md_file in md_files:
        with open(md_file, "r", encoding="utf-8") as f:
            # Extract all words including Pāḷi diacritics
            text = re.sub(r"\]\([^)]*\)", "]", f.read())
        md_words = set(re.findall(r"\b[a-zāīūṃṅñṭḍṇḷļ]{6,}\b", text.lower()))

        for word in sorted(list(md_words)):
            if is_ignored(word):
                continue

            term = normalize_pali(word)
            if term not in pdf_compact:
                # FINAL FALLBACK: very flexible regex for badly broken words
                # e.g. "passiṃsu" -> "p...s...s"
                skeleton = ".*?".join(
                    [c for c in term if c.isalpha()][::2]
                )  # check every 2nd char
                if not fuzzy or not re.search(skeleton, pdf_compact):
                    missing_report.append(f"{word} ({os.path.basename(md_file)})")

    return missing_report


def iter_chars(item: object) -> Iterator[LTChar]:
    """Yield every character of a PDF layout item."""
    if isinstance(item, LTChar):
        yield item
    elif isinstance(item, LTContainer):
        for child in item:
            yield from iter_chars(child)


def find_clipped_text(pdf_path: str) -> list[str]:
    """Return one entry per page that has text beyond the page edge.

    A reader never sees such text, but text extraction still finds it.
    """
    report = []
    for number, page in enumerate(extract_pages(pdf_path), start=1):
        left, bottom, right, top = page.bbox
        outside = "".join(
            char.get_text()
            for char in iter_chars(page)
            if not char.get_text().isspace()
            and (
                char.x0 < left - 1
                or char.x1 > right + 1
                or char.y0 < bottom - 1
                or char.y1 > top + 1
            )
        )
        if outside:
            report.append(f"page {number}: {outside[:40]}")
    return report


def collect_md(path):
    """Return the file itself, or every .md file under a folder, sorted."""
    if not os.path.isdir(path):
        return [path]
    return sorted(
        os.path.join(root, f)
        for root, _, files in os.walk(path)
        for f in files
        if f.endswith(".md")
    )


def main():
    parser = argparse.ArgumentParser(
        description="Reliable integrity verification of PDF content."
    )
    parser.add_argument("--pdf", help="Specific PDF file")
    parser.add_argument("--md", help="Specific MD file or folder")
    parser.add_argument("--pdf_dir", default="pdf_exports")
    parser.add_argument("--docs_dir", default="docs")
    args = parser.parse_args()
    if bool(args.pdf) != bool(args.md):
        parser.error("--pdf and --md are used together")

    if args.pdf and args.md:
        pr.green_tmr(f"Verifying {os.path.basename(args.pdf)}")
        missing = verify_content(args.pdf, collect_md(args.md), fuzzy=False)
        clipped = find_clipped_text(args.pdf)
        if not missing and not clipped:
            pr.yes("ok")
        else:
            pr.no(f"{len(missing)} missing, {len(clipped)} pages cut off")
            for m in missing + clipped:
                pr.amber(m)
            exit(1)
        return

    volumes = {
        "bpc.pdf": ["bpc", "about.md", "literature.md"],
        "bpc_ex.pdf": ["bpc_ex"],
        "bpc_key.pdf": ["bpc_key"],
        "ipc.pdf": ["ipc", "about.md", "literature.md"],
        "ipc_ex.pdf": ["ipc_ex"],
        "ipc_key.pdf": ["ipc_key"],
    }

    pr.green_tmr("Verifying PDF content")
    warnings = []
    for pdf_name, source_dirs in volumes.items():
        pdf_path = os.path.join(args.pdf_dir, pdf_name)
        if not os.path.exists(pdf_path):
            continue

        md_files = []
        for source in source_dirs:
            s_dir = os.path.join(args.docs_dir, source)
            if os.path.isfile(s_dir):
                md_files.append(s_dir)
            else:
                for root, _, files in os.walk(s_dir):
                    for f in files:
                        rel_p = os.path.relpath(os.path.join(root, f), args.docs_dir)
                        if len(rel_p.split(os.sep)) == 2 and f == "index.md":
                            continue
                        if f.endswith(".md"):
                            md_files.append(os.path.join(root, f))

        missing = verify_content(pdf_path, md_files)

        if missing:
            warnings.append(f"{pdf_name}: {len(missing)} words missing")
            warnings.extend(f"  {m}" for m in missing[:10])

        clipped = find_clipped_text(pdf_path)
        if clipped:
            warnings.append(f"{pdf_name}: text cut off on {len(clipped)} pages")
            warnings.extend(f"  {m}" for m in clipped[:10])

    if warnings:
        pr.no("failures found")
        for w in warnings:
            pr.amber(w)
        exit(1)
    else:
        pr.yes("ok")


if __name__ == "__main__":
    main()
