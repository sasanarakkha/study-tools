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

Tag conventions are the ones the content uses: cases `ins`/`instr`, persons as `3`
or `3rd`, and modifiers `refl`/`reflex`/`reflx` are all accepted; everything else is
a finding, because a hand edit that breaks a tag otherwise goes unnoticed.

--dpd [PATH] checks every row against the local DPD SQLite DB (default
/Users/deva/Documents/dpd-db/dpd.db; local-only). Its content findings are advisory and
never affect the exit code; a missing database is treated as an error.
--report defaults to temp/key_dpd_report.tsv (git-ignored). Output is deterministic.
The row key is source/file/word/occurrence, so it survives a tag correction; the line
number shifts after edits. A row can get a form bucket and a root bucket, so one
row_key may repeat in the report.

DPD buckets (a row may get a form bucket and a root bucket):
    IMPOSSIBLE      the tag is not among the DPD readings of the form (likely a real error)
    NOT-FOUND       the form is not in DPD
    ROOT-MISMATCH   the root or root group differs from DPD
    AMBIGUOUS       the tag is a valid reading, but the form has other readings
    CONFIRMED / SKIPPED   fine / not checkable; not reviewed
"""

import argparse
import csv
import json
import re
import sqlite3
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from tools.printer import printer as pr

ROOT_DIR = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- vocabulary

TENSES = ("pr", "aor", "fut", "opt", "imp", "imperf", "perf", "cond")
GENDERS = {"masc", "fem", "nt", "x", "1st", "2nd", "3rd", "1", "2", "3"}
CASES = {"nom", "acc", "instr", "ins", "dat", "abl", "gen", "loc", "voc"}
NUMBERS = {"sg", "pl", "dual"}
PERSONS = {"1st", "2nd", "3rd", "1", "2", "3"}
MODIFIERS = {"caus", "pass", "refl", "reflx", "reflex"}
POS_WORDS = {
    "noun", "ind", "verb", "pron", "adj", "pp", "prp", "ptp", "app", "card",
    "ordin", "ord", "idiom", "sandhi", "prefix", "suffix", "consonant", "proper",
    "caus", "pass", "interr", "comp", "comparative", "compar", "as", "agent", "-",
    "", "adv", "conj", "neg", "emph", "emphat", "fpp", "abbrev", "inf", "ger",
    "abs", "refl", "reflx", "reflex", "vb", "abstr",
}  # fmt: skip
SIMPLE_GRAMMAR = {
    "adv", "conj", "neg", "emph", "emphat", "abs", "ger", "inf", "interr", "prep",
    "quote", "quotation mark", "question marker", "excl", "cond", "disj",
    "impers", "ind", "idiom", "prohib", "gen abs", "loc abs", "-", "", "sandhi",
    "abs/ger", "ger/abs", "abs.caus", "ger.caus",
} | POS_WORDS | set(TENSES)  # fmt: skip
COMPOUND_ALLOWED = {
    "tappurisa", "kammadhāraya", "bahubbīhi", "dvanda", "abyayībhāva", "digu",
    "accusative", "dative", "genitive", "instrumental", "locative", "unelided",
    "dutiyā", "tatiyā", "catutthī", "pañcamī", "chaṭṭhī", "sattamī",
}  # fmt: skip
PALI_ASCII = set("abcdeghijklmnoprstuvyABCDEGHIJKLMNOPRSTUVY")
# Tokens that make a pat/tsv grammar cell a grammar shape rather than a bare lemma.
DPD_TAG_TOKENS = (
    SIMPLE_GRAMMAR | GENDERS | CASES | NUMBERS | PERSONS | MODIFIERS
    | {"sandhi", "comp", "comps", "in", "of", "from", "or", "person", "act",
       "taddhita", "onom", "impersonal"}
)  # fmt: skip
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

_G = "(?:" + "|".join(sorted(GENDERS)) + ")"
_C = "(?:" + "|".join(sorted(CASES)) + ")"
_N = "(?:" + "|".join(sorted(NUMBERS)) + ")"
_P = "(?:" + "|".join(sorted(PERSONS)) + ")"
_T = "(?:" + "|".join(TENSES) + ")"
_M = "(?:" + "|".join(sorted(MODIFIERS)) + ")"
_POS = "(?:" + "|".join(sorted(w for w in POS_WORDS if w.isalpha())) + ")"
INFLECTION = re.compile(
    rf"^(?:{_POS}\.)?(?:{_G}(?:\.?/{_G})*\.)?{_C}(?:/{_C})*\.{_N}(?:/{_N})*\??$"
)
VERB = re.compile(rf"^(?:{_M}\.)*{_T}\.(?:{_M}\.)*{_P}(?:/{_P})*\.{_N}(?:/{_N})*\??$")
STEM = re.compile(r"^(?:masc|fem|nt|x)\.?\??$")
ROOT_FORMAT = re.compile(r"^[^\s√]*√\S+ \([^()]+\)$")
ROOT_CELL = re.compile(r"√([^\s(]+)")
FOOTNOTE_RE = re.compile(r"\[\^\w+\]")
PLUS_CASE = re.compile(
    r"\+\s*(?:end\s?quote|quotation marks?|nom|acc|instr|ins|dat|abl|gen|loc|voc)\b"
)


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

    @property
    def key(self) -> str:
        return f"{self.source}/{Path(self.file).name}/{self.word}/{self.occ}"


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


def split_cells(line: str) -> list[str]:
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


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


def page_rows(doc: Doc, text: str) -> None:
    lines = text.splitlines()
    in_table = False
    columns: dict[str, int] = {}
    ncols = 0
    last_columns: dict[str, int] = {}
    default_columns = {"word": 0, "pos": 1, "grammar": 2}
    occ: Counter[str] = Counter()
    for no, line in enumerate(lines, start=1):
        if not line.startswith("|"):
            in_table = False
            continue
        cells = split_cells(line)
        if is_separator(cells):
            continue
        if not in_table:
            in_table = True
            next_line = lines[no] if no < len(lines) else ""
            next_cells = split_cells(next_line) if next_line.startswith("|") else []
            followed_by_separator = bool(next_cells) and is_separator(next_cells)
            found = header_columns(cells)
            if followed_by_separator and "word" in found and len(found) >= 2:
                columns, last_columns = found, found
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
                ncols = len(cells)
                continue
            # Headerless or data-row-as-header table: the line is data; the
            # separator (if any) fixes the width, and the last real header maps columns.
            columns = last_columns or default_columns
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
            )
        )


def clean_word(cell: str) -> str:
    w = FOOTNOTE_RE.sub("", cell)
    w = w.replace("**", "").replace("\\#", "").replace("\\>", "")
    w = w.replace("ṁ", "ṃ")
    return w.strip().strip('.,;:!?"“”').strip()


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


def strip_annotations(cell: str) -> str:
    s = FOOTNOTE_RE.sub("", cell)
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\([^()]*\)", "", s)
        s = re.sub(r"\[[^\[\]]*\]", "", s)
        s = re.sub(r"\{[^{}]*\}", "", s)
    return s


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

DEFAULT_DPD = Path("/Users/deva/Documents/dpd-db/dpd.db")
DEFAULT_REPORT = Path("temp/key_dpd_report.tsv")
REPORT_COLUMNS = [
    "row_key", "source", "file", "line", "word", "pos", "grammar", "root",
    "check", "bucket", "dpd_readings", "dpd_roots",
]  # fmt: skip
NONINFLECTING = {"abs", "ger", "inf", "ind"}
# DPD reads `instr` and `1st/2nd/3rd`, while the tag tables also use `ins` and digits.
NORM = {"ins": "instr", "1": "1st", "2": "2nd", "3": "3rd"}


@dataclass(frozen=True)
class Tag:
    kind: str  # infl | verb | simple
    genders: frozenset[str] = frozenset()
    cases: frozenset[str] = frozenset()
    persons: frozenset[str] = frozenset()
    numbers: frozenset[str] = frozenset()
    tense: str = ""
    reflx: bool = False


@dataclass(frozen=True)
class Reading:
    lemma: str
    pos: str
    grammar: str

    def __str__(self) -> str:
        return " ".join(x for x in (self.lemma, self.pos, self.grammar) if x)


@dataclass
class DpdFinding:
    row: Row
    check: str
    bucket: str
    readings: list[Reading] = field(default_factory=list)
    roots: list[str] = field(default_factory=list)


def slot(text: str) -> frozenset[str]:
    return frozenset(NORM.get(t, t) for t in text.split("/") if t)


def norm_token(token: str) -> str:
    return NORM.get(token, token)


def parse_tag(cell: str, dialect: str) -> Tag | None:
    """Parse one checkable grammar cell; None when the cell is an alternative or free text."""
    if dialect == "dpd":
        s = re.sub(r"^in comps?,?\s*", "", strip_annotations(cell)).strip()
        s = re.sub(r"\b(?:of|from)\s+.*$", "", s).strip()
        s = re.sub(r",\s*(?:comp|comps|verb|vb|neg|agent|abstr)\s*$", "", s)
        s = s.strip().strip(",;")
        if not s or re.search(r"[,;+]|\bsandhi\b|\s+or\s+", s):
            return None
        tokens = [t for t in s.split() if t in DPD_TAG_TOKENS]
        if not tokens:
            return None
        gender = norm_token(next((t for t in tokens if t in GENDERS), ""))
        case = norm_token(next((t for t in tokens if t in CASES), ""))
        number = next((t for t in tokens if t in NUMBERS), "")
        tense = next((t for t in tokens if t in TENSES), "")
        person = norm_token(next((t for t in tokens if t in PERSONS), ""))
        if tense and person and number:
            return Tag(
                "verb",
                persons=frozenset({person}) if person else frozenset(),
                numbers=frozenset({number}),
                tense=tense,
            )
        if case and number:
            genders = frozenset({gender}) if gender else frozenset()
            return Tag(
                "infl", genders=genders, cases=frozenset({case}),
                numbers=frozenset({number}),
            )  # fmt: skip
        simple = next(
            (t for t in tokens if t in ("abs", "ger", "inf", "pp", "prp", "ptp")),
            "",
        )
        return Tag("simple", tense=simple) if simple else None

    s = PLUS_CASE.sub("", strip_annotations(cell)).strip()
    if not s or re.search(r"<br>|\s+or\s+|[,;+\s]", s):
        return None
    if s in ("abs", "ger", "inf"):
        return Tag("simple", tense=s)
    s = re.sub(r"^(?:" + "|".join(sorted(POS_WORDS - {"", "-"})) + r")\.", "", s)
    s = s.replace("./", "/")
    if VERB.match(s):
        toks = s.split(".")
        mods = {t for t in toks if t in MODIFIERS}
        rest = [t for t in toks if t not in MODIFIERS]
        return Tag(
            "verb",
            persons=slot(rest[1]),
            numbers=slot(rest[2]),
            tense=rest[0],
            reflx=bool(mods & {"refl", "reflx", "reflex"}),
        )
    if INFLECTION.match(s):
        toks = s.split(".")
        genders = slot(toks[0]) if len(toks) == 3 else frozenset()
        return Tag(
            "infl", genders=genders, cases=slot(toks[-2]), numbers=slot(toks[-1])
        )
    return None


def reading_matches(tag: Tag, r: Reading) -> bool:
    if tag.kind == "simple":
        if tag.tense == "inf":
            return r.pos == "inf"
        if tag.tense in ("pp", "prp", "ptp"):
            return r.pos == tag.tense
        return r.pos in ("abs", "ger")
    toks = r.grammar.split()
    if not toks:
        return False
    is_verb = any(t in TENSES for t in toks)
    if tag.kind == "verb":
        if not is_verb:
            return False
        tense = next(t for t in toks if t in TENSES)
        person = next((t for t in toks if t in PERSONS), "")
        number = next((t for t in toks if t in NUMBERS), "")
        return (
            tense == tag.tense
            and ("reflx" in toks) == tag.reflx
            and person in tag.persons
            and number in tag.numbers
        )
    if is_verb:
        return False
    number = (
        "dual" if "dual" in toks else next((t for t in toks if t in ("sg", "pl")), "")
    )
    case = next((t for t in toks if t in CASES), "")
    gender = next((t for t in toks if t in GENDERS), "")
    if case not in tag.cases or number not in tag.numbers:
        return False
    if tag.genders and gender and "x" not in tag.genders and gender != "x":
        return gender in tag.genders
    return True


def eligible_word(word: str) -> bool:
    return bool(word) and not any(
        c in word for c in ("'", "‘", "’", " ", "-", "<br>", "(", "[")
    )


def key_pos_tokens(cell: str) -> set[str]:
    return set(pos_tokens(cell))


def pos_agrees(key_pos: set[str], dpd_pos: str) -> bool:
    return dpd_pos in key_pos or (
        dpd_pos in ("abs", "ger", "inf") and "verb" in key_pos
    )


def bare_root(root: str) -> str:
    return re.sub(r"\s+\d+$", "", root.strip())


class DpdDb:
    """Read-only access to the DPD tables used by the advisory check."""

    def __init__(self, con: sqlite3.Connection) -> None:
        self.con = con
        self._forms: dict[str, list[Reading] | None] = {}
        self._form_roots: dict[str, set[str]] = {}
        self._hw: dict[int, tuple[str, str, str]] = {}
        self._last_form = ""
        self.root_groups: dict[str, set[int]] = {}
        for root, group in con.execute("select root, root_group from dpd_roots"):
            self.root_groups.setdefault(bare_root(root), set()).add(int(group))

    def _headword(self, hid: int) -> tuple[str, str, str]:
        if hid not in self._hw:
            row = self.con.execute(
                "select lemma_1, pos, root_key from dpd_headwords where id=?", (hid,)
            ).fetchone()
            self._hw[hid] = tuple(row) if row else ("", "", "")  # type: ignore[assignment]
        return self._hw[hid]

    def lookup(self, word: str) -> list[Reading] | None:
        """Readings for a form (None if absent); also caches the form's root keys."""
        self._last_form = ""
        for form in dict.fromkeys(
            [
                word,
                word.lower(),
                re.sub(r"m$", "ṃ", word),
                re.sub(r"m$", "ṃ", word.lower()),
            ]
        ):
            if form in self._forms:
                found = self._forms[form]
            else:
                row = self.con.execute(
                    "select headwords, grammar from lookup where lookup_key=?", (form,)
                ).fetchone()
                found = None
                if row:
                    found = []
                    roots: set[str] = set()
                    for lemma, pos, gram in json.loads(row[1] or "[]"):
                        found.append(Reading(lemma, pos, gram))
                    for hid in json.loads(row[0] or "[]"):
                        lemma, pos, root_key = self._headword(hid)
                        if pos in NONINFLECTING:
                            found.append(Reading(lemma, pos, ""))
                        if root_key:
                            roots.add(bare_root(root_key))
                    self._form_roots[form] = roots
                self._forms[form] = found
            if found is not None:
                self._last_form = form
                return found
        return None

    def form_roots(self, word: str) -> set[str]:
        self.lookup(word)
        return self._form_roots.get(getattr(self, "_last_form", ""), set())


def classify_row(row: Row, db: DpdDb, dialect: str) -> list[DpdFinding]:
    """Return non-CONFIRMED, non-SKIPPED findings for one word row."""
    out: list[DpdFinding] = []
    word = row.word
    ok_word = eligible_word(word)
    readings: list[Reading] | None = None
    if ok_word:
        readings = db.lookup(word)
        tag = parse_tag(row.grammar, dialect)
        if tag is not None:
            if not readings:
                out.append(DpdFinding(row, "form", "NOT-FOUND"))
            else:
                matching = [r for r in readings if reading_matches(tag, r)]
                if not matching:
                    out.append(DpdFinding(row, "form", "IMPOSSIBLE", readings))
                else:
                    kp = key_pos_tokens(row.pos)
                    cand = {r for r in readings if pos_agrees(kp, r.pos)} or set(
                        readings
                    )
                    if len(cand) > 1:
                        out.append(
                            DpdFinding(row, "form", "AMBIGUOUS", sorted(cand, key=str))
                        )
    root = ROOT_CELL.search(row.root.replace("\\*", "*"))
    if root and dialect == "dpd":
        name = "√" + root.group(1)
        groups = db.root_groups.get(name)
        bad = groups is None
        if groups is not None and row.root_group:
            bad = not row.root_group.isdigit() or int(row.root_group) not in groups
        if not bad and ok_word and readings is not None:
            roots = db.form_roots(word)
            bad = bool(roots) and name not in roots
        if bad:
            expected = sorted(db.form_roots(word)) if ok_word else []
            out.append(
                DpdFinding(row, "root", "ROOT-MISMATCH", readings or [], expected)
            )
    return out


def status_of(row: Row, dialect: str) -> str:
    if not eligible_word(row.word):
        return "SKIPPED"
    return "SKIPPED" if parse_tag(row.grammar, dialect) is None else "CHECKED"


def report_line(f: DpdFinding) -> list[str]:
    r = f.row
    vals = [
        r.key, r.source, r.file, str(r.line), r.word, r.pos, r.grammar,
        r.root, f.check, f.bucket, ";".join(str(x) for x in f.readings),
        ";".join(f.roots),
    ]  # fmt: skip
    return [re.sub(r"[\t\r\n]+", " ", v) for v in vals]


def sort_key(f: DpdFinding) -> tuple[int, str, int, str]:
    order = next(i for i, s in enumerate(SOURCES) if s.name == f.row.source)
    return (order, f.row.file, f.row.line, f.check)


def write_report(findings: list[DpdFinding], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["\t".join(REPORT_COLUMNS)]
    lines += ["\t".join(report_line(f)) for f in sorted(findings, key=sort_key)]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def open_db(path: Path) -> DpdDb:
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    return DpdDb(con)


def run_dpd(docs: list[Doc], db_path: Path, report_path: Path) -> int:
    pr.green_tmr("open DPD database")
    if not db_path.exists():
        pr.no(str(db_path))
        return 1
    db = open_db(db_path)
    pr.yes("ok")
    all_findings: list[DpdFinding] = []
    for doc in docs:
        pr.green_tmr(f"{doc.source} DPD check")
        counts: Counter[str] = Counter()
        for row in doc.rows:
            found = classify_row(row, db, _dialect(doc.source))
            all_findings += found
            for f in found:
                counts[f.bucket] += 1
            if not found:
                st = status_of(row, _dialect(doc.source))
                counts["SKIPPED" if st == "SKIPPED" else "CONFIRMED"] += 1
        pr.yes(f"{len(doc.rows)} rows")
        for bucket in (
            "IMPOSSIBLE",
            "AMBIGUOUS",
            "NOT-FOUND",
            "ROOT-MISMATCH",
            "CONFIRMED",
            "SKIPPED",
        ):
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
