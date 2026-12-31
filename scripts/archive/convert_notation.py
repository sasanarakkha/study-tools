"""One-off: convert the old notation (`\\#`, `\\>`, `- word`, `ins`, `3.sg`, `lit:`, curly quotes, `Pāli` headers) of the pali-class pages and the Pātimokkha TSV."""

import argparse
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path

from tools.printer import printer as pr

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs/6-pali-class"
GENERATED = DOCS / "bhikkhu-patimokkha"
TSV = ROOT / "data/patimokkha_word_by_word.tsv"
TSV_PALI = 1  # column index of `pali`

# ---------------------------------------------------------------- plain text changes

ORDINALS = {"1": "1st", "2": "2nd", "3": "3rd"}
CASES = "nom|acc|instr|dat|abl|gen|loc|voc"
PERSON = re.compile(rf"\b([123])\.(?=(?:(?:{CASES})\.)?(?:sg|pl)\b|(?:{CASES})\b)")
CURLY = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"'})


def convert_text(text: str) -> str:
    """Every change that does not depend on the neighbouring rows."""
    text = text.translate(CURLY)
    text = re.sub(r"\bins\b", "instr", text)
    text = re.sub(r"\b3\.spl\b", "3.pl", text)
    text = re.sub(r"\b3\.s\b", "3.sg", text)
    text = PERSON.sub(lambda m: ORDINALS[m.group(1)] + ".", text)
    return re.sub(r"\blit\.?:", "lit.", text)


# ---------------------------------------------------------------- part rows

MARKED = re.compile(r"^(\*\*)?((?:\\#)+|(?:\\>)+)(.*)$")
TSV_MARKED = re.compile(r"^()((?:- )+) *(.*)$")
# What may follow the word in its cell: a note or a footnote ref.
NOTE = re.compile(r" (?=[\[(>+\\])|(?=\[\^)|(?=\([^)]*\)$)| (?=\d+$)")
TRAILING = re.compile(r"[^\s-]-$")
PUNCTUATION = re.compile(r"[.,;:!?…\"“”]+$")


@dataclass
class Row:
    """One word row; `line` is its 0-based line, `cell` its word cell."""

    line: int
    cell: str
    empty: bool = False  # no analysis: the row of a whole word, its parts follow
    depth: int = 0  # 0 = no mark
    dash: bool = False  # marked only by a hyphen after the word (`sammā-`)
    new: str = ""


@dataclass
class Report:
    kinds: Counter[str] = field(default_factory=Counter)
    doubtful: list[str] = field(default_factory=list)
    big: list[str] = field(default_factory=list)
    single: list[str] = field(default_factory=list)
    open_lists: list[str] = field(default_factory=list)
    samples: list[tuple[str, str, str]] = field(default_factory=list)


def split_word(cell: str) -> tuple[str, str, str, str]:
    """(opening bold, word, closing bold, note) of a cell without its part mark."""
    lead = "**" if cell.startswith("**") else ""
    rest = cell[len(lead) :]
    m = NOTE.search(rest, 1)
    word, note = (rest[: m.start()], rest[m.start() :]) if m else (rest, "")
    trail = "**" if word.endswith("**") else ""
    return lead, word[: len(word) - len(trail)], trail, note


def bare_word(cell: str) -> str:
    return split_word(re.sub(r"^(\\[#>]|- )+", "", cell))[1]


def read_mark(row: Row, marked: re.Pattern[str]) -> None:
    """Set the depth of a row from its old mark."""
    m = marked.match(row.cell)
    if m:
        row.depth = len(m.group(2)) // 2
    elif TRAILING.search(split_word(row.cell)[1]):
        row.depth, row.dash = 1, True


def convert_word(
    cell: str, depth: int, left: bool, right: bool, marked: re.Pattern[str] = MARKED
) -> str | None:
    """The word cell with hyphens for its old mark; None if it cannot be read."""
    out: list[str] = []
    for i, segment in enumerate(cell.split(" / ")):
        m = marked.match(segment)
        if i and not m:
            out.append(segment)
            continue
        lead, word, trail, note = split_word(
            (m.group(1) or "") + m.group(3) if m else segment
        )
        word = word.removesuffix("-")
        stop = PUNCTUATION.search(word) if right else None
        if not word or "**" in word or "\\" in word or (stop and not lead):
            return None
        hyphens = "-" * depth
        out.append(
            f"{lead}{hyphens if left else ''}{word}{hyphens if right else ''}{trail}{note}"
        )
    return " / ".join(out)


def group_parts(rows: list[Row]) -> list[list[Row]]:
    """Set the depth of the unmarked last parts and of parts below an `x-` part; return the groups of sibling rows."""
    done: list[list[Row]] = []
    open_: dict[int, list[Row]] = {}

    def close(above: int) -> None:
        for depth in sorted((d for d in open_ if d > above), reverse=True):
            done.append(open_.pop(depth))

    dash_open = False  # an `x-` group waits for its last part
    under_dash = False  # the rows just before belong to an `x-` group
    for i, row in enumerate(rows):
        if row.new:
            close(0)
            dash_open = under_dash = False
            continue
        following = rows[i + 1] if i + 1 < len(rows) else None
        whole = row.empty and following is not None and following.depth > 0
        if row.depth and not row.dash:
            if under_dash:
                row.depth += 1
        elif row.dash:
            if not dash_open:
                close(0)
            dash_open = under_dash = True
        elif dash_open and not whole:
            row.depth, row.dash = 1, True
            dash_open = False
        else:
            close(0)
            dash_open = under_dash = False
            continue
        close(row.depth)
        open_.setdefault(row.depth, []).append(row)
        if row.dash and not dash_open:
            done.append(open_.pop(row.depth))
    close(0)
    return done


def plain(text: str) -> str:
    """Letters only, without diacritics, for a rough comparison of sounds."""
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if c.isascii() and c.isalpha())


def parts_in_text(words: list[str], tokens: Iterable[str]) -> tuple[int, float]:
    """How many of `words`, from the first on, form a word of the text, and how like it they are (0 to 1)."""
    known = {t for t in map(plain, tokens) if t}
    best = (0, 0.0)
    for count in range(2, len(words) + 1):
        joined = "".join(map(plain, words[:count]))
        for token in known:
            if token[:1] != joined[:1]:
                continue
            like = SequenceMatcher(None, joined, token, autojunk=False).ratio()
            if like > best[1]:
                best = (count, like)
    return best


def fits(parent: str, parts: list[str]) -> bool:
    """True when the parts together are about as long as the whole word; a sub-part marked too high makes them longer."""
    whole = len(plain(parent))
    return 0.7 * whole <= sum(len(plain(p)) for p in parts) <= 1.3 * whole + 2


# Groups that the rules cannot read, settled by hand: file stem -> old cells => new cells.
SETTLED = {
    "apc-key-to-exercises-30-39": [
        "vassa- | satañ- | ce- | eva- | paṇṇāsañ- | ca => vassa- | -satañ- | -ce- | -eva | paṇṇāsañ- | -ca",
        "vassa- | satañ- | ce- | eva- | saṭṭhi => vassa- | -satañ- | -ce- | -eva | saṭṭhi",
    ],
    "apc-key-to-exercises-40-50": [
        "ahaṃ- | api- | etaṃ => ahaṃ- | -api | etaṃ",
        "evaṃ- | me => evaṃ | me",
    ],
    "per-01-dedication-of-offerings": [
        "sucira- / (or) / suciraṃ | parinibbuto- | api => sucira- / (or) / suciraṃ | -parinibbuto- | -api",
        "pacchimā- | janatā- | anukampa- | mānasā => pacchimā- | -janatā- | -anukampa- | -mānasā",
    ],
    "per-06-salutation-to-the-triple-gem": [
        "saṃvega- | parikittana- | pāṭhaṃ | ca => saṃvega- | -parikittana- | -pāṭhaṃ- | -ca",
        "yo- | accanta- | suddha- | vara\\>bara | ñāṇa- | locano => yo- | -accanta- | -suddha- | -vara\\>bara- | -ñāṇa- | -locano",
        "evaṃ- | ekanta- | abhipūjaneyyakaṃ => -evaṃ- | -ekanta- | -abhipūjaneyyakaṃ",
        "soka- | parideva- | dukkha- | domanassa- | upāyāsā | pi => soka- | -parideva- | -dukkha- | -domanassa- | -upāyāsā- | -pi",
        "otiṇṇā- | amha- | jātiyā => otiṇṇā- | -amha | jātiyā",
    ],
    "per-17-a-single-excellent-night": [
        "yad | atītaṃ- | pahīnaṃ | taṃ => yad- | -atītaṃ- | -pahīnaṃ- | -taṃ",
    ],
    "per-21-the-seven-factors-of-awakening": [
        f"{word}- | api | ahaṃ => {word}- | -api- | -ahaṃ"
        for word in "dassanam savanam upasaṅkamanam payirupāsanam anussatim anupabbajjam".split()
    ],
    "per-38-recollection-of-impermanence": [
        "uppāda- | vaya- | dhammino => uppāda- | -vaya- | -dhammino",
    ],
    "per-40-anatta-lakkhana-sutta": [
        "evaṃ- | me => evaṃ | me",
        "pana- | aniccaṃ => pana- | -aniccaṃ",
        "mama, | eso- | ahaṃ | asmi, => mama, | eso- | -ahaṃ- | -asmi,",
        "na- | eso- | ahaṃ | asmi, => na- | -eso- | -ahaṃ- | -asmi,",
    ],
    "per-41-aditta-pariyaya-sutta": ["evaṃ- | me => evaṃ | me"],
    "per-45-culla-mangala-cakka-vala": [
        "saṅgha- | ratanaṃ => saṅgha- | -ratanaṃ",
        "sukha- | hotu => sukha- | hotu",
    ],
    "per-54-ratana-sutta": [
        "buddha- | seṭṭho => buddha- | -seṭṭho",
        "saha- | eva | assa => saha- | -eva- | -assa",
        "yathā- | ayaṃ- | padīpo => yathā- | -ayaṃ | padīpo",
    ],
    "per-55-karaniya-metta-sutta": ["attha- | kusalena => attha- | -kusalena"],
    "per-62-jaya-mangala-attha-gatha": [
        "akkhama- | thaddha- | yakkhaṃ => akkhama- | -thaddha- | -yakkhaṃ",
        "ukkhitta- | khaggam- | atihattha- | sudāruṇan' | taṃ => ukkhitta- | -khaggam- | -atihattha- | -sudāruṇan'- | -taṃ",
        "abhisaṅkhata- | mano => abhisaṅkhata- | -mano",
        "aneka- | vividhāni => aneka- | -vividhāni",
    ],
    "per-65-dhamma-sangani-matika": [
        "avitakka- | vicāra- | mattā => avitakka- | -vicāra- | -mattā",
    ],
    "per-73-sharing-of-merits-with-the-devas": [
        "sabba- | sampatti | siddhiyā => sabba- | -sampatti- | -siddhiyā",
    ],
    "post-patimokkha": [
        "\\>saccakiriyā | \\>\\>sacca | \\>\\>kiriyā | gāthāyo => saccakiriyā- | sacca-- | --kiriyā | -gāthāyo",
    ],
    "pubbakicca-analysis": ["chand'ārahānaṃ | \\#ca => chand'ārahānaṃ- | -ca"],
    "maggasamyutta-samyutta-sn-45": ["\\#āvattati => -āvattati"],
    "satipatthana-samyutta-sn-47": ["\\#(na+)marituṃ => (na+)marituṃ-"],
    "22-26": [
        "chandarāgavinayo | \\#chandarāgassa | \\#chandassa (ca) | \\#rāgassa => chandarāgavinayo | chandarāgassa- | chandassa-- (ca) | --rāgassa",
    ],
    "22-71": [
        "\\#ahaṅkāra (ca) | \\#ahaṃ+viya | \\#kāra | \\#mamaṅkāra (ca) | \\#mamaṃ | \\#kāra | \\#mānānusayā (ca) | \\#mānassa | \\#anusayā"
        " => ahaṅkāra- (ca) | ahaṃ+viya-- | --kāra | -mamaṅkāra- (ca) | mamaṃ-- | --kāra | -mānānusayā (ca) | mānassa-- | --anusayā",
    ],
    "56-13": [
        "\\#asesa | \\#virāganirodho | \\#virāga (ca) | \\#nirodho (ca) => asesa- | -virāganirodho | virāga-- (ca) | --nirodho (ca)",
    ],
    "56-28": [
        "\\#sa | \\#samaṇabrāhmaṇa+iyā | \\#samaṇā (ca) | \\#brāhmaṇā (ca) => sa- | -samaṇabrāhmaṇa+iyā | samaṇā-- (ca) | --brāhmaṇā (ca)",
        "\\#sa | \\#devamanussā+āya | \\#devā (ca) | \\#manussā (ca) => sa- | -devamanussā+āya | devā-- (ca) | --manussā (ca)",
    ],
    "56-42": [
        f"\\#sokāya (ca) | \\#paridevāya (ca) | \\#dukkhāya (ca) | \\#domanassāya (ca) | \\#upāyāsāya (ca) | \\#{last}"
        f" => sokāya- (ca) | -paridevāya- (ca) | -dukkhāya- (ca) | -domanassāya- (ca) | -upāyāsāya- (ca) | -{last}"
        for last in ("saṃvattanikesu", "saṃvattanike")
    ],
    "patimokkha_word_by_word": [
        "- patta 1 | - kallaṃ 1 | - kallaṃ 2 => patta- 1 | -kallaṃ 1 | -kallaṃ 2",
        "- kacci | - ettha | - attha => kacci- | -ettha | -attha",
        "- yato | - assa | - assa 2 => yato- | -assa | -assa 2",
        "- vinassa | - vinassā | - iti => vinassa- | vinassā- | -iti",
        # theft; the other `- theyya` (thief) keeps its key
        "-  theyya | - saṅkhātaṃ => theyya- 2 | -saṅkhātaṃ",
    ],
}


def settle(rows: list[Row], stem: str) -> set[int]:
    """Fill `new` of the rows of the groups settled by hand; return the entries that were found."""
    found: set[int] = set()
    for n, entry in enumerate(SETTLED.get(stem, [])):
        old, new = (side.split(" | ") for side in entry.split(" => "))
        for i in range(len(rows) - len(old) + 1):
            part = rows[i : i + len(old)]
            if [r.cell for r in part] == old and not any(r.new for r in part):
                found.add(n)
                for row, cell in zip(part, new, strict=True):
                    row.new = cell
    return found


def settle_all(tables: list[list[Row]], where: str, report: Report) -> None:
    stem = Path(where).stem
    found = {n for rows in tables for n in settle(rows, stem)}
    for n, entry in enumerate(SETTLED.get(stem, [])):
        if n not in found:
            report.doubtful.append(f"{where}: settled group not found: {entry}")


def side_in_word(part: str, whole: str) -> tuple[bool, bool] | None:
    """(something before, something after) for the only listed part of a word; None if it is not found."""
    p, w = plain(part), plain(whole)
    start = w.find(p[:3])
    if start < 0:
        return None
    return start > 0, start == 0 or start + len(p) < len(w) - 2


def convert_rows(
    rows: list[Row],
    where: str,
    report: Report,
    marked: re.Pattern[str] = MARKED,
    tokens: Iterable[str] = (),
) -> None:
    """Fill `new` of every part row; groups that are not clear stay unchanged and are reported."""
    for row in rows:
        read_mark(row, marked)
    groups = group_parts(rows)
    by_line = {id(r): r for r in rows}
    position = {id(r): i for i, r in enumerate(rows)}
    bad: set[int] = set()
    for group in groups:
        names = " | ".join(r.cell for r in group)
        place = f"{where}:{group[0].line + 1}"
        reason = ""
        if group[-1].dash and TRAILING.search(bare_word(group[-1].cell)):
            report.open_lists.append(f"{place}: {names}")
            continue  # first parts of several words, already in the new form
        sides = [(i > 0, i < len(group) - 1) for i in range(len(group))]
        if len(group) == 1:
            at = position[id(group[0])]
            side = at and side_in_word(
                bare_word(group[0].cell), bare_word(rows[at - 1].cell)
            )
            if side:
                sides = [side]
            else:
                reason = "one part only"
        for row, (left, right) in zip(group, sides, strict=True):
            new = convert_word(row.cell, row.depth, left, right, marked)
            if new is None:
                reason = reason or f"cannot read {row.cell}"
            else:
                row.new = new
        words = [bare_word(r.cell) for r in group]
        if not reason and len(group) == 1:
            report.single.append(
                f"{place}: {rows[position[id(group[0])] - 1].cell} = {names} -> {group[0].new}"
            )
        elif not reason and group[0].dash:
            end = position[id(group[-1])]
            words += [bare_word(r.cell) for r in rows[end + 1 : end + 3]]
            count, like = parts_in_text(words, tokens)
            if count != len(group) or like < 0.75:
                reason = f"the text joins {count} of {len(group)} parts ({like:.2f})"
        elif not reason and position[id(group[0])]:
            parent = rows[position[id(group[0])] - 1]
            if not fits(bare_word(parent.cell), words):
                reason = f"other length than {parent.cell}"
        if reason:
            bad.update(id(r) for r in group)
            report.doubtful.append(f"{place}: {reason}: {names}")
        elif len(group) >= 4:
            report.big.append(f"{place}: {names}")
    for key in bad:
        by_line[key].new = ""


# ---------------------------------------------------------------- pages

CELL_BORDER = re.compile(r"(?<!\\)\|")
LOOSE_ROW = re.compile(
    r"^(\S+) (?:(?:pron|noun|verb) (?:[123]\.\S+|7) |pron \S+ |adj masc\.)"
)
SEPARATOR = re.compile(r"^\|(?=.*-)[ :|-]+$")
EMPTY_ROW = re.compile(r"^[ |]+$")


def table_cells(line: str) -> list[str]:
    return CELL_BORDER.split(line)


def is_header(lines: list[str], i: int) -> bool:
    return i + 1 < len(lines) and bool(SEPARATOR.match(lines[i + 1]))


def page_rows(lines: list[str]) -> list[list[Row]]:
    """The word rows of a page, one list per word table. A `mayā pron 1.instr.sg by me` line that lost its table borders continues the table above it."""
    tables: list[list[Row]] = []
    column = 1
    joined = False  # the last content line was a loose row
    open_table = False
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        if not line.startswith("|"):
            m = LOOSE_ROW.match(line)
            if m and tables and (open_table or joined):
                tables[-1].append(Row(i, m.group(1)))
                joined, open_table = True, False
            else:
                joined = open_table = False
            continue
        if SEPARATOR.match(line) or EMPTY_ROW.match(line):
            continue
        cells = table_cells(line)
        if is_header(lines, i):
            column = 2 if cells[1].strip() == "ID" else 1
            if not joined:
                tables.append([])
            joined, open_table = False, True
            continue
        if not open_table:
            tables.append([])
            open_table = True
        joined = False
        if len(cells) > column + 1:
            rest = [c.strip() for c in cells[column + 1 : -1]]
            tables[-1].append(Row(i, cells[column].strip(), empty=not any(rest)))
    return tables


def put_word(line: str, old: str, new: str) -> str:
    """Replace the word cell `old` of a row, or the first word of a loose row."""
    if not line.startswith("|"):
        return new + line[len(old) :]
    cells = table_cells(line)
    i = next(i for i, c in enumerate(cells) if c.strip() == old and i in (1, 2))
    cells[i] = cells[i].replace(old, new, 1)
    return "|".join(cells)


def text_words(lines: list[str]) -> list[str]:
    return [
        w
        for line in lines
        if not line.startswith("|") and not LOOSE_ROW.match(line)
        for w in re.split(r"[\s—]+", line)
    ]


def convert_page(text: str, where: str, report: Report) -> str:
    lines = text.split("\n")
    out = [convert_text(line) for line in lines]
    for i, line in enumerate(lines):
        if out[i] != line:
            report.kinds["text"] += 1
        if line.startswith("|") and is_header(lines, i):
            header = re.sub(r"\| *Pāli *(?=\|)", "| Pāḷi ", out[i])
            report.kinds["header"] += header != out[i]
            out[i] = header
    tokens = text_words(lines)
    tables = page_rows(lines)
    settle_all(tables, where, report)
    for rows in tables:
        convert_rows(rows, where, report, tokens=tokens)
        for row in rows:
            if row.new and row.new != row.cell:
                out[row.line] = put_word(
                    out[row.line], convert_text(row.cell), convert_text(row.new)
                )
                report.kinds[f"depth {row.depth}"] += 1
                report.samples.append((where, row.cell, row.new))
    return "\n".join(out)


# ---------------------------------------------------------------- Pātimokkha TSV

RECORD = re.compile(r'(?:"(?:[^"]|"")*"|[^\t\n"][^\t\n]*|)(\t|\n|$)')


def split_tsv(text: str) -> list[list[str]]:
    """The raw cells of every record, quotes kept; a quoted cell may hold line breaks."""
    records: list[list[str]] = [[]]
    pos = 0
    while pos < len(text):
        m = RECORD.match(text, pos)
        if not m:
            raise ValueError(f"cannot read the TSV at character {pos}")
        records[-1].append(m.group()[: len(m.group()) - len(m.group(1))])
        pos = m.end()
        if m.group(1) == "\n":
            records.append([])
    return records


def join_tsv(records: list[list[str]]) -> str:
    return "\n".join("\t".join(r) for r in records)


def read_cell(raw: str) -> str:
    return raw[1:-1].replace('""', '"') if raw.startswith('"') else raw


def write_cell(value: str) -> str:
    if value.startswith('"') or "\n" in value or "\t" in value:
        return '"' + value.replace('"', '""') + '"'
    return value


def convert_tsv(text: str, where: str, report: Report) -> str:
    records = split_tsv(text)
    rows: list[Row] = []
    for i, record in enumerate(records):
        for j, raw in enumerate(record):
            value = read_cell(raw)
            new = value.translate(CURLY)
            if new != value:
                record[j] = write_cell(new)
                report.kinds["text"] += 1
        if len(record) > TSV_PALI:
            rows.append(Row(i, read_cell(record[TSV_PALI])))
    settle_all([rows], where, report)
    convert_rows(rows, where, report, TSV_MARKED)
    for row in rows:
        if row.new and row.new != row.cell:
            records[row.line][TSV_PALI] = write_cell(row.new)
            report.kinds[f"depth {row.depth}"] += 1
            report.samples.append((where, row.cell, row.new))
    return join_tsv(records)


# ---------------------------------------------------------------- check and main


def strip_marks(cell: str) -> str:
    return cell.replace("\\#", "").replace("\\>", "").replace("-", "").strip()


def page_differences(old: str, new: str) -> list[int]:
    """1-based lines that differ in more than the notation."""
    a, b = old.split("\n"), new.split("\n")
    if len(a) != len(b):
        return [0]
    words = {r.line: r.cell for t in page_rows(a) for r in t}
    bad: list[int] = []
    for i, (x, y) in enumerate(zip(a, b)):
        x = convert_text(x)
        if is_header(a, i):
            x = re.sub(r"\| *Pāli *(?=\|)", "| Pāḷi ", x)
        if x == y:
            continue
        if i not in words:
            bad.append(i + 1)
            continue
        if x.startswith("|"):
            cx, cy = table_cells(x), table_cells(y)
            k = 1 if cx[1].strip() == convert_text(words[i]) else 2
        else:
            (cx, cy), k = (x.split(" "), y.split(" ")), 0
        if len(cx) != len(cy) or strip_marks(cx[k]) != strip_marks(cy[k]):
            bad.append(i + 1)
        elif cx[:k] + cx[k + 1 :] != cy[:k] + cy[k + 1 :]:
            bad.append(i + 1)
    return bad


def tsv_differences(old: str, new: str) -> list[int]:
    """1-based records that differ in more than the notation."""
    a, b = split_tsv(old), split_tsv(new)
    if len(a) != len(b):
        return [0]
    bad: list[int] = []
    for i, (x, y) in enumerate(zip(a, b)):
        cx = [read_cell(c).translate(CURLY) for c in x]
        cy = [read_cell(c) for c in y]
        if len(cx) > TSV_PALI and len(cy) > TSV_PALI:
            if cx[TSV_PALI] == "-  theyya":  # numbered on purpose, see SETTLED
                cx[TSV_PALI] = "theyya 2"
            for cells in (cx, cy):
                cells[TSV_PALI] = re.sub(
                    r"^(?:- +)+|^-+(?=\S)|(?<=\S)-+(?= \d+$|$)", "", cells[TSV_PALI]
                )
        if cx != cy:
            bad.append(i + 1)
    return bad


def head_text(path: Path) -> str:
    return subprocess.run(
        ["git", "show", f"HEAD:{path.relative_to(ROOT)}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def pages() -> list[Path]:
    return [p for p in sorted(DOCS.rglob("*.md")) if GENERATED not in p.parents]


def check(paths: list[Path]) -> int:
    pr.green_tmr("compare with git HEAD")
    bad: list[str] = []
    for path in paths:
        differences = tsv_differences if path == TSV else page_differences
        for line in differences(head_text(path), path.read_text(encoding="utf-8")):
            bad.append(f"{path.relative_to(ROOT)}:{line}")
    if not bad:
        pr.yes(f"{len(paths)} files, only the notation differs")
        return 0
    pr.no(f"{len(bad)} lines")
    for b in bad:
        pr.amber(b)
    return 1


def show(title: str, found: list[str]) -> None:
    pr.green_tmr(title)
    (pr.no if found else pr.yes)(str(len(found)))
    for line in found:
        pr.amber(line)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply", action="store_true", help="write the conversion")
    ap.add_argument("--check", action="store_true", help="compare with git HEAD")
    ap.add_argument("--only", choices=["pages", "tsv"], help="convert only these")
    ap.add_argument("--samples", type=int, default=0, help="show every n-th part row")
    args = ap.parse_args()

    paths = [] if args.only == "tsv" else pages()
    paths += [] if args.only == "pages" else [TSV]
    if args.check:
        return check(paths)

    report = Report()
    pr.green_tmr("convert" if args.apply else "dry run")
    changed = 0
    edited: list[str] = []
    for path in paths:
        old, text = head_text(path), path.read_text(encoding="utf-8")
        where = path.name if path == TSV else str(path.relative_to(DOCS))
        new = (convert_tsv if path == TSV else convert_page)(old, where, report)
        if text == new:
            continue
        if text != old:
            edited.append(where)
            continue
        changed += 1
        if args.apply:
            path.write_text(new, encoding="utf-8")
    pr.yes(f"{changed} files")
    show("files edited since git HEAD, left alone", edited)
    unknown = set(SETTLED) - {path.stem for path in pages() + [TSV]}
    show("settled groups of unknown files", sorted(unknown))
    for kind, count in sorted(report.kinds.items()):
        pr.summary(f"  {kind}", str(count))
    show("doubtful groups, not converted", report.doubtful)
    show("only one part listed, side from the whole word", report.single)
    show("first parts without a last part, unchanged", report.open_lists)
    show("groups of 4 or more parts", report.big)
    if args.samples:
        for where, old, new in report.samples[:: args.samples]:
            pr.amber(f"{where}: {old}  ->  {new}")
    return 1 if report.doubtful or edited or unknown else 0


if __name__ == "__main__":
    sys.exit(main())
