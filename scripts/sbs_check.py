"""Read-only check of the per and sutta analysis pages against the SBS table in dpd-db (pairing is the shared sbs_sync.compare)."""

import argparse
import csv
import re
import sqlite3
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path

from kamma.edits.scripts import sbs_sync
from kamma.edits.scripts.sbs_sync import (
    Issue,
    Sentence,
    compare,
    connect,
    load_rows,
    new_since,
    text_at,
)
from scripts.verify_key import Doc, Row, is_stub, page_rows
from tools.printer import printer as pr

PER_DIR = "sbs-per-analysis"
SUTTA_DIR = "suttas"
KINDS = ["PALI", "POS", "META", "ORPHAN", "NO-SBS"]
TRADITIONS = {"THAI", "TRAD", "MJG", "SRI"}  # sbs_source values that are not suttas

CITE_NUM = r"\d+(?:\.\d+)*(?:\s*-\s*\d+)?"
CITE_FULL = re.compile(rf"^([A-Za-z]+)\s*({CITE_NUM})")
CITE_BARE = re.compile(rf"^({CITE_NUM})")


# ---------------------------------------------------------------- page parsing


def cites(label: str) -> list[str]:
    """Citation tokens of a `Row.source_label`: `SN 12.2 / VIBH 6.1` -> [SN12.2, VIBH6.1]; a bare number inherits the book before it."""
    out: list[str] = []
    book = ""
    for part in label.split(" / "):
        part = part.strip()
        full = CITE_FULL.match(part)
        if full:
            book = full.group(1).upper()
            out.append(book + re.sub(r"\s+", "", full.group(2)))
            continue
        bare = CITE_BARE.match(part)
        if bare and book:
            out.append(book + re.sub(r"\s+", "", bare.group(1)))
    return out


def build_sentences(text: str, file: str, source: str) -> tuple[list[Sentence], int]:
    """One Sentence per table of a page (a table without a sentence continues the previous one); also the number of tables skipped for lack of a sentence."""
    doc = Doc(source, file)
    page_rows(doc, text)
    lines = text.splitlines()
    sentences: list[Sentence] = []
    skipped = 0
    cur: Sentence | None = None
    skipping = False
    prev: Row | None = None
    for row in doc.rows:
        new_table = prev is None or any(
            not lines[i].startswith("|") for i in range(prev.line, row.line - 1)
        )
        prev = row
        if new_table:
            skipping = False
            if row.sentence:
                cur = Sentence(
                    row.line,
                    " ".join(cites(row.source_label)),
                    row.sentence,
                )
                sentences.append(cur)
            elif cur is None:
                skipping = True
                skipped += 1
        if skipping or cur is None:
            continue
        if row.pos.strip() and not is_stub(row):
            cur.table.append((row.word_cell, f"{row.pos} {row.grammar}"))
    return sentences, skipped


# ---------------------------------------------------------------- META


def fold(text: str) -> str:
    """Casefolded letters and digits only, for comparing titles."""
    text = unicodedata.normalize("NFC", text).casefold()
    return "".join(c for c in text if c.isalnum())


def meta(path: Path, what: str, key: str, msg: str) -> Issue:
    return Issue("META", f"{what}:{key}", f"{path} | {what} | {msg}")


def meta_chapter_title(
    path: Path, text: str, chants: list[dict[str, str]]
) -> list[Issue]:
    """META when the page H1 is not the chant's chapter, or no page title is the chant's English or Pāli title."""
    lines = text.splitlines()
    h1 = next((ln[2:].strip() for ln in lines if ln.startswith("# ")), "")
    first_table = next(
        (i for i, ln in enumerate(lines) if ln.startswith("|")), len(lines)
    )
    titles = [
        ln.strip().strip("*").strip()
        for ln in lines[:first_table]
        if re.match(r"^\*\*[^*].*\*\*\s*$", ln.strip())
    ] + [ln[3:].strip() for ln in lines if ln.startswith("## ")]
    out: list[Issue] = []
    chapters = {c["chapter"] for c in chants}
    if fold(h1) not in {fold(c) for c in chapters}:
        out.append(
            meta(
                path,
                "chapter",
                h1,
                f"page H1 '{h1}' vs index '{' / '.join(sorted(chapters))}'",
            )
        )
    folded = {fold(t) for t in titles}
    for c in chants:
        if folded.isdisjoint({fold(c["english_chant"]), fold(c["pali_chant"])}):
            out.append(
                meta(
                    path,
                    "title",
                    c["pali_chant"],
                    f"page has {titles} vs index '{c['english_chant']}' / '{c['pali_chant']}'",
                )
            )
    return out


def meta_citation(
    path: Path, sentences: list[Sentence], rows: list[tuple], found: list[Issue]
) -> list[Issue]:
    """META for paired SBS rows whose source is none of the page's citations, one line per source with a row count."""
    page_cites = {c for s in sentences for c in s.source.split()}
    orphans = {i for f in found if f.kind == "ORPHAN" for i in f.ids.split(",")}
    per_source: Counter[str] = Counter()
    for r in rows:
        src = str(r[3]).strip()
        if not src or str(r[0]) in orphans:
            continue
        tokens = cites(src) or [src.split()[0].upper()]
        if tokens[0] in TRADITIONS or page_cites.intersection(tokens):
            continue
        per_source[src] += 1
    return [
        meta(
            path,
            "citation",
            src,
            f"page cites {sorted(page_cites)} | sbs_source {src}: {n} rows",
        )
        for src, n in sorted(per_source.items())
    ]


# ---------------------------------------------------------------- checks


def check_sutta(
    con: sqlite3.Connection, path: Path, text: str
) -> tuple[list[Issue], list[str], str]:
    """Issues of a sutta page against the `discourses` group; also the page's sources and a skip message ("" if the page was checked)."""
    sentences, _ = build_sentences(text, str(path), "sutta")
    sources = sorted({c for s in sentences for c in s.source.split()})
    if not sources:
        return [], [], f"{path}: no citation, skipped"
    marks = ", ".join("?" * len(sources))
    rows = load_rows(
        con, "discourses", f"s.discourses_source in ({marks})", tuple(sources)
    )
    issues, _ = compare(sentences, rows, str(path), "discourses " + ",".join(sources))
    have = {r[3] for r in rows}
    for src in sources:
        if src not in have:
            issues.append(
                meta(path, "citation", src, f"page source {src} has no discourses rows")
            )
    return issues, sources, ""


def load_index(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def page_chants(index: list[dict[str, str]], page: Path) -> list[dict[str, str]]:
    """The index rows whose link names this page (fragment and trailing slash ignored)."""
    return [
        r
        for r in index
        if r["link"].split("#")[0].rstrip("/").rsplit("/", 1)[-1] == page.stem
    ]


def check_per(
    con: sqlite3.Connection, path: Path, text: str, index: list[dict[str, str]]
) -> tuple[list[Issue], int, str]:
    """Issues of a per page against the sbs_1 and sbs_2 rows of its chant(s); also the number of tables skipped and a skip message."""
    chants = page_chants(index, path)
    if not chants:
        return [], 0, f"{path}: not in sbs_index, skipped"
    names = tuple(c["pali_chant"] for c in chants)
    marks = ", ".join("?" * len(names))
    rows: list[tuple] = []
    for n, group in (("1", "sbs_1"), ("2", "sbs_2")):
        rows += load_rows(con, group, f"s.sbs_chant_pali_{n} in ({marks})", names)
    sentences, skipped = build_sentences(text, str(path), "per")
    issues, _ = compare(sentences, rows, str(path), "chant " + ",".join(names))
    issues += meta_chapter_title(path, text, chants)
    issues += meta_citation(path, sentences, rows, issues)
    return issues, skipped, ""


# ---------------------------------------------------------------- CLI


def mode_of(path: Path) -> str:
    parts = path.resolve().parts
    if PER_DIR in parts:
        return "per"
    if SUTTA_DIR in parts:
        return "sutta"
    return ""


def rev_exists(path: Path, rev: str) -> bool:
    """Whether rev names a commit in the git repo that holds path."""
    folder = path.resolve() if path.is_dir() else path.resolve().parent
    return (
        subprocess.run(
            [
                "git",
                "-C",
                str(folder),
                "rev-parse",
                "--verify",
                "-q",
                f"{rev}^{{commit}}",
            ],
            capture_output=True,
        ).returncode
        == 0
    )


def page_files(path: Path) -> list[Path]:
    return sorted(path.rglob("*.md")) if path.is_dir() else [path]


def db_sources_without_page(con: sqlite3.Connection, cited: set[str]) -> list[Issue]:
    """META for each discourses_source in the DB that no checked page cites."""
    found = con.execute(
        "select discourses_source, count(*) from sbs"
        " where discourses_source != '' and discourses_example != '' group by 1 order by 1"
    ).fetchall()
    return [
        meta(
            Path("DB"),
            "citation",
            src,
            f"discourses_source {src} is cited by no page: {n} rows",
        )
        for src, n in found
        if src not in cited
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", help="a page or folder under sbs-per-analysis/ or suttas/")
    ap.add_argument(
        "--since", help="show only issues new compared with the page at this git rev"
    )
    ap.add_argument(
        "--only", nargs="+", choices=KINDS, help="show only these issue kinds"
    )
    ap.add_argument("--index", help="sbs_index.csv (default: next to the DPD database)")
    args = ap.parse_args(argv)
    path = Path(args.path)
    mode = mode_of(path)
    if not path.exists() or not mode or path.suffix not in ("", ".md"):
        pr.red(f"{path}: not a page or folder under {PER_DIR}/ or {SUTTA_DIR}/")
        return 1
    db = Path(sbs_sync.DB)
    if not db.exists():
        pr.red(f"DPD database not found: {db}")
        return 1
    index: list[dict[str, str]] = []
    if mode == "per":
        index_path = (
            Path(args.index)
            if args.index
            else db.parent / "shared_data/sbs_csvs/sbs_index.csv"
        )
        if not index_path.exists():
            pr.red(f"sbs_index.csv not found: {index_path}")
            return 1
        index = load_index(index_path)
    if args.since and not rev_exists(path, args.since):
        pr.red(f"git rev not found: {args.since}")
        return 1
    con = connect(write=False)

    def check(page: Path, text: str) -> tuple[list[Issue], list[str], int, str]:
        if mode == "per":
            found, skipped, skip = check_per(con, page, text, index)
            return found, [], skipped, skip
        found, sources, skip = check_sutta(con, page, text)
        return found, sources, 0, skip

    counts: Counter[tuple[str, str]] = Counter()
    cited: set[str] = set()
    pages = page_files(path)
    checked = skipped_tables = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        found, sources, tables, skip = check(page, text)
        if skip:
            pr.amber(skip)
            continue
        checked += 1
        skipped_tables += tables
        cited.update(sources)
        if args.since:
            try:
                old_text = text_at(page, args.since)
            except ValueError:
                old_text = ""  # the rev is valid, so the page is new since it
            found = new_since(found, check(page, old_text)[0])
        show(found, args.only, mode, counts)
    if path.is_dir() and mode == "sutta" and not args.since:
        show(db_sources_without_page(con, cited), args.only, mode, counts)
    print(
        f"-- {checked} of {len(pages)} pages checked, {skipped_tables} tables without a sentence skipped"
    )
    print(
        f"-- {sum(counts.values())} issues (lower bounds: see sbs_sync.compare limits)"
    )
    for (group, kind), n in sorted(counts.items()):
        print(f"   {group:<6} {kind:<8} {n}")
    return 0


def show(
    found: list[Issue],
    only: list[str] | None,
    mode: str,
    counts: Counter[tuple[str, str]],
) -> None:
    for i in found:
        if only and i.kind not in only:
            continue
        print(f"{i.kind:<7} {i.msg}")
        counts[(mode, i.kind)] += 1


if __name__ == "__main__":
    sys.exit(main())
