"""One-off tool for the DPD example-sentence rule thread: calibrate the matcher on this repo's per/sutta/tsv rows (more subcommands are added in later phases).

Run from the repo root:
    uv run python scripts/archive/dpd_example_rule.py calibrate
"""

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from pathlib import Path


from kamma.edits.scripts.dpd_check import (
    DpdDb,
    Reading,
    classify_row,
    eligible_word,
    example_conflict,
    headword_key_pos,
    key_pos_tokens,
    open_db,
)
from kamma.edits.scripts.sbs_sync import (
    EXAMPLE_COVERAGE,
    EXAMPLE_MIN_WORDS,
    example_matches,
    norm,
    strip_item_marks,
)
from scripts.verify_key import (
    DEFAULT_DPD,
    ROOT_DIR,
    SOURCES,
    Doc,
    Row,
    page_rows,
    read_doc,
    tsv_rows,
)
from tools.printer import printer as pr

CALIBRATION_REPORT = ROOT_DIR / "temp/dpd-example-calibration.md"
CALIBRATED_SOURCES = ("per", "sutta", "tsv")
CONFIGS: list[tuple[float, int]] = [
    (0.80, 4),
    (0.85, 4),
    (0.90, 4),
    (0.80, 3),
    (0.80, 5),
]
EXPECTED_CONFLICTS = {
    "per": 121,
    "sutta": 548,
    "tsv": 208,
}  # verify_key --dpd, 2026-11-27
EXPECTED_SUTTA_NON_STUB = 84
TSV_MEANING_INDEX = 6  # `meaning` column of data/patimokkha_word_by_word.tsv
SNIPPET_CHARS = 300

# ---------------------------------------------------------------- pure helpers


def gloss(row: Row) -> str:
    """The English gloss: `meaning` for TSV rows, the cell after Grammar (`English`) for page rows."""
    index = TSV_MEANING_INDEX if row.source == "tsv" else row.word_index + 3
    return row.cells[index] if 0 <= index < len(row.cells) else ""


def is_stub(row: Row) -> bool:
    """A page row whose POS, Grammar and English are all empty: analysis still to do."""
    return not (row.pos.strip() or row.grammar.strip() or gloss(row).strip())


def agrees(
    row: Row,
    readings: list[Reading],
    hws: list[tuple[str, str]],
    dialect: str,
) -> bool:
    """True when the row agrees with some example headword (the shared EXAMPLE-CONFLICT rule)."""
    return example_conflict(row, readings, hws, dialect) is None


def raw_coverage(sentence: str, example: str) -> tuple[float, int, bool]:
    """(coverage, word count of the shorter side, the example is the shorter side), with no minimum-words gate."""
    ws = norm(strip_item_marks(sentence)).split()
    we = norm(strip_item_marks(example)).split()
    example_short = len(we) <= len(ws)
    short, long_ = (we, ws) if example_short else (ws, we)
    if not short:
        return 0.0, 0, example_short
    have = set(long_)
    return sum(w in have for w in short) / len(short), len(short), example_short


def snippet(sentence: str, word: str, width: int = SNIPPET_CHARS) -> str:
    """The sentence block on one line, trimmed to `width` characters around the word."""
    flat = " ¶ ".join(sentence.split("\n"))
    if len(flat) <= width:
        return flat
    at = flat.lower().find(word.lower())
    start = max(0, (at if at >= 0 else 0) - width // 2)
    end = min(len(flat), start + width)
    start = max(0, end - width)
    return ("…" if start else "") + flat[start:end] + ("…" if end < len(flat) else "")


def best_paragraph(sentence: str, example: str) -> int:
    """Index of the block paragraph (split on newlines) that shares most words with the example."""
    ex = set(norm(strip_item_marks(example)).split())
    paras = [set(norm(p).split()) for p in sentence.split("\n")]
    scores = [len(ex & p) / len(ex) if ex else 0.0 for p in paras]
    return max(range(len(paras)), key=lambda i: scores[i])


def word_paragraphs(sentence: str, word: str) -> list[int]:
    """Indexes of the block paragraphs whose words include the (normalised) row word."""
    w = norm(word)
    return [i for i, p in enumerate(sentence.split("\n")) if w in norm(p).split()]


# ---------------------------------------------------------------- calibration


@dataclass
class Match:
    row: Row
    stub: bool
    hid: int
    lemma: str
    pos: str
    cov: float
    short_len: int
    example: str
    example_short: bool

    def passes(self, threshold: float, min_words: int) -> bool:
        return self.cov >= threshold and self.short_len >= min_words


class Examples:
    """DPD headwords of a form (plus a row's ID cell) with their best example coverage."""

    def __init__(self, db: DpdDb) -> None:
        self.db = db
        self._text: dict[int, tuple[str, str]] = {}

    def example_texts(self, hid: int) -> tuple[str, str]:
        if hid not in self._text:
            row = self.db.con.execute(
                "select example_1, example_2 from dpd_headwords where id=?", (hid,)
            ).fetchone()
            self._text[hid] = (row[0] or "", row[1] or "") if row else ("", "")
        return self._text[hid]

    def matches_for(self, row: Row, stub: bool) -> list[Match]:
        word = row.word
        if not (eligible_word(word) and row.sentence) or self.db.lookup(word) is None:
            return []
        ids = list(self.db._form_ids.get(self.db._last_form, []))  # noqa: SLF001
        ids += [i for i in row.headword_ids if i not in ids]
        out: list[Match] = []
        for hid in ids:
            best: Match | None = None
            lemma, pos, _root = self.db._headword(hid)  # noqa: SLF001
            for example in self.example_texts(hid):
                if not example:
                    continue
                cov, short_len, example_short = raw_coverage(row.sentence, example)
                if best is None or cov > best.cov:
                    best = Match(
                        row,
                        stub,
                        hid,
                        lemma,
                        pos,
                        cov,
                        short_len,
                        example,
                        example_short,
                    )
            if best is not None:
                out.append(best)
        return out


def conflict_category(
    row: Row, readings: list[Reading], hws: list[tuple[str, str]], dialect: str
) -> tuple[str, str]:
    """(category, label pair) of a row that conflicts: empty POS / label-only / rest."""
    kp = key_pos_tokens(row.pos)
    if not kp:
        return "empty POS", ""
    hw_pos = sorted({headword_key_pos(p) for _l, p in hws})
    # label-only: the grammar agrees with every example headword, only the POS label differs
    probe = Row(
        source=row.source,
        file=row.file,
        line=row.line,
        cells=row.cells,
        word=row.word,
        pos=" ".join(hw_pos),
        grammar=row.grammar,
    )
    if all(agrees(probe, readings, [hw], dialect) for hw in hws):
        return "label-only", f"{'/'.join(sorted(kp))} → {'/'.join(hw_pos)}"
    return "rest", ""


def md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def location(row: Row) -> str:
    return f"{row.file}:{row.line}"


def match_line(m: Match, extra: str = "") -> str:
    r = m.row
    return (
        f"- `{location(r)}` **{r.word}** | {m.hid} {m.lemma} ({m.pos}) | "
        f"cov {m.cov:.2f} | short {m.short_len}w{', example shorter' if m.example_short else ''}"
        f"{extra}\n  - sentence: {snippet(r.sentence, r.word)}\n  - DPD: {m.example}"
    )


def run_calibrate(db_path: Path) -> int:
    pr.bip()
    pr.green_tmr("open DPD database")
    if not db_path.exists():
        pr.no(str(db_path))
        return 1
    db = open_db(db_path, example_matches)
    ex = Examples(db)
    pr.yes("ok")
    dialects = {s.name: s.dialect for s in SOURCES}

    matches: dict[str, list[Match]] = {}
    row_matches: dict[str, list[tuple[Row, bool, list[Match]]]] = {}
    stub_counts: Counter[str] = Counter()
    total_rows: Counter[str] = Counter()
    with_sentence: Counter[str] = Counter()
    for source in SOURCES:
        if source.name not in CALIBRATED_SOURCES:
            continue
        pr.green_tmr(f"{source.name} rows")
        doc = read_doc(source)
        matches[source.name] = []
        row_matches[source.name] = []
        for row in doc.rows:
            stub = is_stub(row)
            total_rows[source.name] += 1
            stub_counts[source.name] += stub
            with_sentence[source.name] += bool(row.sentence) and not stub
            ms = ex.matches_for(row, stub)
            matches[source.name].extend(ms)
            row_matches[source.name].append((row, stub, ms))
        pr.yes(f"{total_rows[source.name]} rows, {stub_counts[source.name]} stub")

    lines: list[str] = []
    out = lines.append
    out("# DPD example-sentence calibration (raw data, no proposal)\n")
    out(
        "Generated by `scripts/archive/dpd_example_rule.py calibrate`. "
        f"Shared matcher today: coverage {EXAMPLE_COVERAGE}, min words {EXAMPLE_MIN_WORDS}. "
        "Stub rows (POS, Grammar and English all empty) are excluded from every count and list below "
        "except the conflict split and the total check.\n"
    )

    # --- stub numbers
    out("## Rows\n")
    out("| source | rows | stub | non-stub with a sentence |")
    out("| --- | ---: | ---: | ---: |")
    for s in CALIBRATED_SOURCES:
        out(f"| {s} | {total_rows[s]} | {stub_counts[s]} | {with_sentence[s]} |")
    out("")

    # --- matched-row counts
    out(
        "## Matched rows by threshold (non-stub, a DPD example of the form or ID headword)\n"
    )
    out("| source | " + " | ".join(f"{t:.2f} / min {w}" for t, w in CONFIGS) + " |")
    out("| --- | " + " | ".join("---:" for _ in CONFIGS) + " |")
    for s in CALIBRATED_SOURCES:
        counts = []
        for t, w in CONFIGS:
            n = sum(
                1
                for _r, stub, ms in row_matches[s]
                if not stub and any(m.passes(t, w) for m in ms)
            )
            counts.append(str(n))
        out(f"| {s} | " + " | ".join(counts) + " |")
    out("")

    base_t, base_w = CONFIGS[0]

    def base_matches(s: str) -> list[Match]:
        return [m for m in matches[s] if not m.stub and m.passes(base_t, base_w)]

    # --- list A
    out("## List A: matches with coverage in [0.80, 0.90) (min 4 words)\n")
    for s in CALIBRATED_SOURCES:
        ms = [m for m in base_matches(s) if m.cov < 0.90]
        out(f"### {s} ({len(ms)})\n")
        lines.extend(match_line(m) for m in ms)
        out("")

    # --- list B
    out("## List B: matches whose shorter side has 4–5 words (coverage ≥ 0.80)\n")
    for s in CALIBRATED_SOURCES:
        ms = [m for m in base_matches(s) if m.short_len <= 5]
        out(f"### {s} ({len(ms)})\n")
        lines.extend(match_line(m) for m in ms)
        out("")

    # --- sutta scope
    sutta = base_matches("sutta")
    short_example = sum(m.example_short for m in sutta)
    out("## Sutta sentence scope\n")
    out(
        f"- Matches (row × headword) at 0.80/4: {len(sutta)}; shorter side is the DPD example: "
        f"{short_example}; shorter side is the row block: {len(sutta) - short_example}.\n"
    )
    out(
        "### List C: the example's best-overlap paragraph is not the paragraph with the row's word\n"
    )
    c_rows: list[str] = []
    for m in sutta:
        if "\n" not in m.row.sentence:
            continue
        best = best_paragraph(m.row.sentence, m.example)
        wp = word_paragraphs(m.row.sentence, m.row.word)
        if best not in wp:
            note = "" if wp else ", word not found in block"
            c_rows.append(
                match_line(
                    m,
                    f" | example in paragraph {best + 1} of "
                    f"{m.row.sentence.count(chr(10)) + 1}{note}",
                )
            )
    out(f"Count: {len(c_rows)}\n")
    lines.extend(c_rows)
    out("")

    # --- conflicts
    out("## EXAMPLE-CONFLICT split\n")
    out(
        "Categories: stub (excluded elsewhere); empty POS non-stub; label-only (the grammar agrees with every "
        "example headword, only the POS label differs); rest.\n"
    )
    pair_counts: dict[str, Counter[str]] = defaultdict(Counter)
    conflict_rows: dict[tuple[str, int], list[tuple[Row, str]]] = defaultdict(list)
    pr.green_tmr("conflict split")
    cat_table: dict[tuple[str, int], Counter[str]] = {}
    for s in CALIBRATED_SOURCES:
        for ci, (t, w) in enumerate(CONFIGS):
            cats: Counter[str] = Counter()
            for row, stub, ms in row_matches[s]:
                hits = [m for m in ms if m.passes(t, w)]
                if not hits:
                    continue
                hws: list[tuple[str, str]] = []
                for m in hits:
                    if (m.lemma, m.pos) not in hws:
                        hws.append((m.lemma, m.pos))
                readings = db.lookup(row.word) or []
                if agrees(row, readings, hws, dialects[s]):
                    continue
                if stub:
                    cats["stub"] += 1
                    continue
                cat, pair = conflict_category(row, readings, hws, dialects[s])
                cats[cat] += 1
                conflict_rows[(s, ci)].append((row, cat))
                if ci == 0 and cat == "label-only":
                    pair_counts[s][pair] += 1
            cat_table[(s, ci)] = cats
    pr.yes("done")
    out(
        "| source | threshold | stub | empty POS non-stub | label-only | rest | total | non-stub total |"
    )
    out("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for s in CALIBRATED_SOURCES:
        for ci, (t, w) in enumerate(CONFIGS):
            c = cat_table[(s, ci)]
            total = sum(c.values())
            out(
                f"| {s} | {t:.2f} / min {w} | {c['stub']} | {c['empty POS']} | {c['label-only']} | "
                f"{c['rest']} | {total} | {total - c['stub']} |"
            )
    out("")
    out("### Label-only pairs at 0.80 / min 4 (row POS → example headword POS)\n")
    out("| source | pair | rows |")
    out("| --- | --- | ---: |")
    for s in CALIBRATED_SOURCES:
        for pair, n in pair_counts[s].most_common():
            out(f"| {s} | {md_cell(pair)} | {n} |")
    out("")
    out("### Empty-POS non-stub conflicts at 0.80 / min 4\n")
    for s in CALIBRATED_SOURCES:
        rows = [r for r, cat in conflict_rows[(s, 0)] if cat == "empty POS"]
        out(f"- {s}: {len(rows)}")
        lines.extend(f"  - `{location(r)}` {r.word}" for r in rows)
    out("")

    # --- total check
    out("## Total check against `verify_key.py --dpd` (0.80 / min 4, stub included)\n")
    out("| source | this script | verify_key.py (2026-11-27) |")
    out("| --- | ---: | ---: |")
    check_ok = True
    for s in CALIBRATED_SOURCES:
        mine = sum(cat_table[(s, 0)].values())
        check_ok &= mine == EXPECTED_CONFLICTS[s]
        out(f"| {s} | {mine} | {EXPECTED_CONFLICTS[s]} |")
    sutta_non_stub = (
        sum(cat_table[("sutta", 0)].values()) - cat_table[("sutta", 0)]["stub"]
    )
    out(
        f"\nSutta conflicts without stub rows: {sutta_non_stub} (spec: {EXPECTED_SUTTA_NON_STUB}).\n"
    )
    check_ok &= sutta_non_stub == EXPECTED_SUTTA_NON_STUB

    # --- parser gaps
    out("## Parser-gap rows\n")
    out(
        "`tag` dialect (per, sutta) grammar cells ending in `?`; `dpd` dialect (tsv) grammar with `reflx` or a slash-joined gender.\n"
    )
    gender_slash = re.compile(r"\b(?:masc|fem|nt)/(?:masc|fem|nt)\b")
    gap_rows: list[str] = []
    for s in CALIBRATED_SOURCES:
        for row, _stub, _ms in row_matches[s]:
            g = row.grammar.strip()
            hit = (
                g.endswith("?")
                if dialects[s] == "tag"
                else ("reflx" in g or bool(gender_slash.search(g)))
            )
            if not hit:
                continue
            buckets = (
                ", ".join(f.bucket for f in classify_row(row, db, dialects[s]))
                or "none"
            )
            gap_rows.append(
                f"| {s} | `{location(row)}` | {md_cell(row.word)} | {md_cell(row.pos)} | {md_cell(g)} | {buckets} |"
            )
    out(f"Count: {len(gap_rows)}\n")
    out("| source | location | word | pos | grammar | bucket |")
    out("| --- | --- | --- | --- | --- | --- |")
    lines.extend(gap_rows)
    out("")

    CALIBRATION_REPORT.parent.mkdir(parents=True, exist_ok=True)
    CALIBRATION_REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    pr.green_tmr("write report")
    pr.yes(str(CALIBRATION_REPORT.relative_to(ROOT_DIR)))
    if check_ok:
        pr.yes("conflict totals equal verify_key --dpd")
    else:
        pr.amber(
            "conflict totals differ from verify_key --dpd; see the Total check section"
        )
    return 0


# ---------------------------------------------------------------- applied (section a)

APPLIED_JSON = ROOT_DIR / "temp/dpd-example-applied.json"
TSV_PATH = "data/patimokkha_word_by_word.tsv"
PAGE_DIRS = {
    "per": "docs/6-pali-class/sbs-per-analysis",
    "sutta": "docs/6-pali-class/suttas",
}
# commit -> (page sources, includes the TSV)
COMMITS: dict[str, tuple[tuple[str, ...], bool]] = {
    "a5a64aef": (("per", "sutta"), True),
    "2b258083": ((), True),
    "c3abb294": (("per",), False),
    "082cd756": (("sutta",), False),
}
# Decision 2.2.4: label-only pairs (row POS -> example headword POS)
AGREEMENT_PAIRS = {
    ("adj", "pp"),
    ("pp", "adj"),
    ("adj", "ptp"),
    ("ptp", "noun"),
    ("pp", "noun"),
    ("adj", "card"),
    ("adj", "ordin"),
    ("adj", "pron"),
    ("adj", "noun"),
    ("noun", "adj"),
}
ADVERBIAL = {("noun", "ind"), ("adj", "ind"), ("verb", "ind")}
ADVERBIAL_BACK = {"noun", "adj", "ger", "abs"}


def pair_class(pair: str) -> str:
    """`agreement` / `notation` / `other` for a label-only pair string `a/b → c/d` (decision 2.2.4)."""
    left, _, right = pair.partition(" → ")
    combos = [(r, h) for r in left.split("/") for h in right.split("/")]
    if combos and all(c in AGREEMENT_PAIRS for c in combos):
        return "agreement"

    def notation(r: str, h: str) -> bool:
        return (
            r == "comp"
            or h == "sandhi"
            or r == "sandhi"
            or (r, h) in ADVERBIAL
            or (r == "ind" and h in ADVERBIAL_BACK)
        )

    if combos and all(c in AGREEMENT_PAIRS or notation(*c) for c in combos):
        return "notation"
    return "other"


def git_text(rev: str, path: str) -> str | None:
    res = subprocess.run(
        ["git", "show", f"{rev}:{path}"],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return res.stdout if res.returncode == 0 else None


def git_files(commit: str, folder: str) -> list[str]:
    res = subprocess.run(
        ["git", "show", "--name-only", "--format=", commit, "--", folder],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return [f for f in res.stdout.split("\n") if f.endswith(".md")]


def parse_text(source: str, path: str, text: str) -> list[Row]:
    doc = Doc(source, path)
    if source == "tsv":
        tmp = ROOT_DIR / "temp" / "dpd_example_tsv_tmp.tsv"
        tmp.parent.mkdir(exist_ok=True)
        tmp.write_text(text, encoding="utf-8", newline="")
        tsv_rows(doc, tmp)
    else:
        page_rows(doc, text)
    return doc.rows


def keyed(rows: list[Row]) -> dict[tuple[str, str, int], Row]:
    """Rows keyed by (sentence, word, occurrence within that sentence)."""
    seen: Counter[tuple[str, str]] = Counter()
    out: dict[tuple[str, str, int], Row] = {}
    for row in rows:
        base = (row.sentence, row.word)
        seen[base] += 1
        out[(row.sentence, row.word, seen[base])] = row
    return out


def reading(row: Row) -> str:
    return f"{row.pos.strip()} | {row.grammar.strip()} | {gloss(row).strip()}"


def judge_pair(
    ex: Examples, db: DpdDb, old: Row, new: Row, dialect: str
) -> dict[str, object] | None:
    """The record of a changed, example-matched pair, or None when no DPD headword quotes the sentence."""
    ids = tuple(sorted(set(old.headword_ids) | set(new.headword_ids)))
    new_m = replace(new, headword_ids=ids)
    old_m = replace(old, headword_ids=ids)
    hits = [
        m
        for m in ex.matches_for(new_m, False)
        if m.passes(EXAMPLE_COVERAGE, EXAMPLE_MIN_WORDS)
    ]
    if not hits:
        return None
    hws: list[tuple[str, str]] = []
    for m in hits:
        if (m.lemma, m.pos) not in hws:
            hws.append((m.lemma, m.pos))
    readings = db.lookup(new.word) or []
    old_ok = agrees(old_m, readings, hws, dialect)
    new_ok = agrees(new_m, readings, hws, dialect)
    best = max(hits, key=lambda m: m.cov)
    detail = ""
    if new_ok:
        status = "improved" if not old_ok else "agrees"
    else:
        cat, pair = conflict_category(new_m, readings, hws, dialect)
        cls = pair_class(pair) if cat == "label-only" else ""
        if cls in ("agreement", "notation"):
            status, detail = f"label-{cls}", pair
        elif not key_pos_tokens(old.pos):
            status = "filled, disagrees"
        elif old_ok:
            status = "moved away from DPD example"
        else:
            status = "disagrees before and after"
        if cat == "label-only" and not detail:
            detail = pair
    return {
        "source": new.source,
        "file": new.file,
        "line": new.line,
        "word": new.word,
        "old": reading(old),
        "new": reading(new),
        "hid": best.hid,
        "lemma": best.lemma,
        "pos": best.pos,
        "example": best.example,
        "cov": round(best.cov, 2),
        "sentence": new.sentence,
        "old_agrees": old_ok,
        "new_agrees": new_ok,
        "status": status,
        "detail": detail,
        "stub_old": is_stub(old),
    }


def run_applied(db_path: Path) -> int:
    pr.bip()
    pr.green_tmr("open DPD database")
    if not db_path.exists():
        pr.no(str(db_path))
        return 1
    db = open_db(db_path, example_matches)
    ex = Examples(db)
    pr.yes("ok")
    records: list[dict[str, object]] = []
    stats: dict[str, Counter[str]] = {}
    dialects = {s.name: s.dialect for s in SOURCES}
    for commit, (page_sources, with_tsv) in COMMITS.items():
        st: Counter[str] = Counter()
        stats[commit] = st
        pr.green_tmr(f"commit {commit}")
        jobs: list[tuple[str, str]] = [
            (src, f) for src in page_sources for f in git_files(commit, PAGE_DIRS[src])
        ]
        if with_tsv:
            jobs.append(("tsv", TSV_PATH))
        for source, path in jobs:
            old_text = git_text(f"{commit}^", path)
            new_text = git_text(commit, path)
            if new_text is None:
                st["file removed"] += 1
                continue
            old_rows = parse_text(source, path, old_text) if old_text else []
            new_rows = parse_text(source, path, new_text)
            old_k, new_k = keyed(old_rows), keyed(new_rows)
            st["unpaired old"] += len(set(old_k) - set(new_k))
            st["unpaired new"] += len(set(new_k) - set(old_k))
            for key in new_k.keys() & old_k.keys():
                old, new = old_k[key], new_k[key]
                if is_stub(new) or reading(old) == reading(new):
                    continue
                st["changed"] += 1
                rec = judge_pair(ex, db, old, new, dialects[source])
                if rec is None:
                    continue
                rec["commit"] = commit
                records.append(rec)
                st["matched"] += 1
                st[str(rec["status"])] += 1
        pr.yes(
            f"changed {st['changed']}, matched {st['matched']}, "
            f"flagged {st['moved away from DPD example']}, filled-disagrees {st['filled, disagrees']}, "
            f"unpaired {st['unpaired old']}/{st['unpaired new']}"
        )
    APPLIED_JSON.parent.mkdir(exist_ok=True)
    APPLIED_JSON.write_text(
        json.dumps(
            {"records": records, "stats": {c: dict(v) for c, v in stats.items()}},
            ensure_ascii=False,
            indent=1,
        ),
        encoding="utf-8",
    )
    pr.yes(str(APPLIED_JSON.relative_to(ROOT_DIR)))
    return 0


# ---------------------------------------------------------------- pending (section b)

PENDING_JSON = ROOT_DIR / "temp/dpd-example-pending.json"
AUDIT_PER = ROOT_DIR / "kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md"
AUDIT_SUTTA = ROOT_DIR / "kamma/audit/sutta-audit/sutta-audit.md"
AUDIT_PAT = ROOT_DIR / "kamma/audit/pat-audit/pat-audit-tsv.md"
PER_DIR = ROOT_DIR / PAGE_DIRS["per"]
SUTTA_DIR = ROOT_DIR / PAGE_DIRS["sutta"]
CHANGE_RE = re.compile(r"\b(POS|Gr|Grammar|Eng)\s+(`[^`]*`|∅)\s*→\s*(`[^`]*`|∅)")
TAG_RE = re.compile(r"^[a-z0-9][a-z0-9.\s/?+,-]*$")


@dataclass
class AuditItem:
    audit: str
    ref: str  # location text as written
    file: str  # repo-relative
    line: int
    word: str
    current: list[str]  # tokens of the quoted current row, if any
    changes: dict[str, tuple[str, str]]  # field -> (from, to); fields pos/grammar/gloss
    raw: str


def unq(text: str) -> str:
    t = text.strip()
    if t == "∅":
        return ""
    return t.strip("`").strip()


def row_tokens(text: str) -> list[str]:
    """Cells of a quoted table row such as `\\| 12 \\| methunā \\| noun \\|`, empty cells kept, a leading ID cell dropped."""
    t = text.strip().strip("`").replace("\\|", "|").strip()
    if t.startswith("|"):
        t = t[1:]
    if t.endswith("|"):
        t = t[:-1]
    cells = [c.strip().strip("`") for c in t.split("|")]
    if len(cells) > 3 and (cells[0] == "" or cells[0].isdigit()):
        cells = cells[1:]
    return cells


def split_md_row(line: str) -> list[str]:
    """Cells of a Markdown table row, honouring `\\|` escapes."""
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") else body
    return [c.strip() for c in re.split(r"(?<!\\)\|", body)]


def sutta_file(loc: str) -> str | None:
    m = re.match(r"^(?:sn-\d+/)?(mn-?107|\d+-\d+)", loc)
    if not m:
        return None
    key = m.group(1)
    if key.startswith("mn"):
        path = SUTTA_DIR / "mn-107-ganakamoggallanasuttam.md"
    else:
        path = SUTTA_DIR / f"sn-{key.split('-')[0]}" / f"{key}.md"
    return str(path.relative_to(ROOT_DIR)) if path.exists() else None


def changes_from_text(text: str) -> dict[str, tuple[str, str]]:
    out: dict[str, tuple[str, str]] = {}
    for kind, a, b in CHANGE_RE.findall(text):
        field = {"POS": "pos", "Gr": "grammar", "Grammar": "grammar", "Eng": "gloss"}[
            kind
        ]
        out.setdefault(field, (unq(a), unq(b)))
    return out


def suggestion_changes(text: str, current: list[str]) -> dict[str, tuple[str, str]]:
    """Fields a free-form suggestion changes: arrow pairs, a replacement row, or a bare tag."""
    out = changes_from_text(text)
    if out:
        return out
    m = re.search(r"`([^`]*\|[^`]*)`\s*→\s*`([^`]*\|[^`]*)`", text)
    if m:
        old, new = row_tokens(m.group(1)), row_tokens(m.group(2))
        if len(old) == len(new) and len(new) >= 3:
            for field, i in (("pos", 1), ("grammar", 2)):
                if old[i] != new[i]:
                    out[field] = (old[i], new[i])
            return out
    for field, pat in (
        ("pos", r"\bPOS `([^`]*)`"),
        ("grammar", r"\bGrammar (?:`([^`]*)`|(empty))"),
    ):
        m3 = re.search(pat, text)
        if m3 and len(current) >= 3:
            new_value = m3.group(1) or ""
            idx = 1 if field == "pos" else 2
            if current[idx] != new_value:
                out[field] = (current[idx], new_value)
    if out:
        return out
    t = text.strip().strip("`")
    as_row = row_tokens(t)
    if text.strip().strip("`").lstrip("\\").startswith("|") or (
        "\\|" in text and current and as_row[0] == current[0]
    ):
        new = as_row
        if len(new) >= 3 and len(current) >= 3:
            for field, i in (("pos", 1), ("grammar", 2)):
                if i < len(new) and i < len(current) and new[i] != current[i]:
                    out[field] = (current[i], new[i])
    elif TAG_RE.match(t) and "." in t and len(current) >= 3:
        out["grammar"] = (current[2], t)
    return out


def parse_per_audit() -> list[AuditItem]:
    items: list[AuditItem] = []
    file = ""
    cols: list[str] = []
    for text in AUDIT_PER.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^`(per-[^`]+\.md)`", text)
        if m:
            file = f"{PAGE_DIRS['per']}/{m.group(1)}"
            continue
        if not text.startswith("|"):
            continue
        cells = split_md_row(text)
        if cells[:2] == ["ID", "Line"] or cells[:2] == ["Location", "Current"]:
            cols = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        if cols[:2] == ["ID", "Line"] and len(cells) >= 6 and file:
            if not cells[1].isdigit():
                continue
            word = unq(cells[2])
            items.append(
                AuditItem(
                    "per",
                    f"{cells[0]} (line {cells[1]})",
                    file,
                    int(cells[1]),
                    word,
                    [],
                    changes_from_text(cells[3]),
                    cells[3],
                )
            )
        elif cols[:2] == ["Location", "Current"] and len(cells) >= 4:
            m2 = re.match(r"^(per-[^:]+\.md):(\d+)", unq(cells[0]))
            if not m2:
                continue
            cur = row_tokens(cells[1])
            items.append(
                AuditItem(
                    "per",
                    unq(cells[0]),
                    f"{PAGE_DIRS['per']}/{m2.group(1)}",
                    int(m2.group(2)),
                    cur[0] if cur else "",
                    cur,
                    suggestion_changes(cells[3], cur),
                    cells[3],
                )
            )
    return items


def parse_sutta_audit() -> list[AuditItem]:
    items: list[AuditItem] = []
    cols: list[str] = []
    for text in AUDIT_SUTTA.read_text(encoding="utf-8").splitlines():
        if not text.startswith("|"):
            continue
        cells = split_md_row(text)
        if cells[0] == "Location":
            cols = cells
            continue
        if set("".join(cells)) <= set("-: ") or not cols:
            continue
        loc = unq(cells[0].replace("†", "").strip())
        m = re.match(r"^(?:sn-\d+/)?((?:mn-?107|\d+-\d+)(?:\.md)?):(\d+)", loc)
        if not m:
            continue
        file = sutta_file(loc)
        if file is None:
            continue
        line = int(m.group(2))
        if cols[1] == "Pāli":
            items.append(
                AuditItem(
                    "sutta", loc, file, line, unq(cells[1]), [], {}, " ".join(cells[2:])
                )
            )
            continue
        cur = row_tokens(cells[1])
        if cols[1] == "Row" and len(cur) < 2:
            cur = row_tokens(re.sub(r"\s+", " | ", cells[1].strip()))
        sug = (
            cells[3]
            if cols[1] == "Current" and len(cells) >= 4
            else " ".join(cells[2:])
        )
        word = cur[0] if cur else ""
        if cols[1] == "Row" and len(cur) == 2:
            changes = changes_from_text(sug)
            if not changes:
                t = cells[2].strip().strip("`")
                if TAG_RE.match(t) and "." in t:
                    changes = {"grammar": (cur[1], t)}
        else:
            changes = suggestion_changes(sug, cur)
        items.append(AuditItem("sutta", loc, file, line, word, cur, changes, sug))
    return items


def parse_pat_audit() -> list[AuditItem]:
    items: list[AuditItem] = []
    for text in AUDIT_PAT.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- TSV ([\d, ]+?)(?: …| \(\d+ rows\))* ", text)
        if not m:
            continue
        lines = [int(x) for x in re.findall(r"\d+", m.group(1))]
        spans = [
            x
            for x in re.findall(r"`([^`]+)`", text.split("—")[0])
            if not x.startswith("[")
        ]
        sug = text.split("re-check:", 1)[1] if "re-check:" in text else ""
        ch: dict[str, tuple[str, str]] = {}
        for fld, b in re.findall(
            r"\b(pos|grammar|meaning)\b\s*(?:\"[^\"]*\"|`[^`]*`)?\s*→\s*(`[^`]*`|\"[^\"]*\")",
            sug,
        ):
            field = {"pos": "pos", "grammar": "grammar", "meaning": "gloss"}[fld]
            ch.setdefault(field, ("", b.strip('`"')))
        items.append(
            AuditItem(
                "pat",
                f"TSV {lines[0]}",
                TSV_PATH,
                lines[0],
                spans[0] if spans else "",
                [],
                ch,
                sug.strip() or text,
            )
        )
    return items


def locate(item: AuditItem, rows_by_file: dict[str, list[Row]]) -> Row | None:
    rows = rows_by_file.get(item.file, [])
    if not item.word and item.audit != "pat":
        return None
    w = norm(item.word.replace("-", "")) if item.word else ""
    cands = [r for r in rows if norm(r.word.replace("-", "")) == w] if w else []
    if item.audit == "pat" and not cands:
        cands = [r for r in rows if r.line == item.line]
    if item.current:
        exact = [
            r
            for r in cands
            if (not r.pos.strip() or r.pos.strip() in item.current)
            and (not r.grammar.strip() or r.grammar.strip() in item.current)
        ]
        cands = exact
    elif item.changes:
        keep = []
        for r in cands:
            ok = True
            for field, (old, _new) in item.changes.items():
                have = {"pos": r.pos, "grammar": r.grammar, "gloss": gloss(r)}[field]
                if old and have.strip() != old:
                    ok = False
            if ok:
                keep.append(r)
        cands = keep
    return min(cands, key=lambda r: abs(r.line - item.line)) if cands else None


def run_pending(db_path: Path) -> int:
    pr.bip()
    pr.green_tmr("open DPD database")
    if not db_path.exists():
        pr.no(str(db_path))
        return 1
    db = open_db(db_path, example_matches)
    ex = Examples(db)
    pr.yes("ok")
    parsed = {
        "per": parse_per_audit(),
        "sutta": parse_sutta_audit(),
        "pat": parse_pat_audit(),
    }
    rows_by_file: dict[str, list[Row]] = {}
    docs = {s.name: read_doc(s) for s in SOURCES if s.name in ("per", "sutta", "tsv")}
    for doc in docs.values():
        for row in doc.rows:
            rows_by_file.setdefault(row.file, []).append(row)
    tsv_dialect = {s.name: s.dialect for s in SOURCES}
    out: list[dict[str, object]] = []
    counts: dict[str, Counter[str]] = {a: Counter() for a in parsed}
    for audit, items in parsed.items():
        pr.green_tmr(f"{audit} audit")
        dialect = tsv_dialect["tsv" if audit == "pat" else audit]
        for it in items:
            c = counts[audit]
            c["rows"] += 1
            rec: dict[str, object] = {
                "audit": audit,
                "ref": it.ref,
                "file": it.file,
                "line": it.line,
                "word": it.word,
                "suggestion": it.raw,
            }
            if not it.changes or not it.word:
                rec["verdict"] = "n/a"
                rec["reason"] = (
                    "no concrete POS/grammar/gloss change parsed"
                    if it.word
                    else "no word (policy row)"
                )
                c["n/a"] += 1
                out.append(rec)
                continue
            row = locate(it, rows_by_file)
            if row is None:
                rec["verdict"] = "stale"
                c["stale"] += 1
                out.append(rec)
                continue
            rec["located_line"] = row.line
            rec["current"] = reading(row)
            if not it.changes:
                rec["verdict"] = "n/a"
                rec["reason"] = "no concrete change parsed"
                c["n/a"] += 1
                out.append(rec)
                continue
            new_reading = {
                "pos": it.changes.get("pos", ("", row.pos))[1],
                "grammar": it.changes.get("grammar", ("", row.grammar))[1],
            }
            rec["suggested"] = {f: v[1] for f, v in it.changes.items()}
            gloss_only = set(it.changes) <= {"gloss"}
            hits = [
                m
                for m in ex.matches_for(row, False)
                if m.passes(EXAMPLE_COVERAGE, EXAMPLE_MIN_WORDS)
            ]
            if not hits:
                rec["verdict"] = "no example"
                c["no example"] += 1
                out.append(rec)
                continue
            c["example-matched"] += 1
            hws: list[tuple[str, str]] = []
            for m in hits:
                if (m.lemma, m.pos) not in hws:
                    hws.append((m.lemma, m.pos))
            best = max(hits, key=lambda m: m.cov)
            rec.update(
                hid=best.hid,
                lemma=best.lemma,
                dpd_pos=best.pos,
                example=best.example,
                cov=round(best.cov, 2),
                sentence=row.sentence,
            )
            readings = db.lookup(row.word) or []
            probe = replace(row, pos=new_reading["pos"], grammar=new_reading["grammar"])
            cur_ok = agrees(row, readings, hws, dialect)
            sug_ok = agrees(probe, readings, hws, dialect)
            rec["current_agrees"], rec["suggestion_agrees"] = cur_ok, sug_ok
            if gloss_only:
                verdict, why = "owner", "gloss only: the matcher decides POS/grammar"
            elif cur_ok and not sug_ok:
                verdict, why = (
                    "drop",
                    "current agrees with the example, suggestion does not",
                )
            elif sug_ok and not cur_ok:
                verdict, why = (
                    "keep",
                    "suggestion agrees with the example, current does not",
                )
            elif cur_ok and sug_ok:
                verdict, why = "owner", "both agree with the example"
            else:
                verdict, why = "owner", "neither agrees with the example"
            rec["verdict"], rec["reason"] = verdict, why
            c[verdict] += 1
            out.append(rec)
        pr.yes(str(dict(counts[audit])))
    PENDING_JSON.write_text(
        json.dumps(
            {"records": out, "stats": {a: dict(v) for a, v in counts.items()}},
            ensure_ascii=False,
            indent=1,
        ),
        encoding="utf-8",
    )
    pr.yes(str(PENDING_JSON.relative_to(ROOT_DIR)))
    return 0


# ---------------------------------------------------------------- report

REEVAL_REPORT = ROOT_DIR / "kamma/audit/scratch/dpd-example-reeval.md"
FLAGGED = (
    "moved away from DPD example",
    "filled, disagrees",
    "disagrees before and after",
)
SHORT_EXAMPLE = 220


def short(text: str, width: int = SHORT_EXAMPLE) -> str:
    flat = " ".join(text.split())
    return flat if len(flat) <= width else flat[: width - 1] + "…"


def run_report() -> int:
    if REEVAL_REPORT.exists() and "## Phase 5 verdicts" in REEVAL_REPORT.read_text(
        encoding="utf-8"
    ):
        pr.no(f"{REEVAL_REPORT.name} already holds Phase 5 verdicts; not overwriting")
        return 1
    applied = json.loads(APPLIED_JSON.read_text(encoding="utf-8"))
    pending = json.loads(PENDING_JSON.read_text(encoding="utf-8"))
    lines: list[str] = []
    out = lines.append
    out("# DPD example rule: re-evaluation (read-only)\n")
    out(
        "Generated by `scripts/archive/dpd_example_rule.py applied`, `pending` and `report`, 2026-11-27. "
        f"Matcher: coverage {EXAMPLE_COVERAGE}, min words {EXAMPLE_MIN_WORDS} (kept; no core change). "
        "Owner decisions 2.2: stub rows excluded; empty POS not skipped; label-only pairs listed as "
        "`agreement` (adj↔pp, adj→ptp, ptp→noun, pp→noun, adj→card/ordin/pron, adj→noun, noun↔adj) or "
        "`notation` (TSV `comp`, `sandhi`, adverbial case forms vs `ind`) are counted, not flagged.\n"
    )
    out(
        "Method: rows are parsed at `<commit>^` and `<commit>` and paired by (sentence, word, occurrence in that sentence). "
        "Pat pages are never used; the TSV is read at `a5a64aef` and `2b258083`. A pair counts when POS, Grammar or gloss changed, "
        "the new row is not a stub, and a DPD headword of the form or of the sutta `ID` cell quotes the sentence. "
        "Unpaired rows (edited word cell, added or removed rows, edited sentence) are not evaluated, so section a is a lower bound.\n"
    )
    out("## Counts\n")
    out("### Section a: applied fixes\n")
    cols = [
        "changed",
        "matched",
        "agrees",
        "improved",
        "label-agreement",
        "label-notation",
        "moved away from DPD example",
        "filled, disagrees",
        "disagrees before and after",
        "unpaired old",
        "unpaired new",
    ]
    out("| commit | " + " | ".join(cols) + " |")
    out("| --- | " + " | ".join("---:" for _ in cols) + " |")
    for commit, st in applied["stats"].items():
        out(f"| `{commit}` | " + " | ".join(str(st.get(c, 0)) for c in cols) + " |")
    out("")
    out("### Section b: pending audit rows\n")
    pcols = [
        "rows",
        "stale",
        "n/a",
        "no example",
        "example-matched",
        "drop",
        "keep",
        "owner",
    ]
    out("| audit | " + " | ".join(pcols) + " |")
    out("| --- | " + " | ".join("---:" for _ in pcols) + " |")
    for audit, st in pending["stats"].items():
        out(f"| {audit} | " + " | ".join(str(st.get(c, 0)) for c in pcols) + " |")
    out("")

    recs = applied["records"]
    order = {s: i for i, s in enumerate(FLAGGED)}
    recs.sort(
        key=lambda r: (order.get(r["status"], 99), r["commit"], r["file"], r["line"])
    )
    out("## Section a: applied fixes with a matching DPD example\n")
    out("Flagged rows first. `old`/`new` are `pos | grammar | gloss`.\n")
    out("| id | commit | location | word | old | new | DPD | cov | status | example |")
    out("| --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- |")
    for i, r in enumerate(recs, 1):
        status = r["status"] + (f" ({r['detail']})" if r["detail"] else "")
        out(
            f"| a{i} | `{r['commit']}` | `{r['file']}:{r['line']}` | {md_cell(r['word'])} | "
            f"{md_cell(r['old'])} | {md_cell(r['new'])} | {r['hid']} {md_cell(r['lemma'])} ({r['pos']}) | "
            f"{r['cov']:.2f} | {status} | {md_cell(short(r['example']))} |"
        )
    out("")

    out("## Section b: pending audit rows matched by a DPD example\n")
    out(
        "Rule verdict: `drop` (current agrees, suggestion does not), `keep` (suggestion agrees), `owner` (see reason). "
        "Rows that are stale, n/a or have no example are counted above only.\n"
    )
    out(
        "| id | audit | ref | word | current | suggested | verdict | reason | DPD | cov |"
    )
    out("| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |")
    matched = [r for r in pending["records"] if "example" in r]
    for i, r in enumerate(matched, 1):
        sug = "; ".join(f"{f} → {v}" for f, v in r.get("suggested", {}).items())
        out(
            f"| b{i} | {r['audit']} | `{md_cell(r['ref'])}` (at {r.get('located_line')}) | {md_cell(r['word'])} | "
            f"{md_cell(r['current'])} | {md_cell(sug)} | {r['verdict']} | {md_cell(r['reason'])} | "
            f"{r['hid']} {md_cell(r['lemma'])} ({r['dpd_pos']}) | {r['cov']:.2f} |"
        )
    out("")
    REEVAL_REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    pr.yes(str(REEVAL_REPORT.relative_to(ROOT_DIR)))
    return 0


# ---------------------------------------------------------------- main


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    cal = sub.add_parser("calibrate", help="write temp/dpd-example-calibration.md")
    cal.add_argument("--db", default=str(DEFAULT_DPD))
    app = sub.add_parser("applied", help="section a: re-evaluate the four commits")
    app.add_argument("--db", default=str(DEFAULT_DPD))
    pen = sub.add_parser("pending", help="section b: the three audits")
    pen.add_argument("--db", default=str(DEFAULT_DPD))
    sub.add_parser("report", help="write kamma/audit/scratch/dpd-example-reeval.md")
    args = ap.parse_args()
    if args.cmd == "report":
        return run_report()
    if args.cmd == "pending":
        return run_pending(Path(args.db))
    if args.cmd == "calibrate":
        return run_calibrate(Path(args.db))
    if args.cmd == "applied":
        return run_applied(Path(args.db))
    return 2


if __name__ == "__main__":
    sys.exit(main())
