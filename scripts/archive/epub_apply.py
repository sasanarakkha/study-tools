"""One-time apply of the owner-approved epub alignment proposals: backup, then DB, sbs_index.csv, docs/ pages and the sbs-per audit (dry run unless --apply)."""

import argparse
import json
import re
import shutil
import sqlite3
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from rich.markup import escape

from kamma.edits.scripts import sbs_sync
from scripts.epub_check import AUDIT, INDEX, OFF_LIMITS, ROOT
from tools.printer import printer as pr

Row = dict[str, Any]
APPLIED = ("apply", "edit")  # verdicts whose final_edits are written
DELETE = "(delete this row)"
BACKUP_NAME = "2026-11-27-epub-sync"
BACKUP_DIR = ROOT / "kamma/edits/backups"

CHANT_ROW = re.compile(r"^\| ([A-Za-z0-9]+-\d+) \| (\d+) \|")
FRESH_ROW = re.compile(r"^\| ([\w.-]+\.md):([^|]*?) \|")
FILE_LINE = re.compile(r"^`([\w.-]+\.md)`")
LINE_TOKEN = re.compile(r"^(\d+)(?:([-–])(\d+))?$")


def read(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as fh:
        return fh.read()


def write(path: Path, text: str) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        fh.write(text)


# ---------- proposals ----------


def load_proposals(path: Path) -> tuple[list[Row], list[Row]]:
    """The items and the headword ops; refuses when an item has no verdict."""
    data = json.loads(path.read_text(encoding="utf-8"))
    items: list[Row] = data["items"]
    bad = [i["id"] for i in items if i.get("verdict") not in (*APPLIED, "leave")]
    if bad:
        raise SystemExit(f"items without a verdict: {', '.join(bad[:10])} ({len(bad)})")
    leaky = [i["id"] for i in items if i["verdict"] == "leave" and i["final_edits"]]
    if leaky:
        raise SystemExit(f"leave items with edits: {', '.join(leaky[:10])}")
    return items, data.get("headword_ops", [])


def applied(items: list[Row]) -> list[Row]:
    return [i for i in items if i["verdict"] in APPLIED]


def edits_of(items: list[Row], target: str) -> list[Row]:
    return [
        e for i in applied(items) for e in i["final_edits"] if e["target"] == target
    ]


# ---------- DB ----------


@dataclass
class DbPlan:
    before: dict[int, Row | None]
    after: dict[int, Row | None]
    created: list[int] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    sets: int = 0
    ops: int = 0


def blank_row(cols: list[str], hid: int) -> Row:
    """A new sbs row as sbs_sync's move creates it."""
    row: Row = {
        c: None if c == "sbs_index" else 0 if c in sbs_sync.INT_COLS else ""
        for c in cols
    }
    row["id"] = hid
    return row


def op_ids(ops: list[Row]) -> set[int]:
    ids: set[int] = set()
    for op in ops:
        ids |= {op[k] for k in ("id", "src", "dst", "copy_from") if k in op}
    return ids


def plan_db(con: sqlite3.Connection, edits: list[Row], ops: list[Row]) -> DbPlan:
    """Run the DB edits, then the headword ops, on copies of the touched rows."""
    cols = sbs_sync.cols_of(con)
    ids = {e["id"] for e in edits} | op_ids(ops)
    before: dict[int, Row | None] = {}
    for hid in sorted(ids):
        got = con.execute(
            f"select {', '.join(cols)} from sbs where id = ?", (hid,)
        ).fetchone()
        before[hid] = dict(zip(cols, got)) if got else None
    plan = DbPlan(before, {k: (dict(v) if v else None) for k, v in before.items()})
    after = plan.after

    def row_of(hid: int, what: str) -> Row | None:
        r = after.get(hid)
        if r is None:
            plan.errors.append(f"{what}: {hid} has no sbs row")
        return r

    def has_headword(hid: int) -> bool:
        return (
            con.execute("select 1 from dpd_headwords where id = ?", (hid,)).fetchone()
            is not None
        )

    def target_row(hid: int, group: str, what: str) -> Row | None:
        """The row to write a group into: created blank when missing; its group must be empty."""
        if not has_headword(hid):
            plan.errors.append(f"{what}: {hid} is not a headword")
            return None
        r = after.get(hid)
        if r is None:
            r = after[hid] = blank_row(cols, hid)
            plan.created.append(hid)
        if r[sbs_sync.ex_col(group)]:
            plan.errors.append(f"{what}: {hid} already has {group} data")
            return None
        return r

    def set_value(e: Row, what: str) -> None:
        col = e["column"]
        if col == "id" or col not in cols or col.startswith(OFF_LIMITS):
            plan.errors.append(f"{what}: column {col} is not writable")
            return
        r = row_of(e["id"], what)
        if r is None:
            return
        if r[col] != e["old"]:
            plan.errors.append(
                f"{what}: stale old value in {e['id']} {col}: {r[col]!r}"
            )
            return
        r[col] = e["new"]

    for e in edits:
        plan.sets += 1
        set_value(e, "db edit")
    for op in ops:
        plan.ops += 1
        what = f"{op['op']} {op.get('id', op.get('src'))}"
        if op["op"] == "set":
            set_value(op, what)
        elif op["op"] == "clear":
            r = row_of(op["id"], what)
            if r is not None:
                for c in sbs_sync.GROUPS[op["group"]]:
                    r[c] = 0 if c in sbs_sync.INT_COLS else ""
        elif op["op"] == "move":
            src_names, dst_names = (
                sbs_sync.GROUPS[op["src_group"]],
                sbs_sync.GROUPS[op["dst_group"]],
            )
            s = row_of(op["src"], what)
            if s is None or not s[sbs_sync.ex_col(op["src_group"])]:
                plan.errors.append(f"{what}: {op['src']} has no {op['src_group']} data")
                continue
            d = target_row(op["dst"], op["dst_group"], what)
            if d is None:
                continue
            for sc, dc in zip(src_names, dst_names):
                d[dc] = s[sc]
                s[sc] = 0 if sc in sbs_sync.INT_COLS else ""
        elif op["op"] == "add":
            s = row_of(op["copy_from"], what)
            d = target_row(op["id"], op["group"], what)
            if s is None or d is None:
                continue
            for c in sbs_sync.GROUPS[op["group"]]:
                d[c] = op.get(c, s[c])
        else:
            plan.errors.append(f"unknown headword op {op['op']}")
    return plan


def write_db(con: sqlite3.Connection, plan: DbPlan) -> int:
    """Write every changed row in one transaction; the number of rows written."""
    n = 0
    try:
        for hid, new in plan.after.items():
            old = plan.before[hid]
            if new is None or new == old:
                continue
            if old is None:
                cols = [c for c in new if c != "id"]
                con.execute(
                    f"insert into sbs (id, {', '.join(cols)}) values (?, {', '.join('?' * len(cols))})",
                    (hid, *(new[c] for c in cols)),
                )
            else:
                cols = [c for c in new if new[c] != old[c]]
                con.execute(
                    f"update sbs set {', '.join(f'{c} = ?' for c in cols)} where id = ?",
                    (*(new[c] for c in cols), hid),
                )
            n += 1
        con.commit()
    except Exception:
        con.rollback()
        raise
    return n


def backup(plan: DbPlan, index: Path, out_dir: Path) -> tuple[Path, Path]:
    """Every touched sbs row as JSON (sbs_sync.py restore reads it), and a copy of sbs_index.csv."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rows_file = out_dir / f"{BACKUP_NAME}.json"
    index_file = out_dir / f"{BACKUP_NAME}-sbs_index.csv"
    for p in (rows_file, index_file):
        if p.exists():
            raise SystemExit(f"{p} exists; refusing to overwrite a backup")
    rows = [r for r in plan.before.values() if r is not None]
    rows_file.write_text(
        json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    shutil.copyfile(index, index_file)
    if plan.created:
        (out_dir / f"{BACKUP_NAME}-created.json").write_text(
            json.dumps(plan.created), encoding="utf-8"
        )
    return rows_file, index_file


# ---------- sbs_index.csv ----------


def split_raw(line: str) -> list[str]:
    """Split a tab-separated line into raw fields, keeping tabs inside double quotes."""
    fields, cur, quoted = [], "", False
    for ch in line:
        if ch == '"':
            quoted = not quoted
        if ch == "\t" and not quoted:
            fields.append(cur)
            cur = ""
        else:
            cur += ch
    return [*fields, cur]


def unquote(raw: str) -> str:
    return (
        raw[1:-1].replace('""', '"')
        if raw.startswith('"') and raw.endswith('"')
        else raw
    )


def quote_like(raw: str, value: str) -> str:
    """The value in the quoting style of the raw field it replaces."""
    if raw.startswith('"') or any(c in value for c in '"\t\n'):
        return '"' + value.replace('"', '""') + '"'
    return value


def plan_index(text: str, edits: list[Row]) -> tuple[str, list[str]]:
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(eol)
    header = split_raw(lines[0])
    errors: list[str] = []
    for e in edits:
        if e["column"] not in header:
            errors.append(f"index: no column {e['column']}")
            continue
        col = header.index(e["column"])
        hits = [
            n for n, ln in enumerate(lines[1:], 1) if split_raw(ln)[0] == str(e["row"])
        ]
        if len(hits) != 1:
            errors.append(f"index row {e['row']}: found {len(hits)} times")
            continue
        fields = split_raw(lines[hits[0]])
        if unquote(fields[col]) != e["old"]:
            errors.append(
                f"index row {e['row']} {e['column']}: stale old value {fields[col]!r}"
            )
            continue
        fields[col] = quote_like(fields[col], e["new"])
        lines[hits[0]] = "\t".join(fields)
    return eol.join(lines), errors


# ---------- docs/ pages ----------


@dataclass
class PagePlan:
    text: str
    new_pos: list[int | None]  # original line n → its new line number (None: deleted)
    delta: int


def plan_page(
    text: str, edits: list[Row], name: str
) -> tuple[PagePlan | None, list[str]]:
    """Exact old-string replacement on original line numbers; deleted or inserted lines are mapped."""
    lines = text.split("\n")
    cur: list[str | None] = list(lines)
    touched: dict[int, list[Row]] = {}
    errors: list[str] = []
    for e in edits:
        n = e["line"]
        if not 1 <= n <= len(lines):
            errors.append(f"{name}:{n}: no such line")
            continue
        touched.setdefault(n, []).append(e)
    for n, es in touched.items():
        for e in es:
            line = cur[n - 1]
            if line is None:
                errors.append(f"{name}:{n}: edited after its deletion")
            elif e["new"] == DELETE:
                if len(es) > 1 or line.strip() != e["old"].strip():
                    errors.append(
                        f"{name}:{n}: delete does not match the line: {line!r}"
                    )
                else:
                    cur[n - 1] = None
            elif e["old"] not in line:
                errors.append(f"{name}:{n}: stale old text {e['old'][:60]!r}")
            elif line.count(e["old"]) > 1:
                errors.append(
                    f"{name}:{n}: old text occurs {line.count(e['old'])} times"
                )
            else:
                cur[n - 1] = line.replace(e["old"], e["new"], 1)
    if errors:
        return None, errors
    out: list[str] = []
    pos: list[int | None] = []
    for line in cur:
        if line is None:
            pos.append(None)
            continue
        pos.append(len(out) + 1)
        out.extend(line.split("\n"))
    deleted = sum(1 for x in cur if x is None)
    inserted = sum(x.count("\n") for x in cur if x is not None)
    if len(out) != len(lines) - deleted + inserted:
        return None, [f"{name}: line count {len(out)} differs from the expected change"]
    return PagePlan("\n".join(out), pos, len(out) - len(lines)), []


# ---------- audit ----------


@dataclass
class AuditRow:
    idx: int  # 0-based line index
    kind: str  # chant | fresh
    key: str | None  # the ID of a chant row
    file: str


def parse_audit(lines: list[str]) -> list[AuditRow]:
    rows: list[AuditRow] = []
    cur: str | None = None
    for i, line in enumerate(lines):
        if line.startswith("## "):
            cur = None
        elif m := FILE_LINE.match(line):
            cur = m.group(1)
        elif (m := CHANT_ROW.match(line)) and cur:
            rows.append(AuditRow(i, "chant", m.group(1), cur))
        elif m := FRESH_ROW.match(line):
            rows.append(AuditRow(i, "fresh", None, m.group(1)))
    return rows


@dataclass
class AuditPlan:
    text: str
    removed: list[str] = field(default_factory=list)
    requoted: list[str] = field(default_factory=list)
    shifted: int = 0
    stale: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def locate(
    rows: list[AuditRow], lines: list[str], rid: str, tag: Row | None, files: set[str]
) -> int | None:
    """The 0-based line index of an audit row: a chant row by ID, a Fresh-look row (`L<audit line>`) by its text or line."""
    if not rid.startswith("L"):
        hits = [r.idx for r in rows if r.key == rid]
        return hits[0] if len(hits) == 1 else None
    if tag and tag.get("row"):
        want = tag["row"].strip()
        if (
            (n := tag.get("audit_line"))
            and 0 < n <= len(lines)
            and lines[n - 1].strip() == want
        ):
            return n - 1
        hits = [i for i, ln in enumerate(lines) if ln.strip() == want]
        return hits[0] if len(hits) == 1 else None
    n = int(rid[1:])
    m = FRESH_ROW.match(lines[n - 1]) if 0 < n <= len(lines) else None
    return n - 1 if m and m.group(1) in files else None


def map_line(maps: dict[str, PagePlan], file: str, n: int) -> int | None:
    plan = maps.get(file)
    if plan is None:
        return n
    if n > len(
        plan.new_pos
    ):  # already past the file's end: keep it, shifted by the net change
        return n + plan.delta
    return plan.new_pos[n - 1]


def shift_row(
    line: str, row: AuditRow, maps: dict[str, PagePlan]
) -> tuple[str, str | None]:
    """The row with its page line references shifted, and a note when a reference could not be."""
    if row.file not in maps:
        return line, None
    if row.kind == "chant":
        m = CHANT_ROW.match(line)
        assert m
        new = map_line(maps, row.file, int(m.group(2)))
        if new is None:
            return line, f"{m.group(1)}: line {m.group(2)} was deleted"
        return line[: m.start(2)] + str(new) + line[m.end(2) :], None
    m = FRESH_ROW.match(line)
    assert m
    out: list[str] = []
    notes: list[str] = []
    for tok in m.group(2).split(", "):
        t = LINE_TOKEN.match(tok.strip())
        if not t:
            notes.append(f"unreadable reference {tok!r}")
            out.append(tok)
        elif t.group(2):
            a, b = (
                map_line(maps, row.file, int(t.group(1))),
                map_line(maps, row.file, int(t.group(3))),
            )
            if a is None or b is None:
                notes.append(f"{tok} touches a deleted line")
                out.append(tok)
            else:
                out.append(f"{a}{t.group(2)}{b}")
        else:
            new = map_line(maps, row.file, int(t.group(1)))
            if new is None:
                notes.append(f"{tok} was deleted")
            else:
                out.append(str(new))
    if not out:
        return line, f"{row.file}:{m.group(2)}: every line was deleted"
    text = line[: m.start(2)] + ", ".join(out) + line[m.end(2) :]
    return text, ("; ".join(notes) + f" in {row.file}:{m.group(2)}" if notes else None)


def plan_audit(text: str, items: list[Row], maps: dict[str, PagePlan]) -> AuditPlan:
    """Remove the rows the applied edits close, requote the others, then shift page line references."""
    lines = text.split("\n")
    rows = parse_audit(lines)
    plan = AuditPlan(text)
    drop: set[int] = set()
    requote: list[tuple[int, list[list[str]], str]] = []
    for item in applied(items):
        files = {
            Path(e["path"]).name for e in item["final_edits"] if e["target"] == "page"
        }
        tags = {t["id"]: t for t in item["audit"]}
        wanted = [(rid, tags.get(rid)) for rid in item.get("audit_remove", [])]
        wanted += [
            (t["id"], t)
            for t in item["audit"]
            if t["tag"] in ("closes-audit", "conflicts-audit")
        ]
        for rid, tag in wanted:
            idx = locate(rows, lines, rid, tag, files)
            if idx is None:
                plan.errors.append(f"{item['id']}: audit row {rid} not found")
            else:
                drop.add(idx)
                plan.removed.append(rid)
        for t in item["audit"]:
            if t["tag"] != "requote-audit":
                continue
            idx = locate(rows, lines, t["id"], t, files)
            if idx is None:
                plan.errors.append(f"{item['id']}: audit row {t['id']} not found")
            else:
                requote.append((idx, t["pairs"], f"{item['id']} {t['id']}"))
    for idx, pairs, who in requote:
        if idx in drop:
            continue
        for old, new in pairs:
            if old not in lines[idx]:
                plan.errors.append(f"{who}: {old!r} is not in the audit row")
            else:
                lines[idx] = lines[idx].replace(old, new)
        plan.requoted.append(who)
    by_idx = {r.idx: r for r in rows}
    for idx, row in by_idx.items():
        if idx in drop:
            continue
        new, note = shift_row(lines[idx], row, maps)
        if note:
            plan.stale.append(f"audit line {idx + 1}: {note}")
        if new != lines[idx]:
            lines[idx] = new
            plan.shifted += 1
    plan.text = "\n".join(ln for i, ln in enumerate(lines) if i not in drop)
    return plan


# ---------- run ----------


def run(
    proposals: Path,
    index: Path,
    audit: Path,
    root: Path,
    backup_dir: Path,
    do_apply: bool,
) -> int:
    items, ops = load_proposals(proposals)
    pr.bip()
    db_edits, index_edits, page_edits = (
        edits_of(items, t) for t in ("db", "index", "page")
    )
    con = sbs_sync.connect(write=False)
    db = plan_db(con, db_edits, ops)
    con.close()
    errors = list(db.errors)
    new_index, errs = plan_index(read(index), index_edits)
    errors += errs
    by_path: dict[str, list[Row]] = {}
    for e in page_edits:
        by_path.setdefault(e["path"], []).append(e)
    pages: dict[str, PagePlan] = {}
    for path, es in by_path.items():
        plan, errs = plan_page(read(root / path), es, path)
        errors += errs
        if plan:
            pages[path] = plan
    maps = {Path(p).name: pl for p, pl in pages.items()}
    au = plan_audit(read(audit), items, maps)
    errors += au.errors
    if errors:
        for err in errors:
            pr.red(escape(err))
        pr.red(f"{len(errors)} problems; nothing written")
        return 1
    pr.green(
        f"db edits {db.sets}, headword ops {db.ops}, rows changed {sum(1 for k, v in db.after.items() if v != db.before[k])}, rows created {len(db.created)}"
    )
    pr.green(
        f"index edits {len(index_edits)}, page edits {len(page_edits)} in {len(pages)} files"
    )
    for path, pl in sorted(pages.items()):
        if pl.delta:
            pr.white(f"{path}: {pl.delta:+d} lines")
    pr.green(
        f"audit rows removed {len(au.removed)}, requoted {len(au.requoted)}, line references shifted {au.shifted}"
    )
    for s in au.stale:
        pr.amber(escape(s))
    if not do_apply:
        pr.amber("dry run, add --apply to write")
        return 0
    rows_file, index_file = backup(db, index, backup_dir)
    pr.green(
        f"backup: {rows_file} ({sum(1 for v in db.before.values() if v)} rows), {index_file}"
    )
    wcon = sbs_sync.connect(write=True)
    n = write_db(wcon, db)
    wcon.close()
    pr.green(f"db: {n} rows written")
    write(index, new_index)
    for path, pl in pages.items():
        write(root / path, pl.text)
    write(audit, au.text)
    pr.green(f"wrote index, {len(pages)} pages, audit in {pr.bop()}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("proposals", type=Path)
    ap.add_argument("--index", type=Path, default=INDEX)
    ap.add_argument("--audit", type=Path, default=AUDIT)
    ap.add_argument(
        "--root", type=Path, default=ROOT, help="folder the page paths are relative to"
    )
    ap.add_argument("--backup-dir", type=Path, default=BACKUP_DIR)
    ap.add_argument("--apply", action="store_true", help="write (default: dry run)")
    a = ap.parse_args(argv)
    return run(a.proposals, a.index, a.audit, a.root, a.backup_dir, a.apply)


if __name__ == "__main__":
    sys.exit(main())
