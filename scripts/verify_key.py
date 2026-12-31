"""Verify the word-by-word Pāḷi tables in the pali-class folders and the patimokkha TSV.

Run (exit 0 is required before any commit touching these tables):
    uv run python scripts/verify_key.py                       # all sources
    uv run python scripts/verify_key.py --folder per|sutta|pat|tsv|all
    uv run python scripts/verify_key.py --dpd                # advisory DPD check
    uv run python scripts/verify_key.py --dpd --report temp/key_dpd_report.tsv

Sources:
    per    docs/6-pali-class/sbs-per-analysis/*.md      tag tables
    sutta  docs/6-pali-class/suttas/**/*.md             tag tables
    pat    docs/6-pali-class/bhikkhu-patimokkha/*.md    generated pages
    tsv    data/patimokkha_word_by_word.tsv             source of the pat pages

Structural checks (gating, exit 1 on error):
    table   page rows whose cell count differs from the header
    pos     POS vocabulary (annotations, `or`, `/`, `+`, `>`, and brackets are tolerated)
    grammar tag tables: one grammar tag or simple term per cell; pat/tsv: a grammar
            shape with a tag token, no dangling `of`/`from`, balanced brackets
    root    pat/tsv only: `√root (gloss)`; --dpd also compares the root/group with DPD
    compound  pat/tsv only: compound-type vocabulary
    word    empty lemma cells, and English sentences left in the word column
    stray   3+ spaces and tabs on every cell; non-Pāḷi letters in the word column

Tag conventions are the ones the content uses: case `instr`, persons as `3rd`;
the modifiers `refl`/`reflex`/`reflx` are all accepted; everything else, also the old
`ins` and `3`, is a finding, because a hand edit that breaks a tag otherwise goes unnoticed.

--dpd [PATH] checks every row against the local DPD SQLite DB (default $DPD_DB,
else dpd-db/dpd.db beside the courses repo; local-only). Its content findings are advisory and
never affect the exit code; a missing database is treated as an error.
--report defaults to temp/key_dpd_report.tsv (git-ignored). Output is deterministic.
The DPD layer lives in kamma/edits/scripts/dpd_check.py (shared; edit it in dpd-pali-courses).
The row key is source/file/word/occurrence, so it survives a tag correction; the line
number shifts after edits. A row can get a form bucket and a root bucket, so one
row_key may repeat in the report.

DPD buckets (a row may get a form bucket and a root bucket):
    IMPOSSIBLE      the tag is not among the DPD readings of the form (likely a real error)
    NOT-FOUND       the form is not in DPD, or DPD has no reading for it
    ROOT-MISMATCH   the root or root group differs from DPD
    EXAMPLE-CONFLICT  a DPD headword (of the form, or from the sutta ID cell) quotes the row's sentence in
                    example_1/example_2 and the row's POS/grammar disagrees with it (owner rule: the DPD
                    reading wins unless it is a real error); per, sutta and tsv rows
    AMBIGUOUS       the tag is a valid reading, but the form has other readings
    CONFIRMED / SKIPPED   fine / not checkable; not reviewed
"""

import argparse
import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from kamma.edits.scripts.dpd_check import (
    BUCKETS,
    CASES,
    FOOTNOTE_RE,
    GENDERS,
    INFLECTION,
    MODIFIERS,
    NUMBERS,
    PERSONS,
    PLUS_CASE,
    POS_WORDS,
    SIMPLE_GRAMMAR,
    VERB,
    DpdFinding,
    classify_rows,
    open_db,
    split_cells,
    strip_annotations,
    write_tsv,
)
from kamma.edits.scripts.sbs_sync import DB, example_matches
from tools.printer import printer as pr

ROOT_DIR = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- vocabulary

COMPOUND_ALLOWED = {
    "tappurisa", "kammadhāraya", "bahubbīhi", "dvanda", "abyayībhāva", "digu",
    "accusative", "dative", "genitive", "instrumental", "locative", "unelided",
    "dutiyā", "tatiyā", "catutthī", "pañcamī", "chaṭṭhī", "sattamī",
}  # fmt: skip
PALI_ASCII = set("abcdeghijklmnoprstuvyABCDEGHIJKLMNOPRSTUVY")
GRAMMAR_CORE = (
    SIMPLE_GRAMMAR | GENDERS | CASES | NUMBERS | PERSONS | MODIFIERS
    | {"sandhi", "comp", "comps", "person", "act", "taddhita", "onom", "impersonal"}
)  # fmt: skip
ENGLISH_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "but", "by", "for", "from",
    "had", "has", "have", "he", "her", "his", "in", "is", "it", "its", "not", "of",
    "on", "or", "that", "the", "their", "them", "there", "these", "they", "this",
    "to", "was", "were", "which", "who", "with",
}  # fmt: skip

# The notation before 2026-12-31: `masc.ins.sg`, `pr.3.sg`.
OLD_TAG = re.compile(r"(?<![^./])(?:ins|[123])(?![^./])")
STEM = re.compile(r"^(?:masc|fem|nt|x)\.?\??$")
ROOT_FORMAT = re.compile(r"^[^\s√]*√\S+ \([^()]+\)$")
ROOT_CELL = re.compile(r"√([^\s(]+)")


@dataclass(frozen=True)
class Source:
    name: str
    path: Path
    kind: str  # "page" | "tsv"
    dialect: str  # "tag" | "dpd"


SOURCES = [
    Source("per", ROOT_DIR / "docs/6-pali-class/sbs-per-analysis", "page", "tag"),
    Source("sutta", ROOT_DIR / "docs/6-pali-class/suttas", "page", "tag"),
    Source("pat", ROOT_DIR / "docs/6-pali-class/bhikkhu-patimokkha", "page", "dpd"),
    Source("tsv", ROOT_DIR / "data/patimokkha_word_by_word.tsv", "tsv", "dpd"),
]

# ---------------------------------------------------------------- data model


@dataclass
class Finding:
    source: str
    file: str
    line: int
    check: str
    message: str

    def __str__(self) -> str:
        return f"{self.file}:{self.line} {self.check}: {self.message}"


@dataclass
class Row:
    source: str
    file: str
    line: int
    cells: list[str]
    word: str
    pos: str
    grammar: str
    root: str = ""
    compound: str = ""
    root_group: str = ""
    word_cell: str = ""
    word_index: int = -1
    occ: int = 1
    sentence: str = ""
    headword_ids: tuple[int, ...] = ()
    source_label: str = ""

    @property
    def key(self) -> str:
        return f"{self.source}/{Path(self.file).name}/{self.word}/{self.occ}"

    @property
    def dpd_root(self) -> tuple[str, str] | None:
        """(`√root`, group) of a pat/tsv row's root cell, else None."""
        if _dialect(self.source) != "dpd":
            return None
        m = ROOT_CELL.search(self.root.replace("\\*", "*"))
        return ("√" + m.group(1), self.root_group) if m else None


@dataclass
class Doc:
    source: str
    file: str
    rows: list[Row] = field(default_factory=list)
    problems: list[Finding] = field(default_factory=list)


# ---------------------------------------------------------------- parsing

PALI_HEADERS = {"pāli", "pāḷi", "pali"}
HEADER_ALIASES = {
    "word": PALI_HEADERS,
    "pos": {"pos"},
    "grammar": {"grammar"},
    "root": {"root"},
    "compound": {"compound_type"},
}


def header_columns(header: list[str]) -> dict[str, int]:
    """Map field -> column index from a header row."""
    lowered = [h.strip().lower() for h in header]
    found: dict[str, int] = {}
    for field_name, aliases in HEADER_ALIASES.items():
        for i, name in enumerate(lowered):
            if name in aliases:
                found[field_name] = i
                break
    return found


def is_separator(cells: list[str]) -> bool:
    return bool(cells) and bool(cells[0]) and set("".join(cells)) <= set("-: ")


CITATION_LINE = re.compile(r"^[#*\s\d.\\]*\[[^\]]+\]\(https?://")
LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def citation_label(line: str) -> str:
    """A citation line reduced to its text: links become their labels, `*` and leading `#` are removed."""
    text = LINK_RE.sub(r"\1", line).replace("*", "").strip().lstrip("#")
    return " ".join(text.split())


def block_above(lines: list[str], start: int) -> str:
    """The text above lines[start]: non-blank lines going up (blank lines skipped) until a heading, table line, `---`, bold-only line or citation line (a line starting with a link to an http(s) URL); lines joined with a newline."""
    block: list[str] = []
    for j in range(start - 1, -1, -1):
        s = lines[j].strip()
        if not s:
            continue
        if (
            s.startswith(("#", "|", "---"))
            or re.match(r"^\*\*.*\*\*\s*$", s)
            or CITATION_LINE.match(s)
        ):
            break
        block.insert(0, s)
    return "\n".join(block)


def id_column(header: list[str]) -> int:
    """Index of the `ID` (DPD headword id) column of a header row, else -1; kept apart from HEADER_ALIASES so it does not change which tables count as having a header."""
    return next((i for i, h in enumerate(header) if h.strip().lower() == "id"), -1)


def page_rows(doc: Doc, text: str) -> None:
    lines = text.splitlines()
    in_table = False
    columns: dict[str, int] = {}
    ncols = 0
    last_columns: dict[str, int] = {}
    id_index = -1
    last_id_index = -1
    sentence = ""
    default_columns = {"word": 0, "pos": 1, "grammar": 2}
    occ: Counter[str] = Counter()
    label = ""
    for no, line in enumerate(lines, start=1):
        if not line.startswith("|"):
            in_table = False
            if CITATION_LINE.match(line.strip()):
                label = citation_label(line)
            continue
        cells = split_cells(line)
        if is_separator(cells):
            continue
        if not in_table:
            in_table = True
            sentence = block_above(lines, no - 1)
            next_line = lines[no] if no < len(lines) else ""
            next_cells = split_cells(next_line) if next_line.startswith("|") else []
            followed_by_separator = bool(next_cells) and is_separator(next_cells)
            found = header_columns(cells)
            if followed_by_separator and "word" in found and len(found) >= 2:
                columns, last_columns = found, found
                id_index = last_id_index = id_column(cells)
                ncols = len(cells)
                continue  # the header row is not data
            if followed_by_separator and len(found) >= 2:
                doc.problems.append(
                    Finding(
                        doc.source,
                        doc.file,
                        no,
                        "table",
                        "header has POS/Grammar but no Pāḷi column",
                    )
                )
                columns = {**default_columns, **found}
                id_index = id_column(cells)
                ncols = len(cells)
                continue
            # Headerless or data-row-as-header table: the line is data; the
            # separator (if any) fixes the width, and the last real header maps columns.
            columns = last_columns or default_columns
            id_index = last_id_index
            ncols = len(next_cells) if followed_by_separator else len(cells)
        if len(cells) != ncols:
            doc.problems.append(
                Finding(
                    doc.source,
                    doc.file,
                    no,
                    "table",
                    f"{len(cells)} cells, expected {ncols}",
                )
            )
            continue

        def cell(name: str) -> str:
            index = columns.get(name, -1)
            return cells[index] if 0 <= index < len(cells) else ""

        word = clean_word(cell("word"))
        occ[word] += 1
        id_cell = cells[id_index].strip() if 0 <= id_index < len(cells) else ""
        doc.rows.append(
            Row(
                source=doc.source,
                file=doc.file,
                line=no,
                cells=cells,
                word=word,
                pos=cell("pos"),
                grammar=cell("grammar"),
                root=cell("root"),
                compound=cell("compound"),
                word_cell=cell("word"),
                word_index=columns.get("word", -1),
                occ=occ[word],
                sentence=sentence,
                source_label=label,
                headword_ids=(int(id_cell),)
                if id_cell.isascii() and id_cell.isdigit()
                else (),
            )
        )


# The hyphens of a sandhi or compound part (`na-`, `-atthi`, `--cariyassa`): only where they touch
# the word, so a cell of hyphens alone and a TSV part `- sammā` stay as they are.
PART_HYPHENS = re.compile(r"^-+(?=[^\s-])|(?<=[^\s-])-+$")


def clean_word(cell: str) -> str:
    w = FOOTNOTE_RE.sub("", cell)
    w = w.replace("**", "")
    w = w.replace("ṁ", "ṃ")
    w = w.strip().strip('.,;:!?"“”').strip()
    w = w.removesuffix("[ca]").rstrip()
    return PART_HYPHENS.sub("", w)


def tsv_rows(doc: Doc, path: Path) -> None:
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh, delimiter="\t")
        header = next(reader, [])
        index = {name: i for i, name in enumerate(header)}
        required = {"pali", "pos", "grammar", "root", "root_gp", "compound_type"}
        missing = sorted(required - set(index))
        if missing:
            doc.problems.append(
                Finding(
                    doc.source,
                    doc.file,
                    1,
                    "table",
                    "missing TSV columns: " + ", ".join(missing),
                )
            )
            return
        occ: Counter[str] = Counter()
        for cells in reader:
            # reader.line_num is the record's last physical line; quoted newlines
            # inside a cell make it differ from the record number.
            start_line = reader.line_num - sum(c.count("\n") for c in cells)
            if len(cells) != len(header):
                doc.problems.append(
                    Finding(
                        doc.source,
                        doc.file,
                        start_line,
                        "table",
                        f"{len(cells)} cells, expected {len(header)}",
                    )
                )
                cells = (cells + [""] * len(header))[: len(header)]

            def field(name: str) -> str:
                i = index.get(name, -1)
                return cells[i] if 0 <= i < len(cells) else ""

            if not field("pos").strip():
                continue  # translation rows are not word analysis (same rule as the generator)
            word = clean_word(field("pali"))
            occ[word] += 1
            doc.rows.append(
                Row(
                    source=doc.source,
                    file=doc.file,
                    line=start_line,
                    cells=cells,
                    word=word,
                    pos=field("pos"),
                    grammar=field("grammar"),
                    root=field("root"),
                    compound=field("compound_type"),
                    root_group=field("root_gp").strip(),
                    word_cell=field("pali"),
                    word_index=index.get("pali", -1),
                    occ=occ[word],
                    sentence=field("sentence"),
                )
            )


def read_doc(source: Source) -> Doc:
    doc = Doc(source.name, str(source.path.relative_to(ROOT_DIR)))
    if source.kind == "tsv":
        tsv_rows(doc, source.path)
        if not doc.rows and not doc.problems:
            doc.problems.append(
                Finding(source.name, doc.file, 1, "table", "no word rows found")
            )
        return doc
    paths = (
        [source.path] if source.path.is_file() else sorted(source.path.rglob("*.md"))
    )
    for path in paths:
        sub = Doc(source.name, str(path.relative_to(ROOT_DIR)))
        page_rows(sub, path.read_text(encoding="utf-8"))
        doc.rows += sub.rows
        doc.problems += sub.problems
    if not doc.rows and not doc.problems:
        doc.problems.append(
            Finding(source.name, doc.file, 1, "table", "no word rows found")
        )
    return doc


# ---------------------------------------------------------------- cell checks


def pos_tokens(cell: str) -> list[str]:
    s = strip_annotations(cell).replace("<br>", " ")
    return [t for t in re.split(r"\s+or\s+|[,;:+/\\>\s]+", s) if t]


def pos_problems(cell: str) -> list[str]:
    return [t for t in pos_tokens(cell) if t not in POS_WORDS]


def grammar_problems(cell: str) -> list[str]:
    s = PLUS_CASE.sub("", strip_annotations(cell))
    bad: list[str] = []
    for alt in re.split(r"<br>|(?<=\s)/(?=\s)|\s+or\s+|[,;]", s):
        for part in alt.split("+"):
            part = part.strip()
            if part == "or" or part in SIMPLE_GRAMMAR:
                continue
            if OLD_TAG.search(part):
                bad.append(part)
                continue
            if INFLECTION.match(part) or VERB.match(part) or STEM.match(part):
                continue
            bad.append(part)
    return bad


def dpd_grammar_problems(cell: str) -> list[str]:
    """Shape check for the free-form `masc nom sg of bhagavant` grammar style."""
    if not cell.strip():
        return []
    bad: list[str] = []
    if "  " in cell:
        bad.append("double space")
    if re.search(r"\b(?:of|from)\s*$", cell.strip()):
        bad.append("dangling of/from")
    for opener, closer in ("()", "[]", "{}"):
        if cell.count(opener) != cell.count(closer):
            bad.append(f"unbalanced {opener}{closer}")
            break
    s = strip_annotations(cell).strip()
    derivation = re.fullmatch(r"(?:of|from)\s+(.+)", s)
    if derivation and not any(
        w.lower() in ENGLISH_STOPWORDS
        for w in re.findall(r"[A-Za-z]{2,}", derivation.group(1))
    ):
        return bad  # a derivation note for a sub-row, not a grammar tag
    tokens = [t for t in re.split(r"[\s,;+]+", s.lower()) if t]
    if tokens and not any(t in GRAMMAR_CORE for t in tokens):
        bad.append("no grammar tag")
    if "ins" in tokens:
        bad.append("old tag ins")
    return bad


def root_problems(cell: str, dialect: str) -> list[str]:
    s = cell.replace("\\*", "*").strip()
    if not s:
        return []
    if dialect == "dpd":
        return [] if ROOT_FORMAT.match(s) else [s]
    return []


def compound_problems(cell: str) -> list[str]:
    s = strip_annotations(cell).strip()
    if not s:
        return []
    tokens = [t for t in re.split(r"[>\s]+", s) if t]
    return [s] if any(t not in COMPOUND_ALLOWED for t in tokens) else []


def stray_problems(cell: str, kind: str) -> list[str]:
    bad: list[str] = []
    if re.search(r" {3,}", cell):
        bad.append("3+ consecutive spaces")
    if "\t" in cell:
        bad.append("tab")
    if kind == "pali":
        if cell.strip().lstrip("*").startswith(("\\#", "\\>")):
            bad.append("old part mark")
        s = strip_annotations(cell).replace("<br>", " ").replace(" / ", " ")
        letters = {c for c in s if c.isascii() and c.isalpha()} - PALI_ASCII
        if letters:
            bad.append("non-Pāḷi letters " + "".join(sorted(letters)) + " (English?)")
    return bad


# ---------------------------------------------------------------- row checks


def bad_tokens(bad: list[str]) -> str:
    return ", ".join(f"'{b}'" for b in dict.fromkeys(bad))


def check_pos(rows: list[Row]) -> list[Finding]:
    found = []
    for r in rows:
        bad = pos_problems(r.pos)
        if bad:
            found.append(
                Finding(
                    r.source,
                    r.file,
                    r.line,
                    "pos",
                    f"{bad_tokens(bad)} in '{r.pos}' ({r.word})",
                )
            )
    return found


def check_grammar(rows: list[Row], dialect: str) -> list[Finding]:
    found = []
    check = grammar_problems if dialect == "tag" else dpd_grammar_problems
    for r in rows:
        bad = check(r.grammar)
        if bad:
            found.append(
                Finding(
                    r.source,
                    r.file,
                    r.line,
                    "grammar",
                    f"{bad_tokens(bad)} in '{r.grammar}' ({r.word})",
                )
            )
    return found


def check_root(rows: list[Row], dialect: str) -> list[Finding]:
    found = []
    for r in rows:
        for bad in root_problems(r.root, dialect):
            found.append(
                Finding(r.source, r.file, r.line, "root", f"'{bad}' ({r.word})")
            )
    return found


def check_compound(rows: list[Row], dialect: str) -> list[Finding]:
    if dialect != "dpd":
        return []
    found = []
    for r in rows:
        for bad in compound_problems(r.compound):
            found.append(
                Finding(
                    r.source,
                    r.file,
                    r.line,
                    "compound",
                    f"'{bad}' in '{r.compound}' ({r.word})",
                )
            )
    return found


def check_stray(rows: list[Row]) -> list[Finding]:
    found = []
    for r in rows:
        for i, cell in enumerate(r.cells):
            bad = stray_problems(cell, "pali" if i == r.word_index else "")
            if i == r.word_index and word_problems(r):
                # The word-cell check owns empty/English cells; letter noise would repeat it.
                bad = [b for b in bad if not b.startswith("non-Pāḷi letters")]
            if bad:
                found.append(
                    Finding(
                        r.source,
                        r.file,
                        r.line,
                        "stray",
                        f"{bad_tokens(bad)} in '{cell}'",
                    )
                )
    return found


def word_problems(r: Row) -> list[str]:
    """Empty lemma cells and English translation rows left in the word column."""
    if not r.word:
        return ["empty Pāḷi cell"] if r.pos.strip() or r.grammar.strip() else []
    if r.pos.strip() or r.grammar.strip():
        return []
    if len(r.word_cell.split()) < 3:
        return []  # Pāḷi word cells are single tokens; letters alone are not evidence
    words = re.findall(r"[A-Za-z]{2,}", strip_annotations(r.word_cell))
    hits = [w for w in words if w.lower() in ENGLISH_STOPWORDS]
    return ["English sentence in Pāḷi cell"] if len(hits) >= 2 else []


def check_word(rows: list[Row]) -> list[Finding]:
    found = []
    for r in rows:
        bad = word_problems(r)
        if bad:
            found.append(
                Finding(
                    r.source,
                    r.file,
                    r.line,
                    "word",
                    f"{bad_tokens(bad)} in '{r.word_cell}'",
                )
            )
    return found


# ---------------------------------------------------------------- DPD check

DEFAULT_DPD = Path(DB)
DEFAULT_REPORT = Path("temp/key_dpd_report.tsv")
REPORT_COLUMNS = [
    "row_key", "source", "file", "line", "word", "pos", "grammar", "root",
    "check", "bucket", "dpd_readings", "dpd_roots",
]  # fmt: skip


def report_line(f: DpdFinding[Row]) -> list[str]:
    r = f.row
    return [
        r.key, r.source, r.file, str(r.line), r.word, r.pos, r.grammar,
        r.root, f.check, f.bucket, ";".join(str(x) for x in f.readings),
        ";".join(f.roots),
    ]  # fmt: skip


def sort_key(f: DpdFinding[Row]) -> tuple[int, str, int, str]:
    order = next(i for i, s in enumerate(SOURCES) if s.name == f.row.source)
    return (order, f.row.file, f.row.line, f.check)


def write_report(findings: list[DpdFinding[Row]], path: Path) -> None:
    rows = [report_line(f) for f in sorted(findings, key=sort_key)]
    write_tsv(path, REPORT_COLUMNS, rows)


TSV_MEANING_INDEX = 6  # `meaning` column of data/patimokkha_word_by_word.tsv
# Gloss column after the word: pat pages `pāḷi | pos | grammar | case | meaning`, per/sutta `Pāli | POS | Grammar | English`.
GLOSS_OFFSET = {"pat": 4}


def is_stub(row: Row) -> bool:
    """True for a row whose POS, Grammar and English gloss are all empty: analysis still to do."""
    index = (
        TSV_MEANING_INDEX
        if row.source == "tsv"
        else row.word_index + GLOSS_OFFSET.get(row.source, 3)
    )
    gloss = row.cells[index] if 0 <= index < len(row.cells) else ""
    return not (row.pos.strip() or row.grammar.strip() or gloss.strip())


def run_dpd(docs: list[Doc], db_path: Path, report_path: Path) -> int:
    pr.green_tmr("open DPD database")
    if not db_path.exists():
        pr.no(str(db_path))
        return 1
    db = open_db(db_path, example_matches)
    pr.yes("ok")
    all_findings: list[DpdFinding[Row]] = []
    for doc in docs:
        pr.green_tmr(f"{doc.source} DPD check")
        rows = [row for row in doc.rows if not is_stub(row)]
        findings, counts = classify_rows(rows, db, _dialect(doc.source))
        all_findings += findings
        pr.yes(f"{len(rows)} rows, {len(doc.rows) - len(rows)} stub rows skipped")
        for bucket in BUCKETS:
            pr.summary(f"  {bucket}", counts[bucket])
    pr.green_tmr("write report")
    write_report(all_findings, report_path)
    pr.yes(str(report_path))
    return 0


def _dialect(source: str) -> str:
    return next(s.dialect for s in SOURCES if s.name == source)


# ---------------------------------------------------------------- main


def report(step: str, found: list[Finding]) -> int:
    pr.green_tmr(step)
    if found:
        pr.no(f"{len(found)}")
        for f in found:
            pr.amber(str(f))
    else:
        pr.yes("0")
    return len(found)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--folder",
        choices=[s.name for s in SOURCES] + ["all"],
        default="all",
        help="source to check (default: all)",
    )
    ap.add_argument(
        "--dpd", nargs="?", const=str(DEFAULT_DPD), default=None, metavar="PATH"
    )
    ap.add_argument("--report", default=str(DEFAULT_REPORT))
    args = ap.parse_args()
    sources = SOURCES if args.folder == "all" else [
        s for s in SOURCES if s.name == args.folder
    ]  # fmt: skip
    docs = [read_doc(s) for s in sources]
    errors = 0
    for doc in docs:
        dialect = _dialect(doc.source)
        errors += report(f"{doc.source} table shape", doc.problems)
        errors += report(f"{doc.source} pos vocabulary", check_pos(doc.rows))
        errors += report(
            f"{doc.source} grammar vocabulary", check_grammar(doc.rows, dialect)
        )
        errors += report(f"{doc.source} root format", check_root(doc.rows, dialect))
        errors += report(
            f"{doc.source} compound spelling", check_compound(doc.rows, dialect)
        )
        errors += report(f"{doc.source} word cells", check_word(doc.rows))
        errors += report(f"{doc.source} stray characters", check_stray(doc.rows))
    if args.dpd is not None:
        errors += run_dpd(docs, Path(args.dpd), Path(args.report))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
