"""Tests for scripts/epub_apply.py on a tiny DB, index, page and audit in tmp_path."""

import json
import sqlite3
from pathlib import Path

import pytest

from kamma.edits.scripts import sbs_sync
import importlib.util

_spec = importlib.util.spec_from_file_location(
    "epub_apply", Path(__file__).parent.parent / "scripts" / "archive" / "epub_apply.py"
)
assert _spec and _spec.loader
epub_apply = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(epub_apply)

PAGE = "docs/per-24-x.md"
OTHER = "docs/per-30-y.md"
GROUP_COLS = sbs_sync.GROUPS["sbs_1"] + sbs_sync.GROUPS["sbs_2"]
AUDIT = """# Audit

## 24 — Page

`per-24-x.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 24-01 | 3 | `a` | s | A | keep |
| 24-02 | 5 | `b` | s | A | keep |
| 24-03 | 9 | `c` | s | A | keep |

## Fresh look (2026-11-16)

### A. Pāli

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-24-x.md:5, 9 | `old word` | p | s | 5 |
| per-30-y.md:5 | `old word` | p | s | 5 |
| per-24-x.md:3 | `closed` | p | s | 5 |
"""
INDEX = 'index\tpali_chant\tenglish_chant\n1\tAlpha\tOne\n2\tBeta\t"Say ""hi"""\n'


def page_text() -> str:
    return "\n".join(f"line {n}" for n in range(1, 11)) + "\n"


def make_db(path: Path) -> None:
    con = sqlite3.connect(path)
    cols = ", ".join(f"{c} text" for c in GROUP_COLS)
    con.execute(
        f"create table sbs (id integer primary key, sbs_index integer, sbs_class integer, {cols})"
    )
    con.execute(
        "create table dpd_headwords (id integer primary key, lemma_1 text, pos text)"
    )
    for hid in (1, 2, 3, 4):
        con.execute("insert into dpd_headwords values (?, ?, 'noun')", (hid, f"w{hid}"))
    con.execute(
        "insert into sbs (id, sbs_index, sbs_class, sbs_example_1, sbs_source_1, sbs_chant_pali_1, sbs_example_2) values"
        " (1, 1, 0, 'dukhaṃ', 'SN1', 'Alpha', ''), (2, 2, 0, 'sukhaṃ', 'SN2', 'Beta', 'other')"
    )
    con.commit()
    con.close()


def edit_db(hid: int, col: str, old: str, new: str) -> dict:
    return {"target": "db", "id": hid, "column": col, "old": old, "new": new}


def item(
    iid: str,
    edits: list[dict],
    verdict: str = "apply",
    audit: list | None = None,
    **extra,
) -> dict:
    return {
        "id": iid,
        "verdict": verdict,
        "final_edits": edits if verdict != "leave" else [],
        "audit": audit or [],
        **extra,
    }


class World:
    def __init__(self, tmp: Path, monkeypatch: pytest.MonkeyPatch):
        self.tmp = tmp
        self.db = tmp / "dpd.db"
        make_db(self.db)
        monkeypatch.setattr(sbs_sync, "DB", str(self.db))
        (tmp / "docs").mkdir()
        (tmp / PAGE).write_text(page_text(), encoding="utf-8")
        (tmp / OTHER).write_text(page_text(), encoding="utf-8")
        self.index = tmp / "sbs_index.csv"
        self.index.write_bytes(INDEX.replace("\n", "\r\n").encode())
        self.audit = tmp / "audit.md"
        self.audit.write_text(AUDIT, encoding="utf-8")
        self.backups = tmp / "backups"

    def run(
        self, items: list[dict], ops: list[dict] | None = None, apply: bool = True
    ) -> int:
        prop = self.tmp / "proposals.json"
        prop.write_text(
            json.dumps({"items": items, "headword_ops": ops or []}), encoding="utf-8"
        )
        return epub_apply.run(
            prop, self.index, self.audit, self.tmp, self.backups, apply
        )

    def snapshot(self) -> tuple[str, ...]:
        con = sqlite3.connect(self.db)
        rows = repr(con.execute("select * from sbs order by id").fetchall())
        con.close()
        return (
            rows,
            (self.tmp / PAGE).read_text(encoding="utf-8"),
            self.index.read_bytes().decode(),
            self.audit.read_text(encoding="utf-8"),
        )

    def example(self, hid: int, col: str = "sbs_example_1") -> str | None:
        con = sqlite3.connect(self.db)
        row = con.execute(f"select {col} from sbs where id = ?", (hid,)).fetchone()
        con.close()
        return row[0] if row else None


@pytest.fixture
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> World:
    return World(tmp_path, monkeypatch)


def page_edit(line: int, old: str, new: str) -> dict:
    return {"target": "page", "path": PAGE, "line": line, "old": old, "new": new}


def test_stale_old_value_stops_before_any_write(world: World):
    items = [
        item(
            "E1",
            [
                edit_db(1, "sbs_example_1", "dukhaṃ", "dukkhaṃ"),
                page_edit(2, "line 2", "LINE 2"),
            ],
        ),
        item("E2", [edit_db(2, "sbs_example_1", "WRONG OLD", "x")]),
    ]
    before = world.snapshot()
    assert world.run(items) == 1
    assert world.snapshot() == before
    assert not world.backups.exists()


def test_dry_run_writes_nothing(world: World):
    items = [
        item(
            "E1",
            [
                edit_db(1, "sbs_example_1", "dukhaṃ", "dukkhaṃ"),
                page_edit(2, "line 2", "LINE 2"),
            ],
        )
    ]
    before = world.snapshot()
    assert world.run(items, apply=False) == 0
    assert world.snapshot() == before
    assert not world.backups.exists()


def test_backup_restores_with_sbs_sync(world: World):
    items = [item("E1", [edit_db(1, "sbs_example_1", "dukhaṃ", "dukkhaṃ")])]
    before = world.snapshot()
    assert world.run(items) == 0
    assert world.example(1) == "dukkhaṃ"
    backup = world.backups / f"{epub_apply.BACKUP_NAME}.json"
    assert [r["id"] for r in json.loads(backup.read_text(encoding="utf-8"))] == [1]
    assert (
        world.backups / f"{epub_apply.BACKUP_NAME}-sbs_index.csv"
    ).read_bytes() == INDEX.replace("\n", "\r\n").encode()
    assert sbs_sync.main(["restore", str(backup), "--apply"]) == 0
    assert world.snapshot()[0] == before[0]


def test_line_deletion_shifts_audit_references_of_that_page_only(world: World):
    items = [item("E1", [page_edit(4, "line 4", epub_apply.DELETE)])]
    assert world.run(items) == 0
    assert (world.tmp / PAGE).read_text(encoding="utf-8").split("\n")[3] == "line 5"
    audit = world.audit.read_text(encoding="utf-8")
    assert "| 24-01 | 3 |" in audit  # above the deletion
    assert "| 24-02 | 4 |" in audit and "| 24-03 | 8 |" in audit
    assert "| per-24-x.md:4, 8 |" in audit
    assert "| per-30-y.md:5 |" in audit  # another page keeps its numbers


def test_inserted_line_shifts_later_references_down(world: World):
    items = [item("E1", [page_edit(4, "line 4", "line 4\nextra")])]
    assert world.run(items) == 0
    audit = world.audit.read_text(encoding="utf-8")
    assert "| 24-02 | 6 |" in audit and "| per-24-x.md:6, 10 |" in audit


def test_audit_rows_removed_and_requoted(world: World):
    closes = {
        "tag": "closes-audit",
        "id": "24-01",
        "audit_line": 9,
        "row": "",
        "pairs": [],
    }
    requote = {
        "tag": "requote-audit",
        "id": "L19",
        "audit_line": 19,
        "row": "",
        "pairs": [["old word", "new word"]],
    }
    items = [
        item("E1", [page_edit(2, "line 2", "LINE 2")], audit=[closes, requote]),
        item("E2", [page_edit(7, "line 7", "LINE 7")], audit_remove=["24-03", "L21"]),
    ]
    assert world.run(items) == 0
    audit = world.audit.read_text(encoding="utf-8")
    assert "24-01" not in audit and "24-03" not in audit and "`closed`" not in audit
    assert "24-02" in audit
    assert "| per-24-x.md:5, 9 | `new word` |" in audit
    assert (
        "| per-30-y.md:5 | `old word` |" in audit
    )  # the row not tagged keeps its text


def test_a_left_item_changes_nothing(world: World):
    closes = {
        "tag": "closes-audit",
        "id": "24-01",
        "audit_line": 9,
        "row": "",
        "pairs": [],
    }
    items = [item("E1", [], verdict="leave", audit=[closes])]
    before = world.snapshot()
    assert world.run(items) == 0
    assert world.snapshot() == before


def test_item_without_verdict_is_refused(world: World):
    items = [item("E1", [page_edit(2, "line 2", "x")])]
    del items[0]["verdict"]
    with pytest.raises(SystemExit):
        world.run(items)


def test_index_edit_keeps_quoting_and_line_endings(world: World):
    edits = [
        {
            "target": "index",
            "row": 1,
            "column": "pali_chant",
            "old": "Alpha",
            "new": "Alef",
        },
        {
            "target": "index",
            "row": 2,
            "column": "english_chant",
            "old": 'Say "hi"',
            "new": 'Say "ho"',
        },
    ]
    assert world.run([item("E1", edits)]) == 0
    assert world.index.read_bytes().decode() == INDEX.replace("Alpha", "Alef").replace(
        "hi", "ho"
    ).replace("\n", "\r\n")


def test_headword_ops_move_clear_add_and_set(world: World):
    ops = [
        {"op": "move", "src": 1, "src_group": "sbs_1", "dst": 3, "dst_group": "sbs_1"},
        {"op": "move", "src": 2, "src_group": "sbs_1", "dst": 4, "dst_group": "sbs_2"},
        {"op": "clear", "id": 2, "group": "sbs_2"},
        {"op": "set", "id": 3, "column": "sbs_source_1", "old": "SN1", "new": "SN9"},
    ]
    items = [item("E1", [edit_db(1, "sbs_example_1", "dukhaṃ", "dukkhaṃ")])]
    assert world.run(items, ops) == 0
    assert (
        world.example(1) == "" and world.example(3) == "dukkhaṃ"
    )  # the text edit ran first, then the move
    assert (
        world.example(4, "sbs_example_2") == "sukhaṃ"
        and world.example(4, "sbs_chant_pali_2") == "Beta"
    )
    assert world.example(2, "sbs_example_2") == ""
    assert world.example(3, "sbs_source_1") == "SN9"
    assert (world.backups / f"{epub_apply.BACKUP_NAME}-created.json").read_text(
        encoding="utf-8"
    ) == "[3, 4]"


def test_headword_add_copies_the_group_from_another_row(world: World):
    ops = [
        {
            "op": "add",
            "id": 3,
            "group": "sbs_1",
            "copy_from": 2,
            "sbs_example_1": "new <b>x</b>",
            "sbs_source_1": "AN3",
        }
    ]
    assert world.run([], ops) == 0
    assert world.example(3) == "new <b>x</b>"
    assert (
        world.example(3, "sbs_source_1") == "AN3"
        and world.example(3, "sbs_chant_pali_1") == "Beta"
    )


def test_a_move_into_a_filled_slot_is_refused(world: World):
    ops = [
        {"op": "move", "src": 1, "src_group": "sbs_1", "dst": 2, "dst_group": "sbs_1"}
    ]
    before = world.snapshot()
    assert world.run([], ops) == 1
    assert world.snapshot() == before


def test_off_limits_column_is_refused(world: World):
    assert world.run([item("E1", [edit_db(1, "pat_example", "a", "b")])]) == 1
