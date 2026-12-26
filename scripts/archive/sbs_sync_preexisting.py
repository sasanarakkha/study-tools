"""Gather and render the SBS-vs-page findings of the per and sutta pages as a RULE/JUDGE proposals file for the owner (thread 20261128_sbs_sync_preexisting).

Adapted from ../../dpd-pali-courses/kamma/audit/scratch/sbs_preexisting.py (one-time; not kept in sync)

Run from the repo root: `uv run python scripts/sbs_sync_preexisting.py gather`, then `render`, `apply [--apply]` and `final`.
"""

import argparse
import contextlib
import difflib
import io
import json
import re
import sqlite3
import subprocess
import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

from kamma.edits.scripts import sbs_sync
from kamma.edits.scripts.sbs_sync import Sentence
from scripts.sbs_check import (
    build_sentences,
    check_per,
    check_sutta,
    db_sources_without_page,
    load_index,
    page_chants,
    page_files,
)
from scripts.verify_key import CITATION_LINE
from tools.printer import printer as pr

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "per": Path("docs/6-pali-class/sbs-per-analysis"),
    "sutta": Path("docs/6-pali-class/suttas"),
}
SCRATCH = ROOT / "kamma/audit/scratch"
OUT_JSON = SCRATCH / "sbs-sync-study-proposals.json"
OUT_MD = SCRATCH / "sbs-sync-study-proposals.md"
OUT_UNMATCHED = SCRATCH / "sbs-sync-study-unmatched.json"
OUT_LOG = SCRATCH / "sbs-sync-study-apply.log"
BACKUP_DIR = ROOT / "kamma/edits/backups"
EPUB_JSON = SCRATCH / "epub-proposals.json"
HANDOFF3_JSON = SCRATCH / "dpd-example-applied-for-sbs.json"
AUDITS = {
    "per": ROOT / "kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md",
    "sutta": ROOT / "kamma/audit/sutta-audit/sutta-audit.md",
}
KINDS = [
    "PALI",
    "POS",
    "ORPHAN",
    "NO-SBS",
    "META",
    "CARD",
]  # CARD: new card for a table id (owner round 5, decide script)
PER_COLS = (
    ("sbs_example_1", "sbs_chant_pali_1"),
    ("sbs_example_2", "sbs_chant_pali_2"),
)
PP_POS = {"pp", "ptp", "prp"}
DPD_FLAG = "DPD example = this sentence"
POS_MSG = re.compile(r"id (\d+) .*? \| dpd (\S+) vs key '(.*?)' \((.*?)\)")

Record = dict[str, Any]


# ---------------------------------------------------------------- RULE tests


def letters(text: str) -> str:
    """Letters only of a Pāli text: NFC, lower case, `ṁ` as `ṃ`, no tags or footnote marks."""
    text = unicodedata.normalize("NFC", re.sub(r"\[\^\w+\]|<[^>]+>", "", text))
    text = text.lower().replace("ṁ", "ṃ")
    return "".join(c for c in text if c.isalpha())


def same_letters(page_text: str, db_texts: list[str]) -> bool:
    """True when every DB text has the page's letters (spacing, hyphens and punctuation aside)."""
    return bool(db_texts) and all(letters(d) == letters(page_text) for d in db_texts)


def epub_leave_items(
    cells: dict[str, str], epub: dict[str, list[dict[str, Any]]]
) -> list[str]:
    """Epub item ids that gave every (id, column) cell a `leave` while the DB still holds that item's `old`; [] if any cell lacks one."""
    found: list[str] = []
    for cell, value in cells.items():
        item = next(
            (
                i
                for i in epub.get(cell, [])
                if i.get("verdict") == "leave" and i.get("old") == value
            ),
            None,
        )
        if item is None:
            return []
        found.append(item["id"])
    return found


def pos_rule(dpd_pos: str, text_pos: str) -> str:
    """Name of the no-conflict POS pair, or "". The list is the courses thread's (sbs_preexisting.py); sbs_sync.pos_ok is not changed."""
    tokens = set(re.findall(r"[a-z]+", text_pos.lower()))
    if dpd_pos in PP_POS and "adj" in tokens:
        return f"DPD {dpd_pos}, text adj"
    if "sandhi" in tokens:
        return "text POS is sandhi"
    if dpd_pos == "adj" and {"ind", "adv"} <= tokens:
        return "text ind adv, DPD adj"
    return ""


# ---------------------------------------------------------------- audit rows


@dataclass
class AuditRow:
    """A table row of an audit file that can point at a page sentence."""

    line: int  # line of the row in the audit file
    loc: str  # its Location cell ("" when the page comes from the section heading)
    ctx_page: str  # file name from the section heading above the row
    excerpts: list[str] = field(default_factory=list)
    text: str = ""
    line_cell: str = ""  # the Line cell of a per-chant table, else ""


def split_cells(raw: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", raw.strip().strip("|"))]


def is_separator(raw: str) -> bool:
    return bool(re.fullmatch(r"\|[\s:|-]+\|?", raw.strip()))


def norm_excerpt(text: str) -> str:
    """Text for excerpt matching: NFC, `\\|` and `¦` as `|`, no space around pipes, outer pipes dropped."""
    text = unicodedata.normalize("NFC", text).replace("¦", "|").replace("\\|", "|")
    text = re.sub(r"\s*\|\s*", "|", text)
    return re.sub(r"\s+", " ", text).strip().strip("|").strip()


def excerpts_of(cell: str) -> list[str]:
    """Backtick excerpts of a cell, split at ellipses, at least 2 characters."""
    out: list[str] = []
    for snip in re.findall(r"`([^`]+)`", cell):
        for frag in re.split(r"…|\.\.\.", snip):
            f = norm_excerpt(frag)
            if len(f) >= 2:
                out.append(f)
    return out


def parse_audit(path: Path) -> list[AuditRow]:
    """Rows of the `Location | …` tables and of the per-chant `ID | Line | Word | …` tables (page from the section heading)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: list[AuditRow] = []
    ctx = ""
    header: list[str] | None = None
    for no, raw in enumerate(lines, start=1):
        if not raw.startswith("|"):
            header = None
            heading = re.match(r"^`([\w.-]+\.md)`", raw)
            if heading:
                ctx = heading.group(1)
            elif raw.startswith("## "):
                ctx = ""
            continue
        nxt = lines[no] if no < len(lines) else ""
        if header is None and is_separator(nxt):
            header = split_cells(raw)
            continue
        if is_separator(raw) or header is None:
            continue
        cells = split_cells(raw)
        if header[0] == "Location" and len(cells) > 1:
            rows.append(AuditRow(no, cells[0], "", excerpts_of(cells[1]), raw[:220]))
        elif header[:2] == ["ID", "Line"] and len(cells) > 2:
            rows.append(
                AuditRow(no, "", ctx, excerpts_of(cells[2]), raw[:220], cells[1])
            )
    return rows


def page_aliases(page: Path) -> list[str]:
    """Names a Location cell can use for a page: stem, file name, `mn107` for `mn-107-…`."""
    out = [page.stem, page.name]
    m = re.match(r"mn-(\d+)-", page.stem)
    if m:
        out.append(f"mn{m.group(1)}")
    return out


def names_page(row: AuditRow, page: Path) -> bool:
    if row.ctx_page:
        return row.ctx_page == page.name
    return any(
        re.search(rf"(?<![\w-]){re.escape(a)}(?![\w-])", row.loc)
        for a in page_aliases(page)
    )


def sentence_starts(lines: list[str], sentences: list[Sentence]) -> list[int]:
    """1-based first line of each sentence's block: the text above its table, up to a heading, table, rule, bold line or citation."""
    starts: list[int] = []
    for s in sentences:
        top = s.line
        while top > 1 and lines[top - 2].startswith("|"):
            top -= 1
        start = top
        for k in range(top - 2, -1, -1):
            text = lines[k].strip()
            if not text:
                continue
            if (
                text.startswith(("#", "|", "---"))
                or re.match(r"^\*\*.*\*\*\s*$", text)
                or CITATION_LINE.match(text)
            ):
                break
            start = k + 1
        starts.append(start)
    return starts


def sentence_spans(
    lines: list[str], sentences: list[Sentence]
) -> list[tuple[int, int]]:
    """(first, last) 1-based line of each sentence: from its block to the line before the next sentence's block, so continuation tables and the bold translation are inside."""
    starts = sentence_starts(lines, sentences)
    spans: list[tuple[int, int]] = []
    for i, start in enumerate(starts):
        end = starts[i + 1] - 1 if i + 1 < len(starts) else len(lines)
        while end > start and not lines[end - 1].strip():
            end -= 1
        spans.append((start, end))
    return spans


def span_text(lines: list[str], span: tuple[int, int]) -> str:
    return "\n".join(norm_excerpt(x) for x in lines[span[0] - 1 : span[1]])


def cited_line(row: AuditRow, page: Path) -> int | None:
    """The line the row cites for the page (first number after `alias:`, or its Line cell), else None."""
    if row.line_cell:
        m = re.match(r"\d+", row.line_cell)
        return int(m.group()) if m else None
    for a in page_aliases(page):
        m = re.search(rf"(?<![\w-]){re.escape(a)}:(\d+)", row.loc)
        if m:
            return int(m.group(1))
    return None


def excerpt_lines(excerpt: str, lines: list[str]) -> list[int]:
    """1-based page lines holding the excerpt as a whole token (a trailing hyphen or pipe needs no boundary)."""
    tail = "" if re.match(r"\W", excerpt[-1]) else r"(?!\w)"
    pattern = re.compile(r"(?<!\w)" + re.escape(excerpt) + tail)
    return [i for i, x in enumerate(lines, start=1) if pattern.search(norm_excerpt(x))]


def link_page(
    rows: list[AuditRow],
    page: Path,
    lines: list[str],
    spans: list[tuple[int, int]],
    group: str,
) -> tuple[dict[int, list[dict[str, Any]]], list[dict[str, Any]]]:
    """(sentence index -> audit rows linked to it, audit rows that name the page but match nowhere on it).

    A row is linked by its excerpts, never by its Location line (stale). An excerpt that occurs on several lines counts at the line nearest the cited one.
    """
    links: dict[int, list[dict[str, Any]]] = {}
    unmatched: list[dict[str, Any]] = []
    for r in rows:
        if not names_page(r, page):
            continue
        cited = cited_line(r, page)
        picked: dict[int, str] = {}
        for e in r.excerpts:
            hits = excerpt_lines(e, lines)
            if hits and cited is not None:
                near = min(hits, key=lambda n, c=cited: abs(n - c))
                hits = [near]
            for n in hits:
                picked.setdefault(n, e)
        if not picked:
            unmatched.append(
                {
                    "audit": group,
                    "line": r.line,
                    "page": str(page),
                    "loc": r.loc or r.ctx_page,
                    "text": r.text,
                }
            )
            continue
        for i, (first, last) in enumerate(spans):
            hit = next(
                (e for n, e in sorted(picked.items()) if first <= n <= last), None
            )
            if hit is not None:
                links.setdefault(i, []).append(
                    {
                        "audit": group,
                        "line": r.line,
                        "loc": r.loc or r.ctx_page,
                        "excerpt": hit,
                        "text": r.text,
                    }
                )
    return links, unmatched


# ---------------------------------------------------------------- gather


def one_line(text: str, n: int = 200) -> str:
    return " / ".join(text.splitlines())[:n]


def db_cells(
    con: sqlite3.Connection, group: str, ids: list[int], chants: set[str]
) -> dict[str, str]:
    """`"<id> <column>"` -> example text for each id (per: only the sbs_1/sbs_2 column whose chant is on the page)."""
    out: dict[str, str] = {}
    for hid in ids:
        if group == "per":
            for ex, chant in PER_COLS:
                r = con.execute(
                    f"select {ex}, {chant} from sbs where id = ?", (hid,)
                ).fetchone()
                if r and r[0] and r[1] in chants:
                    out[f"{hid} {ex}"] = r[0]
        else:
            r = con.execute(
                "select discourses_example from sbs where id = ?", (hid,)
            ).fetchone()
            if r and r[0]:
                out[f"{hid} discourses_example"] = r[0]
    return out


def fold_key(text: str) -> str:
    """Letters only with `ṃ ṅ ñ m` folded together, to see through the sandhi nasal spellings."""
    return re.sub("[ṃṅñ]", "m", letters(text))


def closest(db_text: str, sentences: list[Sentence]) -> tuple[str, str]:
    """(closest page sentence note, convention? hint) for an ORPHAN's SBS text."""
    if not sentences:
        return "no page sentence", ""
    key = sbs_sync.norm(db_text)
    best = max(
        sentences,
        key=lambda s: difflib.SequenceMatcher(None, key, sbs_sync.norm(s.pali)).ratio(),
    )
    ratio = difflib.SequenceMatcher(None, key, sbs_sync.norm(best.pali)).ratio()
    note = f"closest page line {best.line} ratio {ratio:.2f}: {one_line(best.pali)}"
    mine = fold_key(db_text)
    hint = ""
    for s in sentences:
        theirs = fold_key(s.pali)
        if min(len(mine), len(theirs)) >= 6 and (mine in theirs or theirs in mine):
            hint = f"convention? the letters of line {s.line} contain or are contained in the SBS text"
            break
    return note, hint


def lookup(bold: str, sentence: str, cache: dict[tuple[str, str], str]) -> str:
    """Stdout of dpd_lookup.py for a bold word in its sentence."""
    if not bold:
        return ""
    sentence = " ".join(sentence.split())
    if (bold, sentence) not in cache:
        out = subprocess.run(
            [
                sys.executable,
                "kamma/edits/scripts/dpd_lookup.py",
                bold,
                "--sentence",
                sentence,
            ],
            capture_output=True,
            text=True,
            cwd=ROOT,
        )
        cache[(bold, sentence)] = (out.stdout.strip() or out.stderr.strip())[:1200]
    return cache[(bold, sentence)]


def load_epub() -> dict[str, list[dict[str, Any]]]:
    """Epub-thread items about SBS cells, by `"<id> <column>"`."""
    data = json.loads(EPUB_JSON.read_text(encoding="utf-8"))
    out: dict[str, list[dict[str, Any]]] = {}
    for item in data["items"]:
        if item["kind"].startswith("SBS-") and " " in item["location"]:
            out.setdefault(item["location"], []).append(item)
    return out


@dataclass
class PageCtx:
    """What the records of one page need."""

    group: str
    path: Path
    lines: list[str]
    sentences: list[Sentence]
    spans: list[tuple[int, int]]
    chants: set[str]
    links: dict[int, list[dict[str, Any]]] = field(default_factory=dict)


def new_record(ctx: PageCtx, kind: str, ids: str, msg: str) -> Record:
    m = re.match(re.escape(str(ctx.path)) + r":(\d+) ", msg)
    line = int(m.group(1)) if m else 0
    return {
        "n": 0,
        "group": ctx.group,
        "kind": kind,
        "page": str(ctx.path),
        "line": line,
        "ids": ids,
        "page_text": "",
        "db_texts": {},
        "dpd_example_flag": DPD_FLAG in msg,
        "audit_rows": [],
        "precedent": "",
        "evidence": "",
        "class": "JUDGE",
        "verdict": "",
        "reason": "",
        "commands": [],
        "text_edit": None,
        "owner": "",
        "msg": msg,
    }


def make_record(
    con: sqlite3.Connection,
    issue: sbs_sync.Issue,
    ctx: PageCtx,
    epub: dict[str, list[dict[str, Any]]],
    handoff3: list[dict[str, Any]],
    cache: dict[tuple[str, str], str],
) -> Record:
    rec = new_record(ctx, issue.kind, issue.ids, issue.msg)
    by_line = {s.line: i for i, s in enumerate(ctx.sentences)}
    idx = by_line.get(rec["line"])
    sentence = ctx.sentences[idx] if idx is not None else None
    text = ""
    if sentence is not None and idx is not None:
        rec["page_text"] = sentence.pali
        text = span_text(ctx.lines, ctx.spans[idx])
        rec["span"] = list(ctx.spans[idx])
        rec["audit_rows"] = ctx.links.get(idx, [])
        rec["handoff3"] = [
            h
            for h in handoff3
            if h["file"] == str(ctx.path)
            and (norm_excerpt(h["old"]) in text or norm_excerpt(h["new"]) in text)
        ]
    ids = (
        [int(x) for x in issue.ids.split(",")]
        if issue.kind in ("PALI", "ORPHAN")
        else []
    )
    rule = ""
    if issue.kind == "PALI" and sentence is not None:
        rec["db_texts"] = db_cells(con, ctx.group, ids, ctx.chants)
        values = list(rec["db_texts"].values())
        if same_letters(sentence.pali, values):
            rule = "SBS spelling convention: same letters, only spacing, hyphens or punctuation differ"
        else:
            found = epub_leave_items(rec["db_texts"], epub)
            if found:
                rec["precedent"] = ",".join(found)
                rule = f"epub thread left this SBS spelling ({rec['precedent']}); the DB still holds that value"
    elif issue.kind == "POS":
        m = POS_MSG.search(issue.msg)
        dpd_pos, text_pos, bold = (
            (m.group(2), m.group(3), m.group(4)) if m else ("", "", "")
        )
        rec["dpd_pos"], rec["text_pos"], rec["bold"] = dpd_pos, text_pos, bold
        hid = int(issue.ids)
        rec["db_texts"] = db_cells(con, ctx.group, [hid], ctx.chants)
        name = pos_rule(dpd_pos, text_pos)
        if name and not rec["dpd_example_flag"]:
            rule = f"no conflict: {name}"
    elif issue.kind == "ORPHAN":
        rec["db_texts"] = db_cells(con, ctx.group, ids, ctx.chants)
        first = next(iter(rec["db_texts"].values()), "")
        note, hint = closest(first, ctx.sentences)
        rec["evidence"] = f"{note}; {hint}" if hint else note
        rec["convention"] = bool(hint)
    if rule and rec["audit_rows"]:
        rec["evidence"] = f"would be RULE ({rule}) but audit rows are linked"
        rule = ""
    if rule:
        rec["class"], rec["verdict"], rec["reason"] = "RULE", "leave", rule
    elif issue.kind == "POS":
        rec["evidence"] = lookup(rec["bold"], rec["page_text"], cache)
    if rec.get("handoff3"):
        notes = "; ".join(
            f"handoff-3 {h['verdict']}: {h['word']} {h['change']} (text re-judged, right)"
            for h in rec["handoff3"]
        )
        rec["evidence"] = f"{rec['evidence']}\n{notes}".strip()
    return rec


def meta_record(issue: sbs_sync.Issue, group: str, path: Path) -> Record:
    ctx = PageCtx(group, path, [], [], [], set())
    rec = new_record(ctx, "META", issue.ids, issue.msg)
    rec["evidence"] = issue.msg
    return rec


def gather() -> tuple[list[Record], list[dict[str, Any]], dict[str, int]]:
    """Every checker issue of both folders as a record; also the unmatched audit rows and some counters."""
    db = Path(sbs_sync.DB)
    con = sbs_sync.connect(write=False)
    index = load_index(db.parent / "shared_data/sbs_csvs/sbs_index.csv")
    epub = load_epub()
    handoff3 = json.loads(HANDOFF3_JSON.read_text(encoding="utf-8"))
    audits = {g: parse_audit(p) for g, p in AUDITS.items()}
    cache: dict[tuple[str, str], str] = {}
    records: list[Record] = []
    unmatched: list[dict[str, Any]] = []
    linked: set[tuple[str, int]] = set()
    cited: set[str] = set()
    for group in ("per", "sutta"):
        for page in page_files(PAGES[group]):
            text = page.read_text(encoding="utf-8")
            lines = text.splitlines()
            unmatched += link_page(audits[group], page, lines, [], group)[1]
            if group == "per":
                issues, _, skip = check_per(con, page, text, index)
                chants = {c["pali_chant"] for c in page_chants(index, page)}
            else:
                issues, sources, skip = check_sutta(con, page, text)
                chants = set()
                cited.update(sources)
            if skip:
                continue
            sentences, _ = build_sentences(text, str(page), group)
            spans = sentence_spans(lines, sentences)
            ctx = PageCtx(group, page, lines, sentences, spans, chants)
            ctx.links, _ = link_page(audits[group], page, lines, spans, group)
            for issue in issues:
                if issue.kind == "META":
                    rec = meta_record(issue, group, page)
                else:
                    rec = make_record(con, issue, ctx, epub, handoff3, cache)
                linked.update((r["audit"], r["line"]) for r in rec["audit_rows"])
                records.append(rec)
    for issue in db_sources_without_page(con, cited):
        records.append(meta_record(issue, "sutta", Path("DB")))
    for n, rec in enumerate(records, start=1):
        rec["n"] = n
    stats = {
        "precedent": sum(1 for r in records if r["precedent"] and r["class"] == "RULE"),
        "linked_rows": len(linked),
        "unmatched_rows": len(unmatched),
    }
    return records, unmatched, stats


# ---------------------------------------------------------------- render


def cell(text: str, n: int = 170) -> str:
    return one_line(text, n).replace("|", "\\|")


def where(rec: Record) -> str:
    page = rec["page"].replace("docs/6-pali-class/", "")
    return f"{page}:{rec['line']}" if rec["line"] else page


def command_change(rec: Record) -> str:
    """Show each write of a record: `set` as old and new value, others as the command."""
    parts: list[str] = []
    for cmd in rec["commands"]:
        if cmd[0] != "set":
            parts.append("`" + " ".join(cmd) + "`")
            continue
        for assign in cmd[2:]:
            col, _, new = assign.partition("=")
            old = rec["db_texts"].get(f"{cmd[1]} {col}")
            before = f"~~{old}~~ " if old else ""
            parts.append(f"{cmd[1]} {col}: {before}**{new}**")
    return "; ".join(parts)


def change(rec: Record) -> str:
    if rec["commands"]:
        return command_change(rec)
    kind = rec["kind"]
    if kind == "PALI":
        db = " ⁄ ".join(rec["db_texts"].values())
        return f"page: {rec['page_text']} ⁄ db: {db}"
    if kind == "POS":
        flag = " (DPD example)" if rec["dpd_example_flag"] else ""
        return (
            f"{rec['bold']}: DPD `{rec['dpd_pos']}` vs text `{rec['text_pos']}`{flag}"
        )
    if kind == "ORPHAN":
        db = next(iter(rec["db_texts"].values()), "")
        return f"{db} — {rec['evidence']}"
    if kind == "NO-SBS":
        return rec["page_text"]
    return rec["msg"].split(" | ", 1)[-1]


def render(records: list[Record], unmatched: list[dict[str, Any]]) -> str:
    out = ["# SBS ↔ per and sutta pages: pre-existing differences", ""]
    out += [
        "| Group | Kind | RULE | JUDGE | Total |",
        "| --- | --- | --- | --- | --- |",
    ]
    for g in ("per", "sutta"):
        for k in KINDS:
            sub = [r for r in records if r["group"] == g and r["kind"] == k]
            rule = sum(r["class"] == "RULE" for r in sub)
            out.append(f"| {g} | {k} | {rule} | {len(sub) - rule} | {len(sub)} |")
    out.append("")
    for g in ("per", "sutta"):
        for k in KINDS:
            for cls in ("RULE", "JUDGE"):
                rows = [
                    r
                    for r in records
                    if r["group"] == g and r["kind"] == k and r["class"] == cls
                ]
                if not rows:
                    continue
                out += [f"## {g} {k} — {cls} ({len(rows)})", ""]
                out.append(
                    "| # | Location | Ids | Change | Audit rows | Verdict | Reason | Owner |"
                )
                out.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
                for r in rows:
                    audit = "; ".join(a["loc"] for a in r["audit_rows"])
                    cols = (
                        r["n"],
                        where(r),
                        r["ids"],
                        change(r),
                        audit,
                        r["verdict"],
                        r["reason"],
                        r["owner"],
                    )
                    shown = [cell(str(x)) for x in cols]
                    shown[3] = cell(str(cols[3]), 700 if r["commands"] else 170)
                    out.append("| " + " | ".join(shown) + " |")
                out.append("")
    if unmatched:
        out += [
            f"## Audit rows that name a page but match nowhere on it ({len(unmatched)})",
            "",
            "| Id | Audit | Audit line | Page | Location |",
            "| --- | --- | --- | --- | --- |",
        ]
        for i, u in enumerate(unmatched, start=1):
            cols = (f"U{i}", u["audit"], u["line"], u["page"], u["loc"])
            out.append("| " + " | ".join(cell(str(x)) for x in cols) + " |")
        out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- apply

EXAMPLE_GROUP = {
    "sbs_example_1": "sbs_1",
    "sbs_example_2": "sbs_2",
    "discourses_example": "discourses",
}


def backup_path() -> Path:
    return BACKUP_DIR / f"{date.today().isoformat()}-sbs-sync-preexisting.json"


def op_ids(op: list[str]) -> list[int]:
    """The sbs ids a command writes (a move writes both ends)."""
    if op[0] == "move":
        return [int(op[1]), int(op[2])]
    return [int(op[1])]


def fetch_rows(con: sqlite3.Connection, ids: list[int]) -> list[dict[str, Any]]:
    marks = ",".join("?" * len(ids))
    cur = con.execute(f"select * from sbs where id in ({marks}) order by id", ids)
    names = [d[0] for d in cur.description]
    return [dict(zip(names, r)) for r in cur]


def write_backup(rows: list[dict[str, Any]], path: Path) -> None:
    """Write the rows in the list-of-dicts form `sbs_sync.py restore` reads; never overwrite."""
    if path.exists():
        raise SystemExit(f"backup exists, refusing to overwrite: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


def run_sync(argv: list[str]) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = sbs_sync.main(argv)
    return code, buf.getvalue()


def sweep_targets(
    ops: list[list[str]], before: dict[int, dict[str, Any]]
) -> list[tuple[str, str, str]]:
    """(old example, group, old source) of every example the commands change or remove."""
    out: dict[tuple[str, str, str], None] = {}
    for op in ops:
        found: tuple[int, str] | None = None
        if op[0] == "set":
            for pair in op[2:]:
                col = pair.partition("=")[0]
                if col in EXAMPLE_GROUP:
                    found = (int(op[1]), EXAMPLE_GROUP[col])
        elif op[0] in ("clear", "move"):
            found = (int(op[1]), op[op.index("--group") + 1])
        if found is None or found[0] not in before:
            continue
        hid, group = found
        row = before[hid]
        old = str(row[sbs_sync.ex_col(group)])
        if old:
            out[(old, group, str(row[sbs_sync.GROUPS[group][0]]))] = None
    return list(out)


def cmd_apply(args: argparse.Namespace) -> None:
    write: bool = args.apply
    records = [
        r
        for r in json.loads(OUT_JSON.read_text(encoding="utf-8"))
        if r["owner"] != "no" and r["commands"]
    ]
    records.sort(key=lambda r: r["n"])
    ops = [op for r in records for op in r["commands"]]
    created = {int(op[1]) for op in ops if op[0] == "create"}
    touched = sorted({i for op in ops for i in op_ids(op)} - created)
    ro = sbs_sync.connect(False)
    before_rows = fetch_rows(ro, touched)
    before = {r["id"]: r for r in before_rows}
    log = [
        f"# {'APPLY' if write else 'DRY RUN'} {date.today().isoformat()}: "
        f"{len(records)} records, {len(ops)} commands, {len(created)} created ids",
        f"# no backup entry for the {len(created)} created ids; restoring them means "
        "deleting those sbs rows",
    ]
    no_row = [i for i in touched if i not in before]
    log.append(
        f"# ids with no sbs row before the run (restore = clear their group): {no_row}"
    )
    pr.green_tmr(f"{'apply' if write else 'dry run'}: {len(ops)} commands")
    if write:
        write_backup(before_rows, backup_path())
        log.append(f"# backup: {backup_path()} ({len(before_rows)} rows)")
    failures: list[str] = []
    wcon = sbs_sync.connect(True) if write else None
    for op in ops:
        line = " ".join(op)
        if op[0] == "create":
            if wcon is not None:
                wcon.execute(sbs_sync._insert_blank_sql(wcon), (int(op[1]),))
                wcon.commit()
            log.append(
                f"$ {line}\n-- {'created' if write else 'dry run: would create'}"
            )
            continue
        if not write and set(op_ids(op)) & created:
            log.append(f"$ {line}\n-- dry run: skipped, the sbs row does not exist yet")
            continue
        argv = [*op, "--apply"] if write else list(op)
        code, out = run_sync(argv)
        log.append(f"$ {line}\n{out.rstrip()}")
        if code != 0 or "!!" in out:
            failures.append(line)
            if write:
                break
    mismatches: list[str] = []
    sweep_hits: list[str] = []
    if write and not failures:
        rw = sbs_sync.connect(False)
        for op in ops:
            if op[0] != "set":
                continue
            for pair in op[2:]:
                col, _, val = pair.partition("=")
                want = sbs_sync._coerce(col, val.replace("\\n", "\n"))
                got = rw.execute(
                    f"select {col} from sbs where id = ?", (int(op[1]),)
                ).fetchone()
                if got is None or got[0] != want:
                    mismatches.append(f"{op[1]} {col}: {got!r} != {want!r}")
        for old, group, src in sweep_targets(ops, before):
            argv = ["find", old, "--group", group]
            if src:
                argv += ["--source", src]
            _, out = run_sync(argv)
            hits = out.rstrip().splitlines()[-1]
            log.append(f"$ find {old[:60]!r} --group {group} --source {src!r}\n{out}")
            if not hits.startswith("-- 0 "):
                sweep_hits.append(f"{group} {src}: {old[:70]} ({hits})")
        log.append(f"# re-check mismatches: {len(mismatches)}")
        log.append(f"# sweep: {len(sweep_hits)} targets with hits")
    OUT_LOG.write_text("\n".join(log) + "\n", encoding="utf-8")
    if failures or mismatches:
        pr.no(f"{len(failures)} failed commands, {len(mismatches)} mismatches")
        for f in failures + mismatches:
            pr.amber(f)
        raise SystemExit(1)
    pr.yes(f"{len(ops)} commands")
    pr.white(f"log: {OUT_LOG.relative_to(ROOT)}")
    if write:
        pr.white(f"backup: {backup_path().relative_to(ROOT)} ({len(before_rows)} rows)")
        pr.white(
            f"re-check mismatches: {len(mismatches)}; sweep hits: {len(sweep_hits)}"
        )
        for h in sweep_hits:
            pr.amber(h)


# ---------------------------------------------------------------- final

FINAL_HEAD = "## Final counts"
DPD_DB_DIR = ROOT.parent.parent / "dpd-db"
DISCOURSES_CHECK = (
    "from db.db_helpers import get_db_session; "
    "from tools.paths import ProjectPaths; "
    "from db_tests.sbs_consistency_tests import check_discourses_source_full; "
    "r = check_discourses_source_full(get_db_session(ProjectPaths().dpd_db_path)); "
    "print(r[0], r[2])"
)


def mapped_to(rec: Record, saved: list[Record]) -> str:
    """The saved record that accounts for a remaining issue, as 'n verdict', or ''."""
    if rec["class"] == "RULE":
        return f"RULE: {rec['reason'][:40]}"  # same test as gather, on the current DB
    for s in saved:
        if (
            rec["evidence"].startswith("would be RULE")
            and s["kind"] == rec["kind"]
            and s["group"] == rec["group"]
            and s["page"] == rec["page"]
            and s["ids"] == rec["ids"]
            and s["commands"]
        ):  # the sync was applied; only a spelling-convention difference is left
            return f"#{s['n']} applied, spacing-only residual"
        if (
            rec["kind"] == "NO-SBS"
            and s["kind"] == "NO-SBS"
            and s["verdict"] == "gap"
            and s["group"] == rec["group"]
            and s["page"] == rec["page"]
            and rec["page_text"]
            and s["page_text"] == rec["page_text"]
        ):  # the line moved when the page got new lines
            return f"#{s['n']} gap"
        if (
            rec["kind"] == "ORPHAN"
            and s["kind"] == "ORPHAN"
            and s["group"] == rec["group"]
            and s["ids"] == rec["ids"]
            and "re-sourced" in s["reason"]
        ):  # the card now cites the sutta of this page (owner round 3)
            return f"#{s['n']} re-source"
        same = (
            s["group"] == rec["group"]
            and s["page"] == rec["page"]
            and s["ids"] == rec["ids"]
        )
        if s["kind"] == rec["kind"] and same:
            if (
                s["owner"] == "no"
                or s["verdict"] in ("leave", "gap")
                or s["reason"].startswith("check limitation:")
            ):
                return f"#{s['n']} {s['verdict']}"
        # a CARD record names the POS finding it causes (plan 2.3, 4.4)
        if (
            s["kind"] == "CARD"
            and rec["kind"] == "POS"
            and same
            and "the checker will show POS" in s["reason"]
        ):
            return f"#{s['n']} CARD"
    return ""


def cmd_final(_args: argparse.Namespace) -> None:
    saved = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    pr.green_tmr("re-running the checks")
    fresh, _, _ = gather()
    pr.yes(len(fresh))
    unmapped: list[str] = []
    counts = [
        "| Group | Kind | Remaining | Mapped | Unmapped |",
        "| --- | --- | --- | --- | --- |",
    ]
    for g in ("per", "sutta"):
        for k in KINDS:
            sub = [r for r in fresh if r["group"] == g and r["kind"] == k]
            if not sub:
                continue
            bad = [r for r in sub if not mapped_to(r, saved)]
            counts.append(
                f"| {g} | {k} | {len(sub)} | {len(sub) - len(bad)} | {len(bad)} |"
            )
            pr.white(f"{g:<6} {k:<7} {len(sub):>4}  unmapped {len(bad)}")
            unmapped += [f"{g} {k} {where(r)} ids {r['ids']}" for r in bad]
    pr.green_tmr("dpd-db check_discourses_source_full")
    out = subprocess.run(
        ["uv", "run", "python", "-c", DISCOURSES_CHECK],
        cwd=DPD_DB_DIR,
        capture_output=True,
        text=True,
        check=False,
    )
    result = out.stdout.strip().splitlines()[-1] if out.stdout.strip() else out.stderr
    if result == "discourses_source_full 0":
        pr.yes(result)
    else:
        pr.no(result)
        unmapped.append(f"check_discourses_source_full: {result}")
    for u in unmapped:
        pr.amber(u)
    text = OUT_MD.read_text(encoding="utf-8").split(f"\n{FINAL_HEAD}")[0].rstrip()
    lines = [f"{FINAL_HEAD} ({date.today().isoformat()})", "", *counts, ""]
    lines += [
        f"unmapped: {len(unmapped)}",
        f"check_discourses_source_full: {result}",
        "",
    ]
    lines += [f"- {u}" for u in unmapped]
    OUT_MD.write_text(text + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
    if unmapped:
        raise SystemExit(1)


# ---------------------------------------------------------------- commands


def cmd_gather(_: argparse.Namespace) -> None:
    pr.bip()
    pr.green_tmr("gathering findings of the per and sutta pages")
    records, unmatched, stats = gather()
    OUT_JSON.write_text(
        json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    OUT_UNMATCHED.write_text(
        json.dumps(unmatched, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    pr.yes(len(records))
    for g in ("per", "sutta"):
        for k in KINDS:
            sub = [r for r in records if r["group"] == g and r["kind"] == k]
            rule = sum(r["class"] == "RULE" for r in sub)
            pr.white(
                f"{g:<6} {k:<7} {len(sub):>4} (RULE {rule}, JUDGE {len(sub) - rule})"
            )
    pr.white(f"epub precedent hits (RULE): {stats['precedent']}")
    pr.white(
        f"audit rows linked: {stats['linked_rows']}, unmatched: {stats['unmatched_rows']}"
    )
    cmd_render(_)


def cmd_render(_: argparse.Namespace) -> None:
    records = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    unmatched = json.loads(OUT_UNMATCHED.read_text(encoding="utf-8"))
    OUT_MD.write_text(render(records, unmatched), encoding="utf-8")
    pr.white(f"wrote {OUT_MD.relative_to(ROOT)} ({len(records)} records)")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("gather", help="run the checks, write JSON and md").set_defaults(
        fn=cmd_gather
    )
    sub.add_parser("render", help="JSON to md").set_defaults(fn=cmd_render)
    sub.add_parser("final", help="re-run the checks, map each issue").set_defaults(
        fn=cmd_final
    )
    ap = sub.add_parser("apply", help="run the approved commands (dry run by default)")
    ap.add_argument("--apply", action="store_true", help="write to the DB")
    ap.set_defaults(fn=cmd_apply)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
