"""Read-only check that the per pages, the SBS rows in dpd-db and sbs_index.csv agree with the source epub (the epub is the source of truth)."""

import argparse
import bisect
import contextlib
import difflib
import html
import io
import json
import os
import re
import shlex
import sqlite3
import sys
import unicodedata
import zipfile
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from rich.markup import escape

from kamma.edits.scripts import sbs_sync
from scripts.sbs_check import CITE_BARE, CITE_FULL, cites, load_index, page_chants
from scripts.verify_key import CITATION_LINE, Doc, page_rows
from tools.printer import printer as pr

ROOT = Path(__file__).resolve().parent.parent
PER_DIR = ROOT / "docs/6-pali-class/sbs-per-analysis"
MIN_FRAGMENT = 8  # letters; shorter fragments of an ellipsis sentence are not checked
WINDOW_PAD = 30  # letters of epub text kept either side of the best match when locating a difference
ELLIPSIS = re.compile(r"…|\.\.\.")

EPUB = Path("sources/SBS_Pali-English_Recitations.epub")
INDEX = Path("/Users/deva/Documents/dpd-db/shared_data/sbs_csvs/sbs_index.csv")
TEXT_DIR = "OEBPS/Text/"

# Whole-chapter files: they hold several chants, so they are not one chant's text (read_epub also splits them into `stem#k` sections).
CHAPTER_FILES = {
    "protective-recitations",
    "funeral-recitations",
    "thanksgiving-recitations",
    "enumeration-of-phenomena",
}
# Chants the subtitle auto-match misses (verified 2026-11-27 from <title> and subtitle).
OVERRIDES: dict[int, list[str]] = {
    19: ["anupubba-sikkha", "gradual-training"],
    27: ["principles-of-cordiality"],
    29: ["striving-according-to-dhamma"],
    39: ["dhammacakkappavattana", "wheel-of-dhamma-full"],
    40: ["anatta-lakkhana", "characteristic-of-not-self"],
    41: ["aditta-pariyaya", "exposition-on-burning"],
    49: ["invitation-to-the-devas"],
    65: ["enumeration-of-phenomena#0"],  # first section of a chapter file
    76: ["passage-on-preliminary-paying-of-homage-protective"],
}
# Chants with no epub text at all (none today: 75 and 77 come from the second epub, see SECOND).
NOT_IN_EPUB: set[int] = set()
# Second source (sources/Nanatusita_Bhikkhupatimokkha.epub): chant -> its xhtml stems, read as `nt:<stem>`, Pāli only (decision 4.5).
SECOND_EPUB = Path("sources/Nanatusita_Bhikkhupatimokkha.epub")
SECOND: dict[int, list[str]] = {
    75: ["pubbakicca"],
    76: ["pubba-bhaga"],
    77: ["siluddesa", "ovada-patimokkha"],
}
SECOND_PREFIX = "nt:"

SUBTITLE = re.compile(r'<div class="subtitle">(.*?)</div>', re.S)
H2 = re.compile(r"<h2[^>]*>(.*?)</h2>", re.S)
TOKEN = re.compile(
    r'<p class="(?P<pcls>pali-[a-z-]+)">(?P<ptext>.*?)</p>'
    r'|<div class="suttaref">\s*<p>(?P<cite>.*?)</p>\s*</div>',
    re.S,
)


@dataclass
class Cite:
    label: str  # the `[...]` text without brackets
    last: int  # index of the last Pāli paragraph the citation covers (inclusive)
    first: int  # index of the first one (after the previous citation)


@dataclass
class EpubFile:
    stem: str
    title: str = ""
    h2: str = ""
    subtitles: list[str] = field(default_factory=list)
    paras: list[str] = field(default_factory=list)
    cites: list[Cite] = field(default_factory=list)


# ---------------------------------------------------------------- text keys


def pkey(text: str) -> str:
    """Comparison key of Pāli text: `sbs_sync.norm`, `ṁ` as `ṃ`, letters only (spaces, hyphens, apostrophes, punctuation, digits and case do not count)."""
    return "".join(c for c in sbs_sync.norm(text).replace("ṁ", "ṃ") if c.isalpha())


def clean(fragment: str) -> str:
    """Epub markup to text: endnote `<sup>` removed, tags removed, entities unescaped, spaces collapsed."""
    fragment = re.sub(r"<sup>.*?</sup>", "", fragment, flags=re.S)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return " ".join(html.unescape(fragment).replace("\xa0", " ").split())


# ---------------------------------------------------------------- epub reading


def parse_file(raw: str, stem: str) -> EpubFile:
    """One xhtml text (or one `<h2>` section of it) as an EpubFile."""
    ef = EpubFile(stem=stem)
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    ef.title = clean(m.group(1)) if m else ""
    m = H2.search(raw)
    ef.h2 = clean(m.group(1)) if m else ""
    ef.subtitles = [clean(s) for s in SUBTITLE.findall(raw)]
    first = 0
    for t in TOKEN.finditer(raw):
        if t.group("pcls"):
            ef.paras.append(clean(t.group("ptext")))
        elif ef.paras:
            label = clean(t.group("cite")).strip("[]").strip()
            if len(ef.paras) > first:
                ef.cites.append(Cite(label, len(ef.paras) - 1, first))
                first = len(ef.paras)
            else:  # a second citation for the same passage
                prev = ef.cites[-1]
                ef.cites.append(Cite(label, prev.last, prev.first))
    return ef


def read_epub(path: Path) -> dict[str, EpubFile]:
    """The text files of the epub by stem. A CHAPTER_FILES file is also split at its `<h2>` headings into `stem#0`, `stem#1`, ... (a chant such as 65 lives in one section)."""
    out: dict[str, EpubFile] = {}
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            if not (name.startswith(TEXT_DIR) and name.endswith(".xhtml")):
                continue
            raw = z.read(name).decode("utf-8")
            stem = Path(name).stem
            out[stem] = parse_file(raw, stem)
            if stem in CHAPTER_FILES:
                parts = re.split(r"(?=<h2[ >])", raw)[1:]
                for k, part in enumerate(parts):
                    out[f"{stem}#{k}"] = parse_file(part, f"{stem}#{k}")
    return out


def read_second(path: Path, stems: Sequence[str]) -> dict[str, EpubFile]:
    """The Pāli of the named files of the second epub, as `nt:<stem>` EpubFiles: the `<p>`/`<li>` text of the first `<h1>` section only (the English is a second `<h1>`), citation paragraphs `[...]` skipped, `〈 〉` and `[3x]` removed."""
    out: dict[str, EpubFile] = {}
    with zipfile.ZipFile(path) as z:
        for stem in stems:
            raw = z.read(f"{TEXT_DIR}{stem}.xhtml").decode("utf-8")
            section = re.split(r"<h1", raw.split("<body", 1)[1])[1]
            ef = EpubFile(stem=SECOND_PREFIX + stem)
            for m in re.finditer(r"<(p|li)\b[^>]*>(.*?)</\1>", section, re.S):
                text = clean(m.group(2))
                if re.fullmatch(r"\s*\[[^\]]*\]\s*", text):
                    continue
                text = re.sub(r"\[\d+x\]", "", text)
                ef.paras.append(
                    " ".join(text.replace("〈", "").replace("〉", "").split())
                )
            out[ef.stem] = ef
    return out


def chant_files(
    index: list[dict[str, str]], epub: dict[str, EpubFile]
) -> dict[int, list[str]]:
    """Chant number -> epub file stems: subtitle auto-match (every matching file), chapter files skipped, OVERRIDES applied, NOT_IN_EPUB left empty, then the SECOND stems that were read."""
    by_key: dict[str, list[str]] = {}
    for stem, ef in epub.items():
        if stem in CHAPTER_FILES or "#" in stem:
            continue
        for sub in ef.subtitles:
            by_key.setdefault(pkey(sub), []).append(stem)
    out: dict[int, list[str]] = {}
    for row in index:
        n = int(row["index"])
        if n in NOT_IN_EPUB:
            out[n] = []
        elif n in OVERRIDES:
            out[n] = list(OVERRIDES[n])
        else:
            out[n] = list(dict.fromkeys(by_key.get(pkey(row["pali_chant"]), [])))
    for n, stems in SECOND.items():
        if n in out:
            out[n] += [SECOND_PREFIX + st for st in stems if SECOND_PREFIX + st in epub]
    return out


# ---------------------------------------------------------------- Pāli comparison


@dataclass
class Finding:
    kind: str  # PAGE-PALI | SBS-PALI | WRONG-CHANT | NAME | PAGE-CITE | SBS-CITE
    chant: int
    where: str  # `path:line` of a page, or `id,id column` of SBS rows
    text: str  # the page sentence / SBS value that differs
    diffs: list[tuple[str, str]] = field(
        default_factory=list
    )  # (old words, epub words)
    note: str = ""
    data: dict[str, object] = field(default_factory=dict)  # what the proposals need

    def __str__(self) -> str:
        diff = "; ".join(f"{a or '∅'} → {b or '∅'}" for a, b in self.diffs)
        head = f"{self.kind} chant {self.chant} {self.where}"
        return f"{head}: {diff or self.text[:80]}" + (
            f" [{self.note}]" if self.note else ""
        )


@dataclass
class ChantText:
    """The epub Pāli text of one chant: its words, the letter key, and each key letter's word index."""

    words: list[str] = field(default_factory=list)
    key: str = ""
    owner: list[int] = field(default_factory=list)


def letter_words(words: list[str]) -> tuple[list[str], str, list[int]]:
    """Words that have letters, their joined key, and the word index of each key letter."""
    kept: list[str] = []
    keys: list[str] = []
    owner: list[int] = []
    for w in words:
        k = pkey(w)
        if k:
            kept.append(w)
            keys.append(k)
            owner += [len(kept) - 1] * len(k)
    return kept, "".join(keys), owner


def chant_text(epub: dict[str, EpubFile], stems: list[str]) -> ChantText:
    words = [w for stem in stems for para in epub[stem].paras for w in para.split()]
    kept, key, owner = letter_words(words)
    return ChantText(kept, key, owner)


def fragments(sentence: str) -> list[str]:
    """The parts of a sentence that must be found in the epub: the whole sentence, or each ellipsis fragment of MIN_FRAGMENT or more letters."""
    parts = ELLIPSIS.split(sentence)
    if len(parts) == 1:
        return [sentence] if pkey(sentence) else []
    return [p for p in parts if len(pkey(p)) >= MIN_FRAGMENT]


def span_words(lo: int, hi: int, owner: list[int], n_words: int) -> tuple[int, int]:
    """Whole-word range [first, last) for the letter range [lo, hi); an empty range inside a word is that word, between two words it is empty."""
    if hi > lo:
        return owner[lo], owner[hi - 1] + 1
    if 0 < lo < len(owner) and owner[lo - 1] == owner[lo]:
        return owner[lo], owner[lo] + 1
    at = owner[lo] if lo < len(owner) else n_words
    return at, at


def merge(regions: list[tuple[int, int, int, int]]) -> list[tuple[int, int, int, int]]:
    """Merge regions whose page or epub word ranges overlap or touch."""
    out: list[tuple[int, int, int, int]] = []
    for r in sorted(regions):
        if out and (r[0] <= out[-1][1] or r[2] <= out[-1][3]):
            a, b, c, d = out[-1]
            out[-1] = (a, max(b, r[1]), min(c, r[2]), max(d, r[3]))
        else:
            out.append(r)
    return out


def align(pk: str, ct: ChantText) -> tuple[difflib.SequenceMatcher[str], int, str]:
    """A letter alignment of a fragment key with its best-matching epub span (the longest common run, widened by WINDOW_PAD), the span's start in the chant key, and the span."""
    anchor = difflib.SequenceMatcher(None, pk, ct.key, autojunk=False)
    best = anchor.find_longest_match(0, len(pk), 0, len(ct.key))
    start = max(0, best.b - best.a - WINDOW_PAD)
    end = min(len(ct.key), best.b - best.a + len(pk) + WINDOW_PAD)
    span = ct.key[start:end]
    return difflib.SequenceMatcher(None, pk, span, autojunk=False), start, span


def locate(frag: str, ct: ChantText) -> list[tuple[str, str]]:
    """Where a fragment departs from its best-matching epub span: (page words, epub words) pairs, widened to whole words on both sides."""
    pwords, pk, powner = letter_words(frag.split())
    if not pk or not ct.key:
        return []
    sm, start, _ = align(pk, ct)
    regions: list[tuple[int, int, int, int]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        j1 += start
        j2 += start
        if tag == "insert" and i1 in (0, len(pk)):
            continue  # epub text beyond either end of the fragment
        a, b = span_words(i1, i2, powner, len(pwords))
        c, d = span_words(j1, j2, ct.owner, len(ct.words))
        regions.append((a, b, c, d))
    return [
        (
            " ".join(pwords[a:b]),
            " ".join(ct.words[c:d]).replace("ṁ", "ṃ").replace("Ṁ", "Ṃ"),
        )
        for a, b, c, d in merge(regions)
    ]


def check_text(
    text: str, own: ChantText, others: dict[int, ChantText]
) -> tuple[str, int, list[tuple[str, str]]]:
    """('' | 'PALI' | 'WRONG-CHANT', other chant or 0, differences) for a page sentence or SBS example."""
    text = re.sub(r"</?b>", "", text)  # tag_replace works on the plain text
    missing = [f for f in fragments(text) if pkey(f) not in own.key]
    if not missing:
        return "", 0, []
    for n, ct in others.items():
        if all(pkey(f) in ct.key for f in missing):
            return "WRONG-CHANT", n, []
    diffs: list[tuple[str, str]] = []
    for f in missing:
        diffs += locate(f, own)
    return "PALI", 0, diffs


def pali_title(lines: list[str]) -> tuple[str, int] | None:
    """(text, 1-based line) of a page's Pāli title: the plain line after the English bold title, when a citation line, or a blank line and more plain text, follows it before any table."""
    for i, line in enumerate(lines):
        if re.match(r"^\*\*.+\*\*\s*$", line.strip()):
            break
    else:
        return None
    rest = [(j, ln) for j, ln in enumerate(lines[i + 1 :], start=i + 1) if ln.strip()]
    if len(rest) < 2:
        return None
    (j, title), (k, after) = rest[0], rest[1]

    def plain(t: str) -> bool:
        return not t.lstrip().startswith(("[", "|", "#", "*", "-", ">"))

    cited = bool(CITATION_LINE.match(after.strip()))
    if plain(title) and (cited or (plain(after) and k > j + 1)):
        return title.strip(), j + 1
    return None


def drop_bold_blocks(block: list[str]) -> list[str]:
    """The lines of a sentence block that are not part of a (possibly multi-line) bold English translation."""
    out: list[str] = []
    bold = False
    for ln in block:
        s = ln.strip()
        if not bold and s.startswith("**"):
            bold = not s.endswith("**") or len(s) == 2
            continue
        if bold:
            bold = not s.endswith("**")
            continue
        out.append(ln)
    return out


@dataclass
class PageSentence:
    sentence: str
    line: int  # 1-based line of its first line
    label: str  # the page citation label above it ("" if none)
    cite_line: int  # 1-based line of that citation (0 if none)
    untabled: bool = False  # a Pāli line with no table under it


ITALIC = re.compile(
    r"^\*(?!\*).+(?<!\*)\*$"
)  # an italic `*...*` line: English, never Pāli
NOT_PALI_START = ("|", "#", "*", "-", ">", "<", "!", "\\>", "[←", "[→")


ENGLISH_WORDS = frozenset(
    "the of and to is be may a an in with who this that for by he his it as are not "
    "you your on from which them they we our one all have has had was were been".split()
)


def plain_pali_line(s: str) -> bool:
    """A stripped page line that can be a Pāli sentence line: plain text with letters, no table, heading, bold or italic, list, quote, link, citation, one-word `[tag]` or English (two or more common English words)."""
    if (
        not s
        or s.startswith(NOT_PALI_START)
        or "](" in s
        or re.fullmatch(r"\[[^\]\s]+\]", s)
        or not any(c.isalpha() for c in s)
    ):
        return False
    words = [w.strip(".,;:!?()[]'\"“”‘’").lower() for w in s.split()]
    return sum(w in ENGLISH_WORDS for w in words) < 2


def untabled_runs(lines: list[str], skip: set[int]) -> list[tuple[int, list[str]]]:
    """(1-based first line, stripped lines) of each run of plain Pāli lines that no table follows, in the body of the page (after the first `***` rule, when the page has one near its top). A run is the lines between two other lines (blank lines do not break it); lines in `skip` (1-based) and the lines of a multi-line bold block are ignored."""
    runs: list[tuple[int, list[str]]] = []
    cur: list[tuple[int, str]] = []
    rule = next(
        (i for i, ln in enumerate(lines[:20], start=1) if ln.strip() == "***"), 0
    )
    bold = False

    def flush(tabled: bool) -> None:
        if cur and not tabled:
            runs.append((cur[0][0], [t for _, t in cur]))
        cur.clear()

    for no, raw in enumerate(lines, start=1):
        s = raw.strip()
        if no <= rule or not s or no in skip:
            continue
        if bold:
            bold = not s.endswith("**")
            flush(False)
        elif s.startswith("**"):
            bold = not s.endswith("**") or len(s) == 2
            flush(False)
        elif s.startswith("|"):
            flush(True)
        elif plain_pali_line(s):
            cur.append((no, s))
        else:
            flush(False)
    flush(False)
    return runs


def page_sentences(path: Path) -> list[PageSentence]:
    """Distinct Pāli sentences of a per page, in order, with their citation: the tabled ones (plain lines above a table) and the untabled ones (plain lines no table follows). Translations, italic English lines and the Pāli title line are left out."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = pali_title(lines)
    doc = Doc("per", str(path))
    page_rows(doc, text)
    seen: dict[str, PageSentence] = {}
    for r in doc.rows:
        block = drop_bold_blocks(r.sentence.split("\n"))
        block = [ln for ln in block if not ITALIC.match(ln.strip())]
        if title and block and block[0].strip() == title[0]:
            block = block[1:]
        sentence = "\n".join(block)
        if not sentence.strip() or sentence in seen:
            continue
        top = r.line - 1
        while top > 0 and lines[top - 1].startswith("|"):
            top -= 1
        first = block[0].strip()
        line = next(
            (j + 1 for j in range(top - 1, -1, -1) if lines[j].strip() == first), r.line
        )
        cite_line = 0
        if r.source_label:
            cite_line = next(
                (
                    j + 1
                    for j in range(line - 1, -1, -1)
                    if CITATION_LINE.match(lines[j].strip())
                ),
                0,
            )
        seen[sentence] = PageSentence(sentence, line, r.source_label, cite_line)
    for first_line, run in untabled_runs(lines, {title[1]} if title else set()):
        sentence = "\n".join(run)
        if sentence not in seen:
            seen[sentence] = PageSentence(sentence, first_line, "", 0, True)
    return sorted(seen.values(), key=lambda ps: ps.line)


def check_pali(
    texts: dict[int, ChantText],
    index: list[dict[str, str]],
    per_dir: Path,
    con: sqlite3.Connection,
) -> list[Finding]:
    """PAGE-PALI, SBS-PALI and WRONG-CHANT findings for every chant that has epub text."""
    out: list[Finding] = []
    chants = {int(r["index"]): r["pali_chant"] for r in index}
    for page in sorted(per_dir.glob("*.md")):
        owned = [int(c["index"]) for c in page_chants(index, page)]
        with_text = [n for n in owned if texts.get(n) and texts[n].key]
        if not with_text:
            continue
        own = ChantText(key="".join(texts[n].key for n in with_text))
        own.words = [w for n in with_text for w in texts[n].words]
        own.owner = [i for i, w in enumerate(own.words) for _ in pkey(w)]
        others = {n: t for n, t in texts.items() if n not in owned and t.key}
        for ps in page_sentences(page):
            sentence, line = ps.sentence, ps.line
            kind, other, diffs = check_text(sentence, own, others)
            where = f"{page.relative_to(ROOT) if page.is_relative_to(ROOT) else page}:{line}"
            if kind == "WRONG-CHANT":
                out.append(
                    Finding(
                        "WRONG-CHANT",
                        with_text[0],
                        where,
                        sentence,
                        note=f"page sentence is in chant {other}'s epub text",
                        data={
                            "side": "page",
                            "path": str(page),
                            "line": line,
                            "other": other,
                        },
                    )
                )
            elif kind:
                out.append(
                    Finding(
                        "PAGE-PALI",
                        with_text[0],
                        where,
                        sentence,
                        diffs,
                        data={
                            "path": str(page),
                            "line": line,
                            "ct": own,
                            "untabled": ps.untabled,
                        },
                    )
                )
    for n, name in chants.items():
        ct = texts.get(n)
        if not ct or not ct.key:
            continue
        others = {m: t for m, t in texts.items() if m != n and t.key}
        for col_n, group in (("1", "sbs_1"), ("2", "sbs_2")):
            rows = sbs_sync.load_rows(
                con, group, f"s.sbs_chant_pali_{col_n} = ?", (name,)
            )
            by_example: dict[str, list[int]] = {}
            for row in rows:
                by_example.setdefault(row[4], []).append(row[0])
            for example, ids in by_example.items():
                kind, other, diffs = check_text(example, ct, others)
                if not kind:
                    continue
                col = f"sbs_example_{col_n}"
                where = f"{','.join(map(str, ids))} {col}"
                data = {"side": "sbs", "ids": ids, "column": col}
                if kind == "WRONG-CHANT":
                    out.append(
                        Finding(
                            "WRONG-CHANT",
                            n,
                            where,
                            example,
                            note=f"SBS example is in chant {other}'s epub text",
                            data={**data, "other": other},
                        )
                    )
                else:
                    out.append(
                        Finding(
                            "SBS-PALI",
                            n,
                            where,
                            example,
                            diffs,
                            data={**data, "ct": ct},
                        )
                    )
    return out


# ---------------------------------------------------------------- names


def eng_fold(text: str) -> str:
    """English title for comparison: NFC, spaces collapsed, `’` as `'`; case and punctuation still count."""
    return " ".join(unicodedata.normalize("NFC", text).replace("’", "'").split())


def closest(old: str, candidates: list[str]) -> str:
    """The candidate whose letters are most like `old`'s."""
    return max(
        candidates,
        key=lambda c: difflib.SequenceMatcher(None, pkey(old), pkey(c)).ratio(),
    )


def english_title(lines: list[str]) -> tuple[str, int] | None:
    """(text, 1-based line) of a page's English title: its first bold-only line."""
    for i, line in enumerate(lines):
        m = re.match(r"^\*\*(.+)\*\*\s*$", line.strip())
        if m:
            return m.group(1).strip(), i + 1
    return None


def page_headings(lines: list[str]) -> list[tuple[str, int]]:
    """(text, 1-based line) of the `##` headings of a page (the English titles of a page that holds several chants)."""
    return [
        (ln.lstrip("#").strip(), i + 1)
        for i, ln in enumerate(lines)
        if ln.startswith("## ")
    ]


def check_names(
    index: list[dict[str, str]],
    epub: dict[str, EpubFile],
    files: dict[int, list[str]],
    per_dir: Path,
) -> list[Finding]:
    """NAME findings: sbs_index Pāli and English names, and each page's English and Pāli title, against the epub subtitle and `<h2>` text."""
    out: list[Finding] = []
    for row in index:
        n = int(row["index"])
        stems = [st for st in files.get(n) or [] if not st.startswith(SECOND_PREFIX)]
        if not stems:
            continue
        subs = [s for st in stems for s in epub[st].subtitles[:1]]
        h2s = [epub[st].h2 for st in stems]
        if subs and pkey(row["pali_chant"]) not in {pkey(s) for s in subs}:
            out.append(
                Finding(
                    "NAME",
                    n,
                    f"index row {n} pali_chant",
                    row["pali_chant"],
                    [(row["pali_chant"], subs[0])],
                    data={"target": "index", "row": n, "column": "pali_chant"},
                )
            )
        if eng_fold(row["english_chant"]) not in {eng_fold(h) for h in h2s}:
            out.append(
                Finding(
                    "NAME",
                    n,
                    f"index row {n} english_chant",
                    row["english_chant"],
                    [(row["english_chant"], closest(row["english_chant"], h2s))],
                    data={"target": "index", "row": n, "column": "english_chant"},
                )
            )
    for page in sorted(per_dir.glob("*.md")):
        chants = page_chants(index, page)
        lines = page.read_text(encoding="utf-8").splitlines()
        shown = str(page.relative_to(ROOT) if page.is_relative_to(ROOT) else page)
        if len(chants) == 1:
            n = int(chants[0]["index"])
            stems = [
                st for st in files.get(n) or [] if not st.startswith(SECOND_PREFIX)
            ]
            if not stems:
                continue
            subs = {pkey(s) for st in stems for s in epub[st].subtitles[:1]}
            h2s = {eng_fold(epub[st].h2) for st in stems}
            eng = english_title(lines)
            pt = pali_title(lines)
            raw_h2 = [epub[st].h2 for st in stems]
            raw_sub = [s for st in stems for s in epub[st].subtitles[:1]]
            if eng and pt:  # English bold line, Pāli title line
                if eng_fold(eng[0]) not in h2s:
                    out.append(
                        Finding(
                            "NAME",
                            n,
                            f"{shown}:{eng[1]}",
                            eng[0],
                            [(eng[0], closest(eng[0], raw_h2))],
                            data={
                                "target": "page",
                                "path": str(page),
                                "line": eng[1],
                                "what": "english",
                            },
                        )
                    )
                if raw_sub and pkey(pt[0]) not in subs:
                    out.append(
                        Finding(
                            "NAME",
                            n,
                            f"{shown}:{pt[1]}",
                            pt[0],
                            [(pt[0], closest(pt[0], raw_sub))],
                            data={
                                "target": "page",
                                "path": str(page),
                                "line": pt[1],
                                "what": "pali",
                            },
                        )
                    )
            elif eng:
                # one bold line that may be either name: it must match one of them
                if eng_fold(eng[0]) not in h2s and pkey(eng[0]) not in subs:
                    out.append(
                        Finding(
                            "NAME",
                            n,
                            f"{shown}:{eng[1]}",
                            eng[0],
                            [(eng[0], closest(eng[0], raw_h2 + raw_sub))],
                            note="the bold line may be the English or the Pāli name",
                            data={
                                "target": "page",
                                "path": str(page),
                                "line": eng[1],
                                "what": "either",
                            },
                        )
                    )
        else:
            heads = page_headings(lines)
            for chant, head in zip(chants, heads, strict=False):
                n = int(chant["index"])
                stems = [
                    st for st in files.get(n) or [] if not st.startswith(SECOND_PREFIX)
                ]
                if stems and eng_fold(head[0]) not in {
                    eng_fold(epub[st].h2) for st in stems
                }:
                    out.append(
                        Finding(
                            "NAME",
                            n,
                            f"{shown}:{head[1]}",
                            head[0],
                            [(head[0], epub[stems[0]].h2)],
                            data={
                                "target": "page",
                                "path": str(page),
                                "line": head[1],
                                "what": "english",
                            },
                        )
                    )
    return out


# ---------------------------------------------------------------- citations

# Numbering aliases: a citation token as the page / SBS writes it -> the epub's form. Both sides are
# mapped before they are compared, so `SNP8` agrees with `Snp 1.8`. Not rewritten anywhere (spec decision 2).
ALIASES: dict[str, str] = {
    # kamma/tech.md -> Sutta Reference Links ("The SBS book numbers some books sequentially")
    "TH251": "THAG16.4",
    "TH257": "THAG16.10",
    "SNP8": "SNP1.8",
    "SNP22": "SNP2.10",
    "KN1.7": "KP7",
    "KN7.5": "PV5",
    # same sequential numbering of Snp (Uragavagga has 12 suttas, so SNP13 = Snp 2.1); the page link
    # of per-53 (`SNP 16`) is `#snp2.4`
    "SNP13": "SNP2.1",
    "SNP16": "SNP2.4",
}
# Book abbreviations the pages / SBS and the epub write differently (the number part is unchanged):
# tech.md lists `KN 1.7` -> Kp 7, and the pages' own `KHP` label is the same Khuddakapāṭha;
# `DS`/`DSa` are the SBS's Dhammasaṅgaṇī and its commentary, the epub's `Dhs`/`Dhs A`.
BOOK_ALIASES: dict[str, str] = {"KHP": "KP", "DS": "DHS", "DSA": "DHSA"}
RANGE = re.compile(r"^([A-Z]+)((?:\d+\.)*)(\d+)-(\d+)$")
SPLIT = re.compile(r"^([A-Z]+)(\d.*)?$")
MAX_RANGE = 200


def expand(token: str) -> list[str]:
    """`DHP277-279` -> DHP277, DHP278, DHP279 (the last number runs through the range)."""
    m = RANGE.match(token)
    if not m:
        return [token]
    lo, hi = int(m.group(3)), int(m.group(4))
    if hi < lo or hi - lo > MAX_RANGE:
        return [token]
    return [f"{m.group(1)}{m.group(2)}{k}" for k in range(lo, hi + 1)]


def cite_tokens(label: str) -> list[str]:
    """Tokens of a citation label: `sbs_check.cites` with ranges expanded; a part that gives no token stays as its raw upper-case text (spaces removed)."""
    label = label.replace("–", "-").replace(" & ", " / ")
    out = [t for tok in cites(label) for t in expand(tok)]
    book_seen = False
    for part in (p.strip() for p in label.split(" / ")):
        if not part:
            continue
        if CITE_FULL.match(part):
            book_seen = True
        elif not (CITE_BARE.match(part) and book_seen):
            out.append(re.sub(r"\s+", "", part.upper()))
    return out


def tokens_agree(a: str, b: str) -> bool:
    """Same book (after BOOK_ALIASES), and the same number, or one a prefix of the other at a `.` boundary (a book with no number is a prefix of any); after ALIASES."""
    a, b = ALIASES.get(a, a), ALIASES.get(b, b)
    ma, mb = SPLIT.match(a), SPLIT.match(b)
    if not ma or not mb:
        return a == b
    book_a = BOOK_ALIASES.get(ma.group(1), ma.group(1))
    book_b = BOOK_ALIASES.get(mb.group(1), mb.group(1))
    if book_a != book_b:
        return False
    na, nb = ma.group(2) or "", mb.group(2) or ""
    if not na or not nb or na == nb:
        return True
    return na.startswith(nb + ".") or nb.startswith(na + ".")


def cite_unmatched(ours: list[str], epub: list[str]) -> list[str]:
    """Our citation tokens, when none of them has an epub partner; [] if at least one agrees (extra parallels on either side are not a difference, owner 2026-11-27)."""
    lone = [a for a in ours if not any(tokens_agree(a, b) for b in epub)]
    return lone if len(lone) == len(ours) else []


class Passages:
    """Finds the epub paragraph where a text starts, and the citations that cover it."""

    def __init__(self, epub: dict[str, EpubFile], files: dict[int, list[str]]) -> None:
        self.epub = epub
        self.files = files
        self.cache: dict[str, tuple[str, list[int]]] = {}

    def keyed(self, stem: str) -> tuple[str, list[int]]:
        if stem not in self.cache:
            keys = [pkey(p) for p in self.epub[stem].paras]
            starts, acc = [], 0
            for k in keys:
                starts.append(acc)
                acc += len(k)
            self.cache[stem] = ("".join(keys), starts)
        return self.cache[stem]

    def cites(self, chants: list[int], text: str) -> list[list[str]]:
        """The epub citation labels of each paragraph where `text` starts, one list per occurrence in the chants' files (empty if it is not found or no citation covers it)."""
        frags = fragments(re.sub(r"</?b>", "", text))
        if not frags:
            return []
        k = pkey(frags[0])
        out: list[list[str]] = []
        for n in chants:
            for stem in self.files.get(n, []):
                full, starts = self.keyed(stem)
                pos = full.find(k)
                while pos >= 0:
                    pi = bisect.bisect_right(starts, pos) - 1
                    labels = [
                        c.label
                        for c in self.epub[stem].cites
                        if c.first <= pi <= c.last
                    ]
                    if labels and labels not in out:
                        out.append(labels)
                    pos = full.find(k, pos + 1)
        return out


def first_difference(ours: list[str], occurrences: list[list[str]]) -> list[str] | None:
    """The epub labels of the first occurrence when none of the occurrences agrees with our tokens, else None."""
    if not occurrences:
        return None
    if any(not cite_unmatched(ours, epub_cite_tokens(o)) for o in occurrences):
        return None
    return occurrences[0]


def epub_cite_tokens(labels: list[str]) -> list[str]:
    return [t for lab in labels for t in cite_tokens(lab)]


def check_cites(
    passages: Passages,
    index: list[dict[str, str]],
    per_dir: Path,
    con: sqlite3.Connection,
) -> list[Finding]:
    """PAGE-CITE and SBS-CITE findings: the citation of a passage against the epub `suttaref` of the same passage."""
    out: list[Finding] = []
    for page in sorted(per_dir.glob("*.md")):
        owned = [int(c["index"]) for c in page_chants(index, page)]
        if not any(passages.files.get(n) for n in owned):
            continue
        shown = str(page.relative_to(ROOT) if page.is_relative_to(ROOT) else page)
        seen: set[tuple[int, tuple[str, ...]]] = set()
        for ps in page_sentences(page):
            if not ps.label or not ps.cite_line:
                continue
            labels = first_difference(
                cite_tokens(ps.label), passages.cites(owned, ps.sentence)
            )
            if not labels or (ps.cite_line, tuple(labels)) in seen:
                continue
            seen.add((ps.cite_line, tuple(labels)))
            out.append(
                Finding(
                    "PAGE-CITE",
                    owned[0],
                    f"{shown}:{ps.cite_line}",
                    ps.label,
                    [(ps.label, " / ".join(labels))],
                    data={
                        "path": str(page),
                        "line": ps.cite_line,
                        "sentence_line": ps.line,
                        "sentence": ps.sentence,
                        "epub": labels,
                    },
                )
            )
    for row in index:
        n = int(row["index"])
        if not passages.files.get(n):
            continue
        for col_n, group in (("1", "sbs_1"), ("2", "sbs_2")):
            rows = sbs_sync.load_rows(
                con, group, f"s.sbs_chant_pali_{col_n} = ?", (row["pali_chant"],)
            )
            by_key: dict[tuple[str, str], list[int]] = {}
            for r in rows:
                if r[3]:
                    by_key.setdefault((r[4], r[3]), []).append(r[0])
            for (example, source), ids in by_key.items():
                labels = first_difference(
                    cite_tokens(source), passages.cites([n], example)
                )
                if labels:
                    col = f"sbs_source_{col_n}"
                    out.append(
                        Finding(
                            "SBS-CITE",
                            n,
                            f"{','.join(map(str, ids))} {col}",
                            source,
                            [(source, " / ".join(labels))],
                            data={
                                "ids": ids,
                                "column": col,
                                "example": example,
                                "epub": labels,
                            },
                        )
                    )
    return out


# ---------------------------------------------------------------- corpus lookup (page ≠ epub citations only)

CORPUS = Path(
    "/Users/deva/Documents/dpd-db/resources/sc-data/sc_bilara_data/root/pli/ms/sutta"
)
# Citation book -> (folder under the corpus, how many numbers name a file). Books not listed
# (VIBH, DHS, commentaries, traditions) are outside `sutta/` and resolve to nothing.
CORPUS_BOOKS: dict[str, tuple[str, int]] = {
    "DN": ("dn", 1),
    "MN": ("mn", 1),
    "SN": ("sn", 2),
    "AN": ("an", 2),
    "DHP": ("kn/dhp", 1),  # verse numbers on every side; files are verse ranges
    "KP": ("kn/kp", 1),
    "PV": ("kn/pv", 1),
    "SNP": ("kn/snp", 2),
    "THAG": ("kn/thag", 2),
    "TH": ("kn/thag", 2),
}
# Books whose bare number is a sequential sutta number in SBS / the pages (`SNP53` = Snp 4.15,
# `TH195` = Thag 4.10, `PV27` = pv27) but a PTS verse number in the epub (`Snp 949`, `Pv 422`):
# both readings are tried.
VERSE_BOOKS = {"SNP", "THAG", "TH", "PV"}
STEM = re.compile(r"^([a-z]+)((?:\d+\.)*)(\d+)(?:-(\d+))?$")
VERSE_REF = re.compile(r"\b(vnp|vns)(\d+)\b")
# A passage is found in a file when at least FOUND of its SHINGLE-letter runs (of the `pkey`, so word
# division, hyphens and apostrophes do not matter) occur in the file's key. Calibrated in task 2.1
# (plan.md): genuine pairs score >= 0.43, unrelated text < 0.4; stock formulae score high anywhere.
SHINGLE = 10
FOUND = 0.4


@dataclass
class CorpusFile:
    path: Path
    prefix: str  # numbers before the last, with their dots ("45." for sn45.104-108)
    lo: int
    hi: int


class Corpus:
    """Maps citation tokens to bilara root files and tests whether a passage occurs in them."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.reference = (
            root.parents[3] / "reference" / root.relative_to(root.parents[3] / "root")
        )
        self.books: dict[str, list[CorpusFile]] = {}
        self.verses: dict[str, dict[tuple[str, int], str]] = {}
        self.keys: dict[Path, str] = {}

    def book(self, folder: str) -> list[CorpusFile]:
        """The files of a book folder in numeric order."""
        if folder not in self.books:
            files: list[CorpusFile] = []
            for p in (self.root / folder).rglob("*_root-pli-ms.json"):
                m = STEM.match(p.name.split("_")[0])
                if m:
                    lo = int(m.group(3))
                    files.append(CorpusFile(p, m.group(2), lo, int(m.group(4) or lo)))
            files.sort(key=lambda f: ([int(x) for x in f.prefix.split(".") if x], f.lo))
            self.books[folder] = files
        return self.books[folder]

    def verse_file(self, folder: str, n: int) -> Path | None:
        """The root file holding PTS verse `n` of a book (bilara reference `vnp`, else `vns`)."""
        if folder not in self.verses:
            found: dict[tuple[str, int], str] = {}
            for p in (self.reference / folder).rglob("*_reference.json"):
                for m in VERSE_REF.finditer(p.read_text(encoding="utf-8")):
                    found.setdefault(
                        (m.group(1), int(m.group(2))), p.name.split("_")[0]
                    )
            self.verses[folder] = found
        stem = self.verses[folder].get(("vnp", n)) or self.verses[folder].get(
            ("vns", n)
        )
        return next(
            (f.path for f in self.book(folder) if f.path.name.split("_")[0] == stem),
            None,
        )

    def files(self, token: str) -> list[Path]:
        """Root files a citation token may name; [] when the book is outside `sutta/` or no file covers it."""
        token = ALIASES.get(token, token)
        m = SPLIT.match(token)
        if not m or not m.group(2):
            return []
        book = BOOK_ALIASES.get(m.group(1), m.group(1))
        if book not in CORPUS_BOOKS:
            return []
        folder, depth = CORPUS_BOOKS[book]
        nums = m.group(2).split(".")
        if not all(x.isdigit() for x in nums):
            return []
        out: list[Path] = []
        files = self.book(folder)
        if len(nums) >= depth:
            nums = nums[:depth]
            prefix = "".join(x + "." for x in nums[:-1])
            last = int(nums[-1])
            out += [
                f.path for f in files if f.prefix == prefix and f.lo <= last <= f.hi
            ]
        elif book in VERSE_BOOKS:  # a bare number: sequential sutta number
            k = int(nums[0])
            if 0 < k <= len(files):
                out.append(files[k - 1].path)
        if book in VERSE_BOOKS and len(nums) == 1:  # ... or PTS verse number
            v = self.verse_file(folder, int(nums[0]))
            if v and v not in out:
                out.append(v)
        return out

    def key(self, path: Path) -> str:
        """The `pkey` of a root file's whole text."""
        if path not in self.keys:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.keys[path] = pkey(" ".join(data.values()))
        return self.keys[path]

    def found_in(self, passage: str, path: Path) -> float:
        """Share of the passage's SHINGLE-letter runs (within each ellipsis fragment; a shorter fragment is one run) present in the file's key."""
        runs: list[str] = []
        for frag in fragments(re.sub(r"</?b>", "", passage)) or [passage]:
            k = pkey(frag)
            runs += [k[i : i + SHINGLE] for i in range(max(1, len(k) - SHINGLE + 1))]
        runs = [r for r in runs if r]
        if not runs:
            return 0.0
        have = self.key(path)
        return sum(r in have for r in runs) / len(runs)

    def score(self, passage: str, token: str) -> float | None:
        """Best `found_in` over the token's files; None when the token names no file in `sutta/`."""
        paths = self.files(token)
        if not paths:
            return None
        return max(self.found_in(passage, p) for p in paths)

    def verdict(
        self, passage: str, ours: list[str], epub: list[str]
    ) -> tuple[str, dict[str, float | None]]:
        """`same-sutta` (one of ours and an epub token name the same file: a numbering difference, kept, owner 2026-11-27) / `epub-verified` (an epub token's file holds the passage) / `epub-error` (only one of ours does) / `judge`, with each token's score."""
        scores = {t: self.score(passage, t) for t in dict.fromkeys(epub + ours)}
        epub_files = {p for t in epub for p in self.files(t)}
        if any(p in epub_files for t in ours for p in self.files(t)):
            return "same-sutta", scores

        def hit(tokens: list[str]) -> bool:
            return any((scores[t] or 0) >= FOUND for t in tokens)

        if hit(epub):
            return "epub-verified", scores
        if hit(ours):
            return "epub-error", scores
        return "judge", scores


# ---------------------------------------------------------------- proposals (task 2.2)

SBS_SET = "uv run python kamma/edits/scripts/sbs_sync.py set"
OFF_LIMITS = ("pat_", "discourses_")  # columns this thread never writes
SITE = "https://s.dhamma.gift"
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
PURE_LABEL = re.compile(r"^[A-Za-z]+ ?\d+(?:\.\d+)*(?:[-–]\d+)?$")
BOLD = re.compile(r"</?b>")
# Books SBS numbers sequentially by sutta (`SNP13` = Snp 2.1, `TH251` = Thag 16.4, `PV27`), with their corpus folder.
SEQ_BOOKS = {"SNP": "kn/snp", "THAG": "kn/thag", "TH": "kn/thag", "PV": "kn/pv"}
# Book (cite_tokens form, after BOOK_ALIASES) -> the SBS spelling (`KHP7`, `DS1`, `DSa`, `TH251`).
SBS_BOOK = {"KP": "KHP", "DHS": "DS", "DHSA": "DSa", "THAG": "TH"}


@dataclass
class Item:
    id: str
    kind: str
    cls: str  # RULE | JUDGE
    chant: int
    location: str
    old: str
    new: str
    evidence: str
    reasons: list[str] = field(default_factory=list)  # why the item is JUDGE
    edits: list[dict[str, object]] = field(default_factory=list)
    audit: list[dict[str, object]] = field(default_factory=list)  # tagged audit rows
    untabled: bool = False  # a PAGE-PALI item for a line that has no table

    def judge(self, reason: str) -> None:
        self.cls = "JUDGE"
        if reason not in self.reasons:
            self.reasons.append(reason)

    def as_json(self) -> dict[str, object]:
        extra: dict[str, object] = {"untabled": True} if self.untabled else {}
        return {
            **extra,
            "id": self.id,
            "kind": self.kind,
            "class": self.cls,
            "chant": self.chant,
            "location": self.location,
            "old": self.old,
            "new": self.new,
            "evidence": self.evidence,
            "reasons": self.reasons,
            "edits": self.edits,
            "audit": self.audit,
        }


def listed(value: object) -> list[object]:
    """A Finding.data list value (its dict holds mixed types)."""
    return list(value) if isinstance(value, list) else []


def shown(path: Path) -> str:
    return str(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)


Opcodes = Sequence[tuple[str, int, int, int, int]]


def rewrite(text: str, pos: list[int], ops: Opcodes, letters: str) -> str:
    """`text` with letter edits applied: `ops` are opcodes of its key letters (at `pos`) against `letters`. Marks, spaces and line breaks between letters stay; an upper-case letter that is replaced stays upper case."""
    chars = list(text)
    for tag, i1, i2, j1, j2 in reversed(ops):
        if tag == "equal":
            continue
        new = list(letters[j1:j2])
        if i2 - i1 == j2 - j1:  # letter for letter
            for k, c in enumerate(new):
                chars[pos[i1 + k]] = c.upper() if chars[pos[i1 + k]].isupper() else c
        elif i2 > i1:
            if new and chars[pos[i1]].isupper():
                new[0] = new[0].upper()
            chars[pos[i1] : pos[i2 - 1] + 1] = new
        else:
            at = pos[i1] if i1 < len(pos) else (pos[-1] + 1 if pos else len(chars))
            chars[at:at] = new
    return "".join(chars)


def key_positions(text: str) -> list[int] | None:
    """Positions of the letters that make up `pkey(text)`, or None when they do not map one to one."""
    pos = [i for i, c in enumerate(text) if c.isalpha()]
    letters = "".join(text[i] for i in pos).lower().replace("ṁ", "ṃ")
    return pos if letters == pkey(text) else None


def transplant_word(target: str, epub: str) -> str:
    """`target` with its letters changed to `epub`'s (lower case, `ṃ`); its hyphens, apostrophes and punctuation are kept."""
    pos = key_positions(target)
    el = pkey(epub)
    if pos is None or pkey(target) == el:
        return target
    sm = difflib.SequenceMatcher(None, pkey(target), el, autojunk=False)
    return rewrite(target, pos, sm.get_opcodes(), el)


def fix_fragment(frag: str, ct: ChantText) -> str:
    """A fragment with its letters changed to those of its best-matching epub span (the alignment `locate` uses); epub text beyond either end is not added."""
    pos = key_positions(frag)
    pk = pkey(frag)
    if pos is None or not pk or not ct.key:
        return frag
    sm, _, span = align(pk, ct)
    ops = [
        op
        for op in sm.get_opcodes()
        if not (op[0] == "insert" and op[1] in (0, len(pk)))
    ]
    return rewrite(frag, pos, ops, span)


def fix_text(text: str, ct: ChantText) -> str:
    """A page sentence or plain SBS example with each fragment that is not in the epub fixed (fix_fragment); everything else unchanged."""
    parts = re.split(r"(…|\.\.\.)", text)
    whole = len(parts) == 1
    out: list[str] = []
    for k, p in enumerate(parts):
        k_ = pkey(p)
        check = k % 2 == 0 and k_ and (whole or len(k_) >= MIN_FRAGMENT)
        out.append(fix_fragment(p, ct) if check and k_ not in ct.key else p)
    return "".join(out)


def passes(text: str, ct: ChantText) -> bool:
    return all(pkey(f) in ct.key for f in fragments(text))


def adds_words(diffs: list[tuple[str, str]]) -> bool:
    """True when a difference adds or removes whole words (one side empty, or a different word count)."""
    return any(not a or not b or len(a.split()) != len(b.split()) for a, b in diffs)


MAX_LETTERS = 3  # letters a RULE fix may change in one word; spelling fixes change 1-2 (ṇ/n, kk/k, h/bh)
MARKS = "-'’"


def word_change_reasons(a: str, b: str) -> list[str]:
    """JUDGE reasons for one changed word: more than MAX_LETTERS letters changed (the alignment may have run into other words), or letters added or dropped beside a hyphen or apostrophe (a sandhi change)."""
    ka, kb = pkey(a), pkey(b)
    sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
    n = sum(
        max(i2 - i1, j2 - j1)
        for tag, i1, i2, j1, j2 in sm.get_opcodes()
        if tag != "equal"
    )
    out = ["large change in a word"] if n > MAX_LETTERS else []
    if len(ka) != len(kb):
        pre = len(os.path.commonprefix([a, b]))
        suf = len(os.path.commonprefix([a[pre:][::-1], b[pre:][::-1]]))
        if any(m in a[max(0, pre - 1) : len(a) - suf + 1] for m in MARKS):
            out.append("sandhi: letters added or dropped beside a hyphen or apostrophe")
    return out


def conventions(epub: str, target: str) -> str:
    """Epub text in a target's conventions: `ṃ`, `'` unless the target uses `’`, and a lower-case first letter when the target's is."""
    out = epub.replace("ṁ", "ṃ").replace("Ṁ", "Ṃ")
    if "’" not in target:
        out = out.replace("’", "'")
    first = next((c for c in target if c.isalpha()), "")
    k = next((i for i, c in enumerate(out) if c.isalpha()), None)
    if k is not None and first.islower():
        out = out[:k] + out[k].lower() + out[k + 1 :]
    return out


def db_edit(hid: int, col: str, old: str, new: str) -> dict[str, object]:
    """One `sbs_sync.py set` edit with its command and the output of its dry run."""
    if col.startswith(OFF_LIMITS):
        raise ValueError(f"{col} is off limits")
    arg = f"{col}={new.replace(chr(10), chr(92) + 'n')}"
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        sbs_sync.main(["set", str(hid), arg])
    return {
        "target": "db",
        "id": hid,
        "column": col,
        "old": old,
        "new": new,
        "command": f"{SBS_SET} {hid} {shlex.quote(arg)}",
        "dry_run": buf.getvalue(),
    }


def sentence_lines(lines: list[str], start: int, texts: list[str]) -> list[int] | None:
    """0-based lines holding a sentence's lines `texts` in order, from `start` (bold and blank lines between are skipped); None if one is missing before the next table."""
    out: list[int] = []
    j = start
    for t in texts:
        while j < len(lines) and lines[j].strip() != t:
            if lines[j].startswith("|"):
                return None
            j += 1
        if j == len(lines):
            return None
        out.append(j)
        j += 1
    return out


def table_after(lines: list[str], block: list[int]) -> list[int]:
    """0-based body rows of the table right after a sentence block (blank and bold lines between are skipped)."""
    k = block[-1] + 1 if block else len(lines)
    while k < len(lines) and (
        not lines[k].strip() or lines[k].strip().startswith("**")
    ):
        k += 1
    rows: list[int] = []
    while k < len(lines) and lines[k].startswith("|"):
        rows.append(k)
        k += 1
    return rows[2:]


def page_pali_item(f: Finding, iid: str) -> Item:
    """A PAGE-PALI fix: the epub words on the sentence line(s), on every identical copy of the sentence on the page, and in the identical Pāli cells of their tables."""
    path = Path(str(f.data["path"]))
    lines = path.read_text(encoding="utf-8").splitlines()
    ct = f.data["ct"]
    assert isinstance(ct, ChantText)
    evidence = "; ".join(f"{a or '∅'} → {b or '∅'}" for a, b in f.diffs)
    item = Item(iid, f.kind, "RULE", f.chant, f.where, f.text, f.text, evidence)
    item.untabled = bool(f.data.get("untabled"))
    old = f.text.strip()
    texts = [t.strip() for t in old.split("\n")]
    first = sentence_lines(lines, int(str(f.data["line"])) - 1, texts)
    if first is None or "\n".join(texts) != old:
        item.judge("the sentence lines were not found on the page")
        return item
    if adds_words(f.diffs):
        item.judge("adds or removes words")
    new = fix_text(old, ct)
    item.new = new
    if not passes(new, ct):
        item.judge("the fixed text still differs from the epub")
    if len(new.split()) != len(old.split()) or new.count("\n") != old.count("\n"):
        item.judge("adds or removes words")
        return item
    copies = [first] + [
        c
        for j in range(len(lines))
        if j != first[0] and lines[j].strip() == texts[0]
        for c in [sentence_lines(lines, j, texts)]
        if c
    ]  # the sentence and every identical copy of it on the page
    new_lines: dict[int, str] = {}
    for copy in copies:
        for j, a, b in zip(copy, texts, new.split("\n")):
            if a != b:
                new_lines[j] = lines[j].replace(a, b, 1)
    for a, b in zip(old.split(), new.split()):
        if a == b:
            continue
        for reason in word_change_reasons(a, b):
            item.judge(reason)
        if item.untabled:
            continue  # no table: the fix edits the line only
        if pkey(a)[-2:] != pkey(b)[-2:]:
            item.judge("word ending changes: the table row may not fit")
        ca, cb = re.sub(r"^\W+|\W+$", "", a), re.sub(r"^\W+|\W+$", "", b)
        ka, kb = pkey(ca), pkey(cb)
        hit = False
        for copy in copies:
            for j in table_after(lines, copy):
                parts = new_lines.get(j, lines[j]).split("|")
                if len(parts) < 3:
                    continue
                cell = parts[1].strip()
                kc = pkey(cell)
                if cell.lower() == ca.lower():
                    new_cell = transplant_word(cell, cb)
                elif len(ka) == len(kb) and len(kc) >= 3 and kc in ka:
                    o = ka.find(kc)  # a part of a split compound, letter for letter
                    new_cell = transplant_word(cell, kb[o : o + len(kc)])
                elif kc == kb or (len(kc) >= 3 and kc in kb and kc not in ka):
                    hit = True  # the table already has the epub spelling
                    continue
                else:
                    continue
                hit = True
                if new_cell != cell:
                    parts[1] = parts[1].replace(cell, new_cell, 1)
                    new_lines[j] = "|".join(parts)
        if not hit:
            item.judge(f"no table cell for {ca}")
    item.edits = [
        {
            "target": "page",
            "path": shown(path),
            "line": j + 1,
            "old": lines[j],
            "new": v,
        }
        for j, v in sorted(new_lines.items())
    ]
    if not item.edits and not item.reasons:
        item.judge("no edit could be made")
    return item


def sbs_pali_item(f: Finding, iid: str, con: sqlite3.Connection) -> Item:
    """An SBS-PALI fix: one `set` per row; each changed word is replaced with `tag_replace`, so `<b>` stays on the same letters."""
    ids = [int(str(x)) for x in listed(f.data["ids"])]
    col = str(f.data["column"])
    ct = f.data["ct"]
    assert isinstance(ct, ChantText)
    evidence = "; ".join(f"{a or '∅'} → {b or '∅'}" for a, b in f.diffs)
    item = Item(iid, f.kind, "RULE", f.chant, f.where, f.text, f.text, evidence)
    if adds_words(f.diffs):
        item.judge("adds or removes words")
    old = BOLD.sub("", f.text)
    new = fix_text(old, ct)
    item.new = new
    if not passes(new, ct):
        item.judge("the fixed text still differs from the epub")
    if len(new.split()) != len(old.split()):
        item.judge("adds or removes words")
        return item
    changed = [(a, b) for a, b in zip(old.split(), new.split()) if a != b]
    for a, b in changed:
        for reason in word_change_reasons(a, b):
            item.judge(reason)
    for hid in ids:
        val = str(
            con.execute(f"select {col} from sbs where id = ?", (hid,)).fetchone()[0]
        )
        v = val
        for a, b in dict.fromkeys(changed):
            if BOLD.sub("", v).count(a) != changed.count((a, b)):
                item.judge(f"{a} also occurs elsewhere in the example")
                break
            v, _, conflict = sbs_sync.tag_replace(v, a, b)
            if conflict:
                item.judge("the change crosses a <b> boundary")
                break
        else:
            if BOLD.sub("", v) != new:
                item.judge("the value could not be rebuilt with its tags")
            elif v != val:
                item.edits.append(db_edit(hid, col, val, v))
                if hid == ids[0]:
                    item.new = v
    if not item.edits and not item.reasons:
        item.judge("no edit could be made")
    return item


def wrong_chant_item(f: Finding, iid: str) -> Item:
    item = Item(iid, f.kind, "JUDGE", f.chant, f.where, f.text, "", f.note)
    item.reasons.append(f.note)
    return item


def name_item(
    f: Finding, iid: str, con: sqlite3.Connection, rows: dict[int, dict[str, str]]
) -> Item:
    """A NAME fix: the index cell plus `set` of the chant column on every DB row holding the old name (N = 1, 2), or the page title line."""
    old, cand = f.diffs[0]
    new = conventions(cand, old)
    item = Item(
        iid, f.kind, "RULE", f.chant, f.where, old, new, f"epub: {cand}", reasons=[]
    )
    if f.data["target"] == "index":
        col = str(f.data["column"])
        item.edits.append(
            {"target": "index", "row": f.chant, "column": col, "old": old, "new": new}
        )
        for n in ("1", "2"):
            if col == "pali_chant":
                dbcol = f"sbs_chant_pali_{n}"
                sql, params = f"select id from sbs where {dbcol} = ?", (old,)
            else:
                dbcol = f"sbs_chant_eng_{n}"
                sql = f"select id from sbs where {dbcol} = ? and sbs_chant_pali_{n} = ?"
                params = (old, rows[f.chant]["pali_chant"])
            for (hid,) in con.execute(sql + " order by id", params):
                item.edits.append(db_edit(hid, dbcol, old, new))
        item.evidence += f"; {len(item.edits) - 1} DB rows"
        return item
    path = Path(str(f.data["path"]))
    line = int(str(f.data["line"]))
    text = path.read_text(encoding="utf-8").splitlines()[line - 1]
    if len(old.split()) != len(new.split()):
        item.judge("adds or removes words")
    if text.count(old) != 1:
        item.judge("old title not found once on its line")
    else:
        item.edits.append(
            {
                "target": "page",
                "path": shown(path),
                "line": line,
                "old": text,
                "new": text.replace(old, new),
            }
        )
    return item


def site_link(label: str, corpus: Corpus) -> tuple[str, str | None]:
    """(page label, s.dhamma.gift URL or None) for one epub citation; a bare Snp / Thag / Pv number is a PTS verse and becomes its sutta (`Snp 949` -> `Snp 4.15`)."""
    toks = cite_tokens(label)
    m = SPLIT.match(toks[0]) if len(toks) == 1 else None
    if not m or not m.group(2):
        return label, None
    book = BOOK_ALIASES.get(m.group(1), m.group(1))
    nums = m.group(2)
    low = book.lower()
    if book in SEQ_BOOKS:
        folder = SEQ_BOOKS[book]
        stem = folder.split("/")[-1] + nums
        if nums.isdigit():
            p = corpus.verse_file(folder, int(nums))
            if not p:
                return label, None
            stem = p.name.split("_")[0]
            label = f"{label.split()[0]} {re.sub(r'^[a-z]+', '', stem)}"
        return label, f"{SITE}/{folder}/index.html#{stem}"
    if book in ("SN", "AN") and "." in nums:
        return label, f"{SITE}/{low}/{low}{nums.split('.')[0]}/index.html#{low}{nums}"
    if book == "MN" and nums.isdigit():
        return label, f"{SITE}/mn/mn{nums}/index.html"
    if book == "DN":
        n, _, rest = nums.partition(".")
        return label, f"{SITE}/dn/dn{n}/index.html" + (f"#{nums}" if rest else "")
    if book in ("DHP", "KP") and nums.isdigit():
        return label, f"{SITE}/kn/{low}/index.html#{low}{nums}"
    return label, None


def page_cite_item(f: Finding, iid: str, corpus: Corpus) -> Item | str:
    """A PAGE-CITE fix by the corpus verdict: only the `[label](url)` markup changes; `same-sutta` and `epub-error` keep the page (no item)."""
    verdict = str(f.data["verdict"])
    if verdict in ("same-sutta", "epub-error"):
        return f"PAGE-CITE {verdict}"
    labels = [str(x) for x in listed(f.data["epub"])]
    item = Item(
        iid, f.kind, "RULE", f.chant, f.where, f.text, " / ".join(labels), f.note
    )
    if verdict == "judge":
        item.judge("corpus: neither citation found, or the text is outside sutta/")
    path = Path(str(f.data["path"]))
    line = int(str(f.data["line"]))
    text = path.read_text(encoding="utf-8").splitlines()[line - 1]
    links = list(LINK.finditer(text))
    if len(labels) != 1 or len(epub_cite_tokens(labels)) != 1:
        item.judge("the epub gives several citations")
        return item
    label, url = site_link(labels[0], corpus)
    item.new = label
    if url is None:
        item.judge("no s.dhamma.gift link for the epub citation")
    if len(links) != 1:
        item.judge("the page line has several links")
        return item
    if not links[0].group(2).startswith(SITE):
        item.judge("the page link is not s.dhamma.gift")
    if not PURE_LABEL.match(links[0].group(1).strip()):
        item.judge("the page label has other words")
    if url:
        new_text = text.replace(links[0].group(0), f"[{label}]({url})", 1)
        item.edits.append(
            {
                "target": "page",
                "path": shown(path),
                "line": line,
                "old": text,
                "new": new_text,
            }
        )
    return item


def sbs_form(token: str, label: str, corpus: Corpus, verse: bool) -> str | None:
    """A citation token in SBS form (`DN22`, `KHP7`, `TH251`, `SNP16`, `Trad`); `verse`: a bare Snp / Thag / Pv number is a PTS verse (the epub's), not a sutta number."""
    m = SPLIT.match(token)
    if not m or not m.group(2):
        book = BOOK_ALIASES.get(token, token)
        return SBS_BOOK.get(book, label.strip())  # a tradition or commentary label
    book = BOOK_ALIASES.get(m.group(1), m.group(1))
    nums = m.group(2)
    if book in SEQ_BOOKS:
        folder = SEQ_BOOKS[book]
        if nums.isdigit() and not verse:
            return f"{SBS_BOOK.get(book, book)}{nums}"
        if nums.isdigit():
            p = corpus.verse_file(folder, int(nums))
        else:
            stem = folder.split("/")[-1] + nums
            p = next(
                (
                    x.path
                    for x in corpus.book(folder)
                    if x.path.name.split("_")[0] == stem
                ),
                None,
            )
        paths = [x.path for x in corpus.book(folder)]
        if not p or p not in paths:
            return None
        return f"{SBS_BOOK.get(book, book)}{paths.index(p) + 1}"
    return f"{SBS_BOOK.get(book, book)}{nums}"


def page_match(sentences: list[PageSentence], example: str) -> PageSentence | None:
    """The first cited page sentence that holds the example's (first fragment's) letters, or is held by them."""
    frags = fragments(BOLD.sub("", example))
    if not frags:
        return None
    k = pkey(frags[0])
    for ps in sentences:
        sk = pkey(ps.sentence)
        if ps.label and (k in sk or (len(sk) >= MIN_FRAGMENT and sk in k)):
            return ps
    return None


def sbs_cite_item(
    f: Finding,
    iid: str,
    con: sqlite3.Connection,
    corpus: Corpus,
    sentences: list[PageSentence],
) -> Item | str:
    """An SBS-CITE fix. Same sutta as the epub: kept. Page = epub: SBS takes the epub's. Page ≠ epub: the corpus verdict of the page decides. No cited page sentence: the corpus verdict of the SBS citation decides."""
    ours = cite_tokens(f.text)
    labels = [str(x) for x in listed(f.data["epub"])]
    etoks = epub_cite_tokens(labels)
    epub_files = {p for t in etoks for p in corpus.files(t)}
    if any(p in epub_files for t in ours for p in corpus.files(t)):
        return "SBS-CITE same-sutta"
    example = str(f.data["example"])
    ps = page_match(sentences, example)
    take, why = "epub", ""
    if ps:
        ptoks = cite_tokens(ps.label)
        if not cite_unmatched(ptoks, etoks):
            why = f"page {ps.label} agrees with the epub"
        else:
            verdict, _ = corpus.verdict(ps.sentence, ptoks, etoks)
            why = f"page {ps.label}: {verdict}"
            if verdict in ("epub-error", "same-sutta"):
                if not cite_unmatched(ours, ptoks):
                    return f"SBS-CITE agrees with the page ({verdict})"
                take = "page"
            elif verdict == "judge":
                take = "judge"
    else:
        verdict, _ = corpus.verdict(example, ours, etoks)
        why = f"no cited page sentence; SBS {verdict}"
        if verdict in ("epub-error", "same-sutta"):
            return f"SBS-CITE kept, no page sentence ({verdict})"
        if verdict == "judge":
            take = "judge"
    item = Item(iid, f.kind, "RULE", f.chant, f.where, f.text, " / ".join(labels), why)
    if take == "judge":
        item.judge("corpus: neither citation found, or the text is outside sutta/")
    if take == "page" and ps:
        toks, src, verse = cite_tokens(ps.label), ps.label, False
    else:
        toks, src, verse = etoks, labels[0] if len(labels) == 1 else "", True
    if len(toks) != 1:
        item.judge("SBS holds one citation; the source gives several")
        return item
    new = sbs_form(toks[0], src, corpus, verse)
    if new is None:
        item.judge("no SBS form for the citation")
        return item
    item.new = new
    col = str(f.data["column"])
    for hid in listed(f.data["ids"]):
        val = str(
            con.execute(
                f"select {col} from sbs where id = ?", (int(str(hid)),)
            ).fetchone()[0]
        )
        item.edits.append(db_edit(int(str(hid)), col, val, new))
    return item


def mark_collisions(items: list[Item]) -> None:
    """Items that edit the same line, cell or DB field become JUDGE (the second edit would fail its old-value check)."""
    owner: dict[tuple[object, ...], Item] = {}
    for it in items:
        for e in it.edits:
            key = tuple(
                e.get(k) for k in ("target", "path", "line", "id", "column", "row")
            )
            other = owner.setdefault(key, it)
            if other is not it:
                it.judge(f"same target as {other.id}")
                other.judge(f"same target as {it.id}")


def stable_ids(items: list[Item], path: Path) -> None:
    """Give each item the id it had in the proposals JSON at `path` (same kind, chant, location and old value); new items take ids after the old maximum, so ids of vanished items are never reused."""
    old: dict[tuple[str, int, str, str], list[str]] = {}
    top = 0
    if path.exists():
        for o in json.loads(path.read_text(encoding="utf-8"))["items"]:
            key = (o["kind"], o["chant"], o["location"], o["old"])
            old.setdefault(key, []).append(o["id"])
            top = max(top, int(o["id"][1:]))
    for it in items:
        ids = old.get((it.kind, it.chant, it.location, it.old))
        if ids:
            it.id = ids.pop(0)
        else:
            top += 1
            it.id = f"E{top:04d}"


def build_proposals(
    findings: list[Finding],
    con: sqlite3.Connection,
    corpus: Corpus,
    index: list[dict[str, str]],
    per_dir: Path,
    previous: Path | None = None,
) -> tuple[list[Item], Counter[str]]:
    """Proposal items for the findings, and the count of findings kept without an item, by reason. With `previous` (an earlier proposals JSON) ids stay stable."""
    rows = {int(r["index"]): r for r in index}
    sentences: dict[int, list[PageSentence]] = {}
    for page in sorted(per_dir.glob("*.md")):
        chants = page_chants(index, page)
        if chants:
            ps = page_sentences(page)
            for c in chants:
                sentences[int(c["index"])] = ps
    items: list[Item] = []
    kept: Counter[str] = Counter()
    for f in findings:
        iid = f"E{len(items) + 1:04d}"
        got: Item | str
        if f.kind == "PAGE-PALI":
            got = page_pali_item(f, iid)
        elif f.kind == "SBS-PALI":
            got = sbs_pali_item(f, iid, con)
        elif f.kind == "WRONG-CHANT":
            got = wrong_chant_item(f, iid)
        elif f.kind == "NAME":
            got = name_item(f, iid, con, rows)
        elif f.kind == "PAGE-CITE":
            got = page_cite_item(f, iid, corpus)
        else:
            got = sbs_cite_item(f, iid, con, corpus, sentences.get(f.chant, []))
        if isinstance(got, str):
            kept[got] += 1
        else:
            items.append(got)
    if previous:
        stable_ids(items, previous)
    mark_collisions(items)
    return items, kept


# ---------------------------------------------------------------- audit cross-check (task 2.3)

AUDIT = ROOT / "kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md"
PAGE_HEAD = re.compile(r"^`((?:per-|post-)[^`]+\.md)`")
ROW_ID = re.compile(r"^\d+[a-z]?-\d+[a-z]?$")
LOCATION = re.compile(r"^((?:per-|post-)[^:|]+\.md):(\d+)$")
ROW_CITE = re.compile(r"\b([A-Za-z]+)\.?\s?(\d+(?:\.\d+)*)")
CITE_BOOKS = set(CORPUS_BOOKS) | set(BOOK_ALIASES) | {"VIBH", "DHS", "KN"}
NEAR = 0.75  # letter similarity at which an audit word is another reading of ours


@dataclass
class AuditRow:
    id: str  # the row's ID, or `L<audit line>` for a Fresh-look row (no ID column)
    file: str  # page file name
    line: int  # page line
    text: str  # the whole row
    audit_line: int


def audit_rows(path: Path) -> list[AuditRow]:
    """Rows of the sbs-per audit that point at a page line: chant-table rows (`ID | Line | …`, page from the `` `per-NN-….md` `` line under the chant heading) and Fresh-look rows (`| per-NN-….md:line | …`)."""
    out: list[AuditRow] = []
    page = ""
    for n, ln in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if ln.startswith("## "):
            page = ""
        m = PAGE_HEAD.match(ln.strip())
        if m:
            page = m.group(1)
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip())[1:-1]]
        if page and len(cells) >= 6 and ROW_ID.match(cells[0]) and cells[1].isdigit():
            out.append(AuditRow(cells[0], page, int(cells[1]), ln, n))
        elif cells and (m := LOCATION.match(cells[0])):
            out.append(AuditRow(f"L{n}", m.group(1), int(m.group(2)), ln, n))
    return out


def row_cites(text: str) -> list[str]:
    """Citation tokens written anywhere in an audit row (`Th 4.10` -> TH4.10), for known books only."""
    return [
        f"{b.upper()}{n}" for b, n in ROW_CITE.findall(text) if b.upper() in CITE_BOOKS
    ]


def cite_agree(a: str, b: str, corpus: Corpus) -> bool:
    return tokens_agree(a, b) or bool(set(corpus.files(a)) & set(corpus.files(b)))


def audit_tag(
    item: Item, edit: dict[str, object], row: AuditRow, corpus: Corpus
) -> tuple[str, list[tuple[str, str]]] | None:
    """(tag, changed pairs) for an audit row on a line we edit: `closes-audit` (it proposes the epub's reading), `conflicts-audit` (another reading of the text we change), `requote-audit` (it quotes text we change but its change is elsewhere); None if it does not touch our change."""
    old, new = str(edit["old"]), str(edit["new"])
    ow, nw = old.split(), new.split()
    pairs = (
        [(a, b) for a, b in zip(ow, nw) if a != b]
        if len(ow) == len(nw)
        else [(old, new)]
    )
    if item.kind == "PAGE-CITE":
        link = LINK.search(old)
        if not link or link.group(1).lower() not in row.text.lower():
            return None
        ours, theirs = cite_tokens(item.new), row_cites(row.text)
        if any(cite_agree(t, n, corpus) for t in theirs for n in ours):
            return "closes-audit", pairs
        olds = cite_tokens(link.group(1))
        others = [t for t in theirs if not any(cite_agree(t, o, corpus) for o in olds)]
        return ("conflicts-audit" if others else "requote-audit"), pairs

    def key(t: str) -> str:
        """Pāli words by letters; a title by its exact word (case and hyphens count)."""
        return re.sub(r"^\W+|\W+$", "", t) if item.kind == "NAME" else pkey(t)

    keys = {key(t) for t in re.split(r"[\s`|\\]+", row.text) if key(t)}
    tag = None
    for a, b in pairs:
        ka, kb = key(a), key(b)
        if ka not in keys:
            continue
        if kb in keys:
            return "closes-audit", pairs
        near = [
            k
            for k in keys
            if k not in (ka, kb)
            and difflib.SequenceMatcher(None, ka, k, autojunk=False).ratio() >= NEAR
        ]
        tag = "conflicts-audit" if near else (tag or "requote-audit")
    return (tag, pairs) if tag else None


def cross_check(
    items: list[Item], rows: list[AuditRow], corpus: Corpus
) -> Counter[str]:
    """Tag each page edit's open audit rows (same file and line); a `conflicts-audit` makes the item JUDGE. Returns the count per tag."""
    by_loc: dict[tuple[str, int], list[AuditRow]] = {}
    for r in rows:
        by_loc.setdefault((r.file, r.line), []).append(r)
    counts: Counter[str] = Counter()
    for item in items:
        for e in item.edits:
            if e["target"] != "page":
                continue
            for row in by_loc.get((Path(str(e["path"])).name, int(str(e["line"]))), []):
                got = audit_tag(item, e, row, corpus)
                if not got:
                    continue
                tag, pairs = got
                item.audit.append(
                    {
                        "tag": tag,
                        "id": row.id,
                        "audit_line": row.audit_line,
                        "row": row.text,
                        "pairs": pairs,
                    }
                )
                counts[tag] += 1
                if tag == "conflicts-audit":
                    item.judge(f"conflicts with audit row {row.id}")
    return counts


def render_md(data: dict[str, Any]) -> str:
    """The proposals JSON as Markdown: counts, every JUDGE item in full, RULE items one line each by kind."""
    items: list[dict[str, Any]] = data["items"]
    out = [
        "# epub alignment proposals",
        "",
        "| Kind | RULE | JUDGE |",
        "| --- | --- | --- |",
    ]
    for kind in KIND_NAMES:
        r = sum(i["kind"] == kind and i["class"] == "RULE" for i in items)
        j = sum(i["kind"] == kind and i["class"] == "JUDGE" for i in items)
        out.append(f"| {kind} | {r} | {j} |")
    out += ["", "Findings kept without an item:", ""]
    out += [f"- {k}: {v}" for k, v in data["kept"].items()]

    def one(s: object) -> str:
        return str(s).replace("\n", " / ")

    out += ["", "## JUDGE items", ""]
    for i in items:
        if i["class"] != "JUDGE":
            continue
        out += [
            f"### {i['id']} · {i['kind']} · chant {i['chant']} · {i['location']}",
            "",
            f"- reasons: {'; '.join(i['reasons'])}",
            f"- old: `{one(i['old'])}`",
            f"- new: `{one(i['new'])}`",
            f"- evidence: {one(i['evidence'])}",
            f"- edits: {len(i['edits'])}",
        ]
        out += [f"- {a['tag']}: {a['id']}" for a in i.get("audit", [])]
        for key in ("recommendation", "reason", "verdict"):
            if key in i:
                out.append(f"- {key}: {one(i[key])}")
        if i.get("manual"):
            out.append("- manual: yes")
        for e in i.get("rec_edits", []):
            where = (
                f"{e['path']}:{e['line']}"
                if e["target"] == "page"
                else f"{e['id']} {e['column']}"
            )
            out.append(
                f"- recommended edit: {where}: `{one(e['old'])}` → `{one(e['new'])}`"
            )
        out.append("")
    out += ["## RULE items", ""]
    for kind in KIND_NAMES:
        rule = [i for i in items if i["kind"] == kind and i["class"] == "RULE"]
        if not rule:
            continue
        out += [f"### {kind} ({len(rule)})", ""]
        for i in rule:
            change = (
                one(i["evidence"])
                if "PALI" in kind
                else f"`{one(i['old'])}` → `{one(i['new'])}`"
            )
            tags = "".join(f" · {a['tag']} {a['id']}" for a in i.get("audit", []))
            out.append(
                f"- {i['id']} · chant {i['chant']} · {i['location']} · {change} · {len(i['edits'])} edits{tags}"
            )
        out.append("")
    return "\n".join(out)


def write_proposals(items: list[Item], kept: Counter[str], path: Path) -> None:
    """The proposals JSON (source of truth between gather and apply) and its rendered `.md` beside it."""
    data: dict[str, Any] = {
        "kept": dict(sorted(kept.items())),
        "items": [i.as_json() for i in items],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    path.with_suffix(".md").write_text(render_md(data), encoding="utf-8")


# ---------------------------------------------------------------- CLI

KIND_NAMES = ["PAGE-PALI", "SBS-PALI", "WRONG-CHANT", "NAME", "PAGE-CITE", "SBS-CITE"]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--epub", type=Path, default=ROOT / EPUB)
    ap.add_argument("--second-epub", type=Path, default=ROOT / SECOND_EPUB)
    ap.add_argument("--index", type=Path, default=INDEX)
    ap.add_argument("--per-dir", type=Path, default=PER_DIR)
    ap.add_argument("--corpus", type=Path, default=CORPUS)
    ap.add_argument("--only", nargs="+", choices=KIND_NAMES, default=KIND_NAMES)
    ap.add_argument(
        "--proposals", type=Path, help="write proposals JSON here, and a .md beside it"
    )
    ap.add_argument(
        "--audit", type=Path, default=AUDIT, help="sbs-per audit to cross-check"
    )
    a = ap.parse_args(argv)
    index = load_index(a.index)
    epub = read_epub(a.epub)
    epub.update(read_second(a.second_epub, [st for v in SECOND.values() for st in v]))
    files = chant_files(index, epub)
    texts = {n: chant_text(epub, stems) for n, stems in files.items()}
    con = sbs_sync.connect(write=False)
    findings = check_pali(texts, index, a.per_dir, con)
    findings += check_names(index, epub, files, a.per_dir)
    findings += check_cites(Passages(epub, files), index, a.per_dir, con)
    findings = [f for f in findings if f.kind in a.only]
    corpus = Corpus(a.corpus)
    for f in findings:
        epub_labels = f.data.get("epub")
        if f.kind == "PAGE-CITE" and isinstance(epub_labels, list):
            # page ≠ epub: the corpus decides
            verdict, scores = corpus.verdict(
                str(f.data["sentence"]),
                cite_tokens(f.text),
                epub_cite_tokens([str(x) for x in epub_labels]),
            )
            f.data["verdict"] = verdict
            f.data["scores"] = scores
            f.note = (
                verdict
                + " "
                + ", ".join(
                    f"{t} {'—' if s is None else f'{s:.2f}'}" for t, s in scores.items()
                )
            )
    for f in findings:
        pr.white(escape(str(f)))
    for kind in KIND_NAMES:
        if kind in a.only:
            pr.green(f"{kind}: {sum(f.kind == kind for f in findings)}")
    if a.proposals:
        items, kept = build_proposals(
            findings, con, corpus, index, a.per_dir, a.proposals
        )
        tags = cross_check(items, audit_rows(a.audit), corpus)
        write_proposals(items, kept, a.proposals)
        for tag, n in sorted(tags.items()):
            pr.green(f"audit {tag}: {n}")
        for kind in KIND_NAMES:
            for cls in ("RULE", "JUDGE"):
                n = sum(i.kind == kind and i.cls == cls for i in items)
                if n:
                    pr.green(f"proposals {kind} {cls}: {n}")
        for reason, n in sorted(kept.items()):
            pr.green(f"kept, no item: {reason}: {n}")
        pr.green(f"wrote {a.proposals} and {a.proposals.with_suffix('.md')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
