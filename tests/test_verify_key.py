"""Tests for scripts/verify_key.py: table parsing, vocabulary gates and the DPD helpers."""

import csv
import json
import sqlite3
from pathlib import Path

import pytest

from kamma.edits.scripts.dpd_check import (
    DpdDb,
    Reading,
    classify_row,
    classify_rows,
    parse_tag,
    reading_matches,
)
from kamma.edits.scripts.sbs_sync import example_matches
from scripts.verify_key import (
    REPORT_COLUMNS,
    ROOT_DIR,
    Doc,
    Row,
    Source,
    check_grammar,
    check_pos,
    check_root,
    check_stray,
    check_word,
    clean_word,
    compound_problems,
    dpd_grammar_problems,
    grammar_problems,
    is_stub,
    page_rows,
    pos_problems,
    read_doc,
    root_problems,
    stray_problems,
    tsv_rows,
    write_report,
)

GOOD_GRAMMAR = [
    "masc.nom.sg",
    "masc.instr.sg",
    "masc.dat/gen.sg",
    "masc./nt.acc.sg",
    "masc/nt.instr.sg",
    "opt.reflx.1st.sg",
    "opt.refl.pass.3rd.sg",
    "pr.caus.3rd.sg",
    "pr.3rd.sg",
    "1st.gen.sg",
    "masc.",
    "nt.",
    "x.nom.pl",
    "masc.loc.sg (loc abs)",
    "ger (+acc)",
    "quotation mark",
    "abs/ger",
    "abs",
    "ger",
    "-",
    "",
    "masc.nom.sg<br>fem.nom.sg",
    "masc.nom.sg / fem.nom.sg",
    "masc.nom.sg or nt.acc.sg",
    "masc.voc.sg?",
    "abs.caus",
    "ger.caus",
]

BAD_GRAMMAR = [
    "masc.ins.sg",
    "pr.3.sg",
    "1.gen.sg",
    "masc.nomsg",
    "masc.acc.g",
    "abs.",
    "adv.",
    "masc. nom.sg",
    "fen.gen.sg",
    "masc.voc",
    "interr.",
    "sg",
    "abl",
]


@pytest.mark.parametrize("cell", GOOD_GRAMMAR)
def test_grammar_good(cell: str) -> None:
    assert grammar_problems(cell) == [], cell


@pytest.mark.parametrize("cell", BAD_GRAMMAR)
def test_grammar_bad(cell: str) -> None:
    assert grammar_problems(cell), cell


def test_grammar_or_between_stacked_tags() -> None:
    assert grammar_problems("masc.dat.sg<br>(or)<br>masc.gen.sg") == []
    assert grammar_problems("masc.dat.sg / (or) / masc.gen.sg") == []


def test_pos_vocabulary() -> None:
    assert pos_problems("noun") == []
    assert pos_problems("adj (as noun)") == []
    assert pos_problems("pp/noun") == []
    assert pos_problems("noun\\>adj") == []
    assert pos_problems("ind or verb") == []
    assert pos_problems("ind / verb") == []
    assert pos_problems("v.caus") == ["v.caus"]
    assert pos_problems("prom") == ["prom"]


@pytest.mark.parametrize("cell", ["masc nom sg of bhagavant", "pr 3rd sg of pucchati"])
def test_dpd_grammar_good(cell: str) -> None:
    assert dpd_grammar_problems(cell) == [], cell


@pytest.mark.parametrize(
    "cell",
    ["nt acc sg  of dvāra", "fem nom sg of", "samanuggāhiyamāna", "onomatopoeia!"],
)
def test_dpd_grammar_bad(cell: str) -> None:
    assert dpd_grammar_problems(cell), cell


def test_dpd_grammar_rejects_english_gloss() -> None:
    assert dpd_grammar_problems("permission of the elder") == ["no grammar tag"]
    assert dpd_grammar_problems("of na niggacchati") == []


def test_dpd_grammar_sandhi_and_compounds() -> None:
    assert dpd_grammar_problems("sandhi, ind + adv (or) ind + pr") == []
    assert dpd_grammar_problems("in comps, from pañca") == []


@pytest.mark.parametrize("cell", ["√nam (bend)", "√bhikkh (beg)"])
def test_root_good(cell: str) -> None:
    assert root_problems(cell, "dpd") == [], cell


@pytest.mark.parametrize("cell", ["√sad", "√ar  (move, attain)", "namas"])
def test_root_bad(cell: str) -> None:
    assert root_problems(cell, "dpd"), cell


def test_root_not_applicable_to_tag_tables() -> None:
    assert root_problems("√kar･7 a (do, make)", "tag") == []


def test_compound_spelling() -> None:
    assert compound_problems("chaṭṭhī tappurisa") == []
    assert compound_problems("genitive tappurisa") == []
    assert compound_problems("kammadhāraya > bahubbīhi") == []
    assert compound_problems("unelided accusative tappurisa") == []
    assert compound_problems("chaṭṭhi tappurisa") == ["chaṭṭhi tappurisa"]
    assert compound_problems("comp verb") == ["comp verb"]
    assert compound_problems("kāraya + māna") == ["kāraya + māna"]
    assert compound_problems("") == []


def test_stray() -> None:
    assert stray_problems("a   b", "") == ["3+ consecutive spaces"]
    assert stray_problems("a\tb", "") == ["tab"]
    assert stray_problems("vā", "pali") == []
    assert stray_problems("zebra", "pali") == ["non-Pāḷi letters z (English?)"]


PAGE = """# Sutta

| ID | Pāli | POS | Grammar | English | Construction |
| --- | --- | --- | --- | --- | --- |
| 1 | so | pron | masc.nom.sg | he | |
| 2 | gacchati | verb | pr.3rd.sg | goes | √gam･1 a |

| 3 | kho | ind | | indeed | |
| --- | --- | --- | --- | --- | --- |
| 4 | na | ind | neg | not | |
"""


def parse(text: str) -> Doc:
    doc = Doc("sutta", "test.md")
    page_rows(doc, text)
    return doc


def test_page_rows_header_mapping() -> None:
    doc = parse(PAGE)
    assert doc.problems == []
    assert [r.word for r in doc.rows] == ["so", "gacchati", "kho", "na"]
    row = doc.rows[1]
    assert row.pos == "verb"
    assert row.grammar == "pr.3rd.sg"
    assert row.line == 6


LINK_PAGE = """# [SN 22.59](https://suttacentral.net/sn22.59) Anattalakkhaṇasutta

[SN 2.8](https://s.dhamma.gift/sn2.8)
so gacchati

| Pāli | POS | Grammar | English |
| --- | --- | --- | --- |
| so | pron | masc.nom.sg | he |
"""


def test_source_label_per_link_line() -> None:
    doc = parse(
        "[SN 2.8](https://s.dhamma.gift/sn2.8)\n"
        "so gacchati\n\n"
        "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"
        "| so | pron | masc.nom.sg | he |\n"
        "| gacchati | verb | pr.3rd.sg | goes |\n"
    )
    assert [r.source_label for r in doc.rows] == ["SN 2.8", "SN 2.8"]
    assert doc.rows[0].sentence == "so gacchati"


def test_source_label_heading_and_multi() -> None:
    doc = parse(LINK_PAGE)
    assert doc.rows[0].source_label == "SN 2.8"  # nearest line above the table
    doc = parse(
        "# [SN 22.59](https://x.org/a) Anattalakkhaṇasutta\n\n"
        "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"
        "| so | pron | masc.nom.sg | he |\n"
    )
    assert doc.rows[0].source_label == "SN 22.59 Anattalakkhaṇasutta"
    doc = parse(
        "**[MN 27](https://x.org/a) / [38](https://x.org/b)**\n\n"
        "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"
        "| so | pron | masc.nom.sg | he |\n"
    )
    assert doc.rows[0].source_label == "MN 27 / 38"


def test_source_label_ignores_relative_links() -> None:
    doc = parse(
        "[← previous chant](per-01.md)\n"
        "[SN 22.12 Aniccasutta](sn-22/22-12.md)\n"
        "so gacchati\n\n"
        "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"
        "| so | pron | masc.nom.sg | he |\n"
    )
    assert doc.rows[0].source_label == ""
    assert doc.rows[0].sentence.splitlines()[0] == "[← previous chant](per-01.md)"


def test_block_above_stops_at_citation() -> None:
    doc = parse(
        "Buddha-paṭhama-bhāsita\n"
        "[Dhp 153](https://x.org/dhp153)\n"
        "aneka-jāti saṃsāraṃ\n\n"
        "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"
        "| aneka | adj | x | many |\n"
    )
    assert doc.rows[0].sentence == "aneka-jāti saṃsāraṃ"
    assert doc.rows[0].source_label == "Dhp 153"


def test_page_rows_data_row_as_header() -> None:
    """A data row followed by a separator is data, not a header."""
    doc = parse(
        "| uposathakaraṇato | noun | nt.abl.sg | gloss | |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| -uposatha | noun | - | gloss | |\n"
    )
    assert [r.word for r in doc.rows] == ["uposathakaraṇato", "uposatha"]
    assert doc.rows[0].pos == "noun"


def test_missing_source_is_an_error() -> None:
    doc = read_doc(Source("missing", ROOT_DIR / "docs/no-such-folder", "page", "tag"))
    assert doc.rows == []
    assert len(doc.problems) == 1
    assert "no word rows" in doc.problems[0].message


def test_page_header_without_pali_column() -> None:
    doc = parse(
        "| Word | POS | Grammar | English |\n"
        "| --- | --- | --- | --- |\n"
        "| so | pron | masc.nom.sg | he |\n"
    )
    assert len(doc.problems) == 1
    assert "no Pāḷi column" in doc.problems[0].message
    assert doc.rows[0].word == "so"


def test_page_rows_column_mismatch() -> None:
    doc = parse(
        "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n| so | pron |\n"
    )
    assert len(doc.problems) == 1
    assert doc.problems[0].check == "table"


TSV = (
    "x\tpali\tpos\tgrammar\tcase\tnative\tmeaning\tmeaning_lit\troot\troot_gp\t"
    "root_sign\tbase\tconstruction\tcompound_type\tcompound_construction\tvariant\t"
    "abbrev\tsource\tsentence\tcommentary\tcomments\n"
    "1\tnamo tassa\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\n"
    "1\tnamo\tind\tnom sg of namas\t+dat\t\thomage\t\t√nam (bend)\t1\ta\t\t"
    "√nam + as\t\t\t\tNI\tnidānuddeso\t<b>namo</b> tassa\t\t\n"
)


HEADER_FIELDS = TSV.splitlines()[0].split("\t")


def write_tsv(path: Path, rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter="\t", lineterminator="\n")
        writer.writerow(HEADER_FIELDS)
        writer.writerows(rows)


def tsv_record(word: str = "namo", pos: str = "ind") -> list[str]:
    cells = [""] * len(HEADER_FIELDS)
    cells[0], cells[1], cells[2], cells[3] = "1", word, pos, "nom sg of namas"
    cells[6], cells[8], cells[9] = "gloss", "√nam (bend)", "1"
    return cells


def test_tsv_rows_skip_translation_rows(tmp_path: Path) -> None:
    path = tmp_path / "pat.tsv"
    path.write_text(TSV, encoding="utf-8")
    doc = Doc("tsv", "data/pat.tsv")
    tsv_rows(doc, path)
    assert len(doc.rows) == 1
    row = doc.rows[0]
    assert row.word == "namo"
    assert row.grammar == "nom sg of namas"
    assert row.root == "√nam (bend)"
    assert row.root_group == "1"
    assert row.line == 3


def test_tsv_line_is_physical_with_quoted_newlines(tmp_path: Path) -> None:
    path = tmp_path / "pat.tsv"
    write_tsv(
        path,
        [
            tsv_record(),
            tsv_record("line one\nline two"),
            tsv_record("last"),
        ],
    )
    doc = Doc("tsv", "data/pat.tsv")
    tsv_rows(doc, path)
    assert [r.line for r in doc.rows] == [2, 3, 5]


def test_tsv_short_row_reported_and_padded(tmp_path: Path) -> None:
    path = tmp_path / "pat.tsv"
    write_tsv(path, [tsv_record()[:19]])
    doc = Doc("tsv", "data/pat.tsv")
    tsv_rows(doc, path)
    assert len(doc.problems) == 1
    assert doc.problems[0].line == 2
    assert doc.rows[0].pos == "ind"


def test_header_only_tsv_is_an_error() -> None:
    path = ROOT_DIR / "temp" / "test_header_only.tsv"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\t".join(HEADER_FIELDS) + "\n", encoding="utf-8")
    try:
        doc = read_doc(Source("tsv-test", path, "tsv", "dpd"))
    finally:
        path.unlink()
    assert doc.rows == []
    assert "no word rows" in doc.problems[0].message


def test_tsv_missing_columns_is_an_error(tmp_path: Path) -> None:
    path = tmp_path / "pat.tsv"
    fields = ["pali", "part-of-speech", "grammar"]
    path.write_text("\t".join(fields) + "\n", encoding="utf-8")
    doc = Doc("tsv", "data/pat.tsv")
    tsv_rows(doc, path)
    assert doc.rows == []
    assert len(doc.problems) == 1
    assert "missing TSV columns" in doc.problems[0].message


def mk_row(word: str, pos: str, gram: str, root: str = "", root_group: str = "") -> Row:
    return Row(
        "pat",
        "docs/pat/1.md",
        7,
        [word, pos, gram, root],
        word,
        pos,
        gram,
        root,
        root_group=root_group,
        word_cell=word,
        word_index=0,
    )


def test_row_checks() -> None:
    rows = [mk_row("bhagavā", "noun", "masc nom sg of bhagavant", "√bhaj (divide)")]
    assert check_pos(rows) == []
    assert check_grammar(rows, "dpd") == []
    assert check_root(rows, "dpd") == []
    assert check_stray(rows) == []


def test_row_checks_report() -> None:
    rows = [mk_row("bhagavaz", "masc", "no tag", "√sad")]
    assert len(check_pos(rows)) == 1
    assert len(check_grammar(rows, "dpd")) == 1
    assert len(check_root(rows, "dpd")) == 1
    assert len(check_stray(rows)) == 1


def test_stray_word_cell_is_not_double_reported() -> None:
    rows = [mk_row("a   b", "noun", "", "")]
    assert len(check_stray(rows)) == 1


def test_one_finding_per_multi_token_cell() -> None:
    rows = [mk_row("so", "noun", "masc.nomsg fem.nom.sg")]
    assert len(check_grammar(rows, "tag")) == 1


def test_one_finding_per_cell() -> None:
    rows = [mk_row("so", "m.n.s", "masc.nomsg", "")]
    assert len(check_pos(rows)) == 1
    assert len(check_grammar(rows, "tag")) == 1


def test_empty_word_cell() -> None:
    assert len(check_word([mk_row("", "adj", "masc.ins.sg")])) == 1
    assert check_word([mk_row("", "", "")]) == []


def test_english_sentence_in_word_cell() -> None:
    row = mk_row("May the elder give me permission to recite the code.", "", "")
    assert len(check_word([row])) == 1
    assert check_word([mk_row("so", "", "")]) == []
    assert check_word([mk_row("aññamaññaṃ", "", "")]) == []


# ---------------------------------------------------------------- DPD


def make_db() -> DpdDb:
    con = sqlite3.connect(":memory:")
    con.executescript(
        """
        create table lookup (lookup_key text, headwords text, grammar text);
        create table dpd_headwords (id integer, lemma_1 text, pos text, root_key text);
        create table dpd_roots (root text, root_group integer);
        insert into dpd_roots values ('√gam', 1), ('√kam 1', 1), ('√kam 2', 8);
        insert into dpd_headwords values
          (1, 'gacchati', 'pr', '√gam'), (2, 'uṭṭhāya', 'ger', '√ṭhā'),
          (3, 'dhamma', 'masc', ''), (4, 'dhamma2', 'nt', '');
        """
    )

    def add(key: str, ids: list[int], gram: list[list[str]]) -> None:
        con.execute(
            "insert into lookup values (?,?,?)",
            (key, json.dumps(ids), json.dumps(gram)),
        )

    add("gacchati", [1], [["gacchati", "verb", "pr 3rd sg"]])
    add("uṭṭhāya", [2], [])
    add("dhammo", [3], [["dhamma", "noun", "masc nom sg"]])
    add("āvuso", [], [["āvuso", "ind", ""]])
    add("noform", [], [])
    add(
        "dhammaṃ",
        [3, 4],
        [["dhamma", "noun", "masc acc sg"], ["dhamma", "noun", "nt acc sg"]],
    )
    return DpdDb(con, example_matches)


def buckets(
    word: str, pos: str, gram: str, root: str = "", root_group: str = ""
) -> list[tuple[str, str]]:
    return [
        (f.check, f.bucket)
        for f in classify_row(
            mk_row(word, pos, gram, root, root_group), make_db(), "dpd"
        )
    ]


def test_bucket_confirmed() -> None:
    assert buckets("gacchati", "verb", "pr 3rd sg of gacchati") == []


def test_bucket_impossible() -> None:
    assert buckets("gacchati", "verb", "pr 1st sg of gacchati") == [
        ("form", "IMPOSSIBLE")
    ]


def test_bucket_ambiguous() -> None:
    assert buckets("dhammaṃ", "noun", "masc acc sg of dhamma") == [
        ("form", "AMBIGUOUS")
    ]


def test_bucket_not_found() -> None:
    assert buckets("zzz", "noun", "nt acc sg of zzz") == [("form", "NOT-FOUND")]


def test_bucket_skipped() -> None:
    assert buckets("na'pi", "noun", "nt acc sg of na") == []
    assert buckets("sandhi", "noun", "sandhi, ind + ind") == []
    assert buckets("āvuso", "noun", "masc voc sg or pl of āyasmant") == []


def test_bucket_simple_forms() -> None:
    assert buckets("uṭṭhāya", "verb", "abs of uṭṭhāya") == []


def test_bucket_empty_readings_is_not_found() -> None:
    assert buckets("noform", "noun", "masc nom sg of x") == [("form", "NOT-FOUND")]


def test_root_mismatch_and_group() -> None:
    assert buckets("gacchati", "verb", "pr 3rd sg of gacchati", "√xyz (go)") == [
        ("root", "ROOT-MISMATCH")
    ]
    assert buckets("gacchati", "verb", "pr 3rd sg of gacchati", "√gam (go)", "8") == [
        ("root", "ROOT-MISMATCH")
    ]
    assert buckets("gacchati", "verb", "pr 3rd sg of gacchati", "√gam (go)", "1") == []
    found = classify_row(
        mk_row("gacchati", "verb", "pr 3rd sg of gacchati", "√xyz (go)"),
        make_db(),
        "dpd",
    )
    assert found[0].roots == ["√gam"]


def test_tag_parsing_and_normalisation() -> None:
    tag = parse_tag("masc.ins.sg", "tag")
    assert tag is not None and tag.cases == {"instr"}
    tag = parse_tag("pr.3.sg", "tag")
    assert tag is not None and tag.persons == {"3rd"}
    assert parse_tag("masc.", "tag") is None
    assert parse_tag("masc nom sg of bhagavant", "dpd") is not None
    assert parse_tag("sandhi, ind + ind", "dpd") is None
    assert reading_matches(
        parse_tag("pr.3rd.sg", "tag"),  # type: ignore[arg-type]
        Reading("a", "verb", "pr 3rd sg"),
    )


def test_report_contract(tmp_path: Path) -> None:
    assert REPORT_COLUMNS == [
        "row_key",
        "source",
        "file",
        "line",
        "word",
        "pos",
        "grammar",
        "root",
        "check",
        "bucket",
        "dpd_readings",
        "dpd_roots",
    ]
    row = mk_row("gacchati", "verb", "pr 1st sg of gacchati")
    out = tmp_path / "r.tsv"
    write_report(classify_row(row, make_db(), "dpd"), out)
    lines = out.read_text(encoding="utf-8").splitlines()
    assert lines[0].split("\t") == REPORT_COLUMNS
    cols = lines[1].split("\t")
    assert len(cols) == len(REPORT_COLUMNS)
    assert cols[0] == "pat/1.md/gacchati/1"
    assert cols[-3:] == ["IMPOSSIBLE", "gacchati verb pr 3rd sg", ""]


def test_missing_form_has_no_stale_roots() -> None:
    db = make_db()
    classify_row(mk_row("gacchati", "verb", "pr 3rd sg of gacchati"), db, "dpd")
    found = classify_row(
        mk_row("zzz", "noun", "nt acc sg of zzz", "√xyz (x)"), db, "dpd"
    )
    assert found and found[0].roots == []


def test_report_escapes_cell_whitespace(tmp_path: Path) -> None:
    row = mk_row("a\tb", "noun", "nt acc sg of a")
    out = tmp_path / "r.tsv"
    write_report(classify_row(row, make_db(), "dpd"), out)
    assert "a b" in out.read_text(encoding="utf-8")


# ---------------------------------------------------------------- EXAMPLE-CONFLICT

KALLAM_SENT = "yaṃ panāniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallaṃ nu taṃ samanupassituṃ, etaṃ mama, esohamasmi, eso me attā'ti?"
KALLAM_DPD = "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, <b>kallaṃ</b> nu taṃ samanupassituṃ, etaṃ mama, eso'ham'asmi, eso me attā'ti? no h'etaṃ, bhante"
OTHER_SENT = "viññāṇaṃ na tumhākaṃ, taṃ pajahatha, tato bhikkhave dukkhaṃ"


def make_example_db() -> DpdDb:
    """DPD 20715 `kallaṃ` (ind) quotes KALLAM_DPD; the form `kallaṃ` also reads as adj `kalla`; `kallo` does not list 20715."""
    con = sqlite3.connect(":memory:")
    con.executescript(
        """
        create table lookup (lookup_key text, headwords text, grammar text);
        create table dpd_headwords (id integer, lemma_1 text, pos text, root_key text, example_1 text default '', example_2 text default '');
        create table dpd_roots (root text, root_group integer);
        insert into dpd_headwords (id, lemma_1, pos, root_key) values
          (6, 'kalla 1.1', 'adj', ''), (7, 'kalla 1.2', 'adj', '');
        """
    )
    con.execute(
        "insert into dpd_headwords (id, lemma_1, pos, root_key, example_1) values (20715, 'kallaṃ', 'ind', '', ?)",
        (KALLAM_DPD,),
    )
    con.execute(
        "insert into lookup values ('kallaṃ', '[20715, 6]', ?)",
        (json.dumps([["kalla", "adj", "nt nom sg"]]),),
    )
    con.execute(
        "insert into lookup values ('kallo', '[7]', ?)",
        (json.dumps([["kalla", "adj", "masc nom sg"]]),),
    )
    return DpdDb(con, example_matches)


def example_row(
    source: str,
    word: str,
    pos: str,
    gram: str,
    sentence: str,
    ids: tuple[int, ...] = (),
) -> Row:
    return Row(
        source,
        "docs/x.md",
        7,
        [word, pos, gram],
        word,
        pos,
        gram,
        word_cell=word,
        word_index=0,
        sentence=sentence,
        headword_ids=ids,
    )


def example_buckets(row: Row, dialect: str = "tag") -> list[str]:
    found = classify_row(row, make_example_db(), dialect)
    return [f.bucket for f in found if f.check == "example"]


def test_example_conflict_sutta_adj_against_quoting_ind() -> None:
    row = example_row("sutta", "kallaṃ", "adj", "nt.nom.sg", KALLAM_SENT, (20715,))
    assert example_buckets(row) == ["EXAMPLE-CONFLICT"]


def test_example_agreement_with_ind_gives_no_conflict() -> None:
    row = example_row("sutta", "kallaṃ", "ind", "+inf", KALLAM_SENT, (20715,))
    assert example_buckets(row) == []


def test_example_conflict_needs_the_matching_sentence() -> None:
    row = example_row("sutta", "kallaṃ", "adj", "nt.nom.sg", OTHER_SENT, (20715,))
    assert example_buckets(row) == []


def test_example_conflict_through_the_sutta_id_only() -> None:
    """`kallo` lists no 20715; only the ID cell points at it."""
    with_id = example_row("sutta", "kallo", "adj", "masc.nom.sg", KALLAM_SENT, (20715,))
    without = example_row("sutta", "kallo", "adj", "masc.nom.sg", KALLAM_SENT)
    assert example_buckets(with_id) == ["EXAMPLE-CONFLICT"]
    assert example_buckets(without) == []


PER_PAGE = """# Title

{pali}

| Pāli | POS | Grammar | English |
| --- | --- | --- | --- |
| kallaṃ | {pos} | {gram} | fit |

**Is it fit?**
"""


def per_buckets(pos: str, gram: str) -> list[str]:
    doc = Doc("per", "per.md")
    page_rows(doc, PER_PAGE.format(pali=KALLAM_SENT, pos=pos, gram=gram))
    found, _ = classify_rows(doc.rows, make_example_db(), "tag")
    return [f.bucket for f in found if f.check == "example"]


def test_example_conflict_on_a_per_page_row() -> None:
    assert per_buckets("adj", "nt.nom.sg") == ["EXAMPLE-CONFLICT"]
    assert per_buckets("ind", "-") == []


def tsv_buckets(tmp_path: Path, pos: str, gram: str) -> list[str]:
    cells = tsv_record("kallaṃ", pos)
    cells[3] = gram
    cells[HEADER_FIELDS.index("sentence")] = "<b>kallaṃ</b> nu taṃ " + KALLAM_SENT
    path = tmp_path / "pat.tsv"
    write_tsv(path, [cells])
    doc = Doc("tsv", "data/pat.tsv")
    tsv_rows(doc, path)
    found, _ = classify_rows(doc.rows, make_example_db(), "dpd")
    return [f.bucket for f in found if f.check == "example"]


def test_example_conflict_on_a_tsv_row(tmp_path: Path) -> None:
    assert tsv_buckets(tmp_path, "adj", "nt nom sg of kalla") == ["EXAMPLE-CONFLICT"]
    assert tsv_buckets(tmp_path, "ind", "ind") == []


def test_page_rows_fill_sentence_and_headword_ids() -> None:
    doc = parse(
        "# Sutta\n\n"
        "A first paragraph.\nStill the first.\n\n"
        "A second paragraph.\n\n"
        "| ID | Pāli | POS | Grammar |\n| --- | --- | --- | --- |\n"
        "| 20715 | kallaṃ | ind | - |\n| x | nu | ind | - |\n\n"
        "**An English line.**\n\n"
        "A paragraph after the bold line.\n\n"
        "| ID | Pāli | POS | Grammar |\n| --- | --- | --- | --- |\n"
        "| 6 | taṃ | pron | - |\n"
    )
    first, second, third = doc.rows
    want = "A first paragraph.\nStill the first.\nA second paragraph."
    assert first.sentence == second.sentence == want
    assert first.headword_ids == (20715,)
    assert second.headword_ids == ()
    assert third.sentence == "A paragraph after the bold line."
    assert third.headword_ids == (6,)


def test_id_and_pali_header_is_still_not_a_header() -> None:
    """`ID` is read outside HEADER_ALIASES: a two-column ID/Pāli table keeps its old (headerless) reading."""
    doc = parse("| ID | Pāli |\n| --- | --- |\n| 1 | so |\n")
    assert doc.problems == []
    assert [r.word for r in doc.rows] == ["ID", "1"]
    assert all(r.headword_ids == () for r in doc.rows)


def test_is_stub_page_row() -> None:
    """A page row with POS, Grammar and English all empty is a stub; any filled cell makes it analysed."""
    doc = parse(
        "| ID | Pāli | POS | Grammar | English |\n| --- | --- | --- | --- | --- |\n| 1 | so | | | |\n| 2 | kho | ind | | |\n| 3 | na | | | not |\n"
    )
    stub, pos_only, english_only = doc.rows
    assert is_stub(stub)
    assert not is_stub(pos_only)
    assert not is_stub(english_only)


def test_is_stub_pat_page_reads_meaning_not_case() -> None:
    """On pat pages the gloss is `meaning` (after `case`); a row with only `meaning` filled is analysed."""
    doc = Doc("pat", "docs/pat/1.md")
    page_rows(
        doc,
        "| pāḷi | pos | grammar | case | meaning |\n| --- | --- | --- | --- | --- |\n| so | | | | he |\n| ca | | | | |\n",
    )
    meaning_only, stub = doc.rows
    assert not is_stub(meaning_only)
    assert is_stub(stub)


@pytest.mark.parametrize(
    ("cell", "word"),
    [
        ("na-", "na"),
        ("-atthi", "atthi"),
        ("--cariyassa", "cariyassa"),
        ("brahma---", "brahma"),
        ("**-atthi** [ca]", "atthi"),
        ("sīla-bbata", "sīla-bbata"),
        ("- sammā", "- sammā"),
        ("-", "-"),
        ("---", "---"),
    ],
)
def test_clean_word_drops_the_part_marks(cell: str, word: str) -> None:
    assert clean_word(cell) == word


def test_old_ins_in_a_tsv_grammar_cell() -> None:
    assert dpd_grammar_problems("masc ins sg of dhamma") == ["old tag ins"]
    assert dpd_grammar_problems("masc instr sg of dhamma") == []


def test_old_part_mark_in_word_cell_is_stray() -> None:
    assert stray_problems("\\>mahārājā", "pali") == ["old part mark"]
    assert stray_problems("**\\#atthi**", "pali") == ["old part mark"]
