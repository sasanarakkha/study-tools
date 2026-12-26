"""Tests for the RULE/JUDGE branches and the audit matching of scripts/sbs_sync_preexisting.py on a tiny SBS table and page."""

import sqlite3
from pathlib import Path
from typing import Any

import pytest

from kamma.edits.scripts.sbs_sync import Issue
from scripts.archive import sbs_sync_preexisting as sp
from scripts.sbs_check import build_sentences

PAGE = Path("docs/6-pali-class/sbs-per-analysis/per-01-a.md")
FIRST = "sabba-pāpassa akaraṇaṃ"
SECOND = "etaṃ buddhāna sāsanaṃ"
TEXT = f"""# Chapter

{FIRST}

| Pāli | POS | Grammar | English |
| --- | --- | --- | --- |
| sabba-pāpassa | noun | masc.gen.sg | of all evil |
| akaraṇaṃ | noun | nt.nom.sg | not doing |

**not doing of all evil**

{SECOND}

| Pāli | POS | Grammar | English |
| --- | --- | --- | --- |
| etaṃ | pron | nt.nom.sg | this |
| buddhāna | noun | masc.gen.pl | of the buddhas |

**this is the teaching of the buddhas**
"""


def make_ctx() -> sp.PageCtx:
    lines: list[str] = list(TEXT.splitlines())
    sentences, _ = build_sentences(TEXT, str(PAGE), "per")
    spans = sp.sentence_spans(lines, sentences)
    return sp.PageCtx("per", PAGE, lines, sentences, spans, {"Chant"})


def make_db(example: str) -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute(
        "create table sbs (id integer, sbs_example_1 text, sbs_chant_pali_1 text,"
        " sbs_example_2 text, sbs_chant_pali_2 text, discourses_example text)"
    )
    con.execute("insert into sbs values (1, ?, 'Chant', '', '', '')", (example,))
    return con


def record(
    kind: str,
    msg_tail: str,
    db_example: str = "x",
    epub: dict[str, list[dict[str, Any]]] | None = None,
    audit: list[sp.AuditRow] | None = None,
) -> dict[str, Any]:
    """The record make_record builds for an issue on the first sentence of the page (the DPD lookup is cached, never run)."""
    ctx = make_ctx()
    ctx.links = sp.link_page(audit or [], PAGE, ctx.lines, ctx.spans, "per")[0]
    line = ctx.sentences[0].line
    issue = Issue(kind, "1", f"{PAGE}:{line} {msg_tail}")
    cache = {("sabba-pāpassa", FIRST): "lookup"}
    return sp.make_record(make_db(db_example), issue, ctx, epub or {}, [], cache)


def row(loc: str, excerpt: str) -> sp.AuditRow:
    return sp.AuditRow(1, loc, "", sp.excerpts_of(f"`{excerpt}`"), f"| {loc} |")


PALI_MSG = "ids 1 | Pāli spelling differs from the page"
POS_NO = "id 1 sabba | dpd {} vs key '{}' (sabba-pāpassa)"


def test_pali_spacing_only_is_rule() -> None:
    rec = record("PALI", PALI_MSG, "sabbapāpassa akaraṇaṃ")
    assert rec["class"] == "RULE" and rec["verdict"] == "leave"


def test_pali_one_changed_letter_is_judge() -> None:
    rec = record("PALI", PALI_MSG, "sabba-papassa akaraṇaṃ")
    assert rec["class"] == "JUDGE" and rec["verdict"] == ""


def test_epub_leave_with_unchanged_db_is_rule() -> None:
    db = "sabba-papassa akaraṇaṃ"
    epub = {"1 sbs_example_1": [{"id": "E0098", "verdict": "leave", "old": db}]}
    rec = record("PALI", PALI_MSG, db, epub)
    assert rec["class"] == "RULE" and rec["precedent"] == "E0098"


def test_epub_leave_with_db_changed_since_is_judge() -> None:
    epub = {
        "1 sbs_example_1": [
            {"id": "E0098", "verdict": "leave", "old": "sabba-papassa akaraṇaṃ"}
        ]
    }
    rec = record("PALI", PALI_MSG, "sabba-papassa akaraṇaṃ!", epub)
    assert rec["class"] == "JUDGE" and rec["precedent"] == ""


def test_epub_item_that_is_not_leave_gives_no_precedent() -> None:
    db = "sabba-papassa akaraṇaṃ"
    epub = {"1 sbs_example_1": [{"id": "E0098", "verdict": "apply", "old": db}]}
    assert record("PALI", PALI_MSG, db, epub)["class"] == "JUDGE"


def test_pp_against_adj_is_rule() -> None:
    rec = record("POS", POS_NO.format("pp", "adj"))
    assert rec["class"] == "RULE" and "no conflict" in rec["reason"]


def test_adj_against_noun_is_judge() -> None:
    rec = record("POS", POS_NO.format("adj", "noun"))
    assert rec["class"] == "JUDGE" and rec["evidence"] == "lookup"


def test_dpd_example_flag_keeps_a_no_conflict_pair_as_judge() -> None:
    msg = POS_NO.format("pp", "adj") + f" | {sp.DPD_FLAG}: question the key"
    rec = record("POS", msg)
    assert rec["class"] == "JUDGE" and rec["dpd_example_flag"]


def test_audit_row_with_stale_line_but_excerpt_in_span_makes_rule_judge() -> None:
    stale = row("per-01-a.md:999", "sabba-pāpassa|noun")
    rec = record("PALI", PALI_MSG, "sabbapāpassa akaraṇaṃ", audit=[stale])
    assert rec["class"] == "JUDGE"
    assert len(rec["audit_rows"]) == 1
    assert rec["evidence"].startswith("would be RULE")


def test_excerpt_outside_the_span_is_not_linked() -> None:
    elsewhere = row("per-01-a.md:5", "buddhāna|noun")
    rec = record("PALI", PALI_MSG, "sabbapāpassa akaraṇaṃ", audit=[elsewhere])
    assert rec["audit_rows"] == [] and rec["class"] == "RULE"


def test_row_for_another_page_is_not_linked() -> None:
    other = row("per-02-b.md:5", "sabba-pāpassa|noun")
    assert (
        record("PALI", PALI_MSG, "sabbapāpassa akaraṇaṃ", audit=[other])["audit_rows"]
        == []
    )


def test_repeated_excerpt_links_to_the_occurrence_nearest_its_line() -> None:
    ctx = make_ctx()
    both = sp.AuditRow(1, "per-01-a.md:15", "", ["noun"], "")  # `noun` is on both spans
    links, _ = sp.link_page([both], PAGE, ctx.lines, ctx.spans, "per")
    assert list(links) == [1]


def test_row_naming_a_page_with_no_excerpt_on_it_is_unmatched() -> None:
    ctx = make_ctx()
    gone = row("per-01-a.md:5", "not on the page")
    links, unmatched = sp.link_page([gone], PAGE, ctx.lines, ctx.spans, "per")
    assert links == {} and len(unmatched) == 1


def test_parse_audit_reads_both_layouts(tmp_path: Path) -> None:
    audit = tmp_path / "audit.md"
    audit.write_text(
        "## 01 — A\n\n`per-01-a.md` — 1 suggestion(s)\n\n"
        "| ID | Line | Word | Suggestion | Source | Re-check |\n|---|---|---|---|---|---|\n"
        "| 01-03 | 7 | `akaraṇaṃ` | x | B | keep |\n\n"
        "| Location | Current | Problem | Suggested | Conf. |\n| --- | --- | --- | --- | --- |\n"
        "| per-01-a.md:15 | `\\| etaṃ \\| pron \\|` | p | s | 8 |\n",
        encoding="utf-8",
    )
    by_chant, by_location = sp.parse_audit(audit)
    assert (by_chant.ctx_page, by_chant.excerpts) == ("per-01-a.md", ["akaraṇaṃ"])
    assert (by_location.loc, by_location.excerpts) == ("per-01-a.md:15", ["etaṃ|pron"])


def test_backup_refuses_to_overwrite(tmp_path: Path) -> None:
    path = tmp_path / "backup.json"
    sp.write_backup([{"id": 1, "sbs_class": 0}], path)
    assert path.exists()
    with pytest.raises(SystemExit):
        sp.write_backup([{"id": 2}], path)
    assert '"id": 1' in path.read_text(encoding="utf-8")
