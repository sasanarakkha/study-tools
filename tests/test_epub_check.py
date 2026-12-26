"""Tests for scripts/epub_check.py: epub reading, chant map, comparisons, on a tiny epub zip built in tmp_path."""

import json
import sqlite3
import zipfile
from pathlib import Path

import pytest

from scripts import epub_check

XHTML = """<?xml version="1.0" encoding="utf-8"?>
<html><head><title>{title}</title></head><body>
<h2><a href="x.xhtml">{h2}</a></h2>
<div class="subtitle">
  {sub}
</div>
{body}
</body></html>"""


def page(title: str, h2: str, sub: str, body: str) -> str:
    return XHTML.format(title=title, h2=h2, sub=sub, body=body)


def para(text: str, cls: str = "pali-hang") -> str:
    return f'<p class="{cls}">{text}</p>\n<p class="english-hang">English</p>\n'


def cite(label: str) -> str:
    return f'<div class="suttaref">\n<p>[{label}]</p>\n</div>\n'


def make_epub(tmp: Path, files: dict[str, str]) -> Path:
    path = tmp / "t.epub"
    with zipfile.ZipFile(path, "w") as z:
        for stem, text in files.items():
            z.writestr(f"OEBPS/Text/{stem}.xhtml", text)
    return path


def index_rows(*rows: tuple[int, str]) -> list[dict[str, str]]:
    return [
        {"index": str(n), "pali_chant": name, "english_chant": "", "link": ""}
        for n, name in rows
    ]


def test_markup_is_stripped(tmp_path: Path) -> None:
    body = para(
        'Yo so<a id="en3" href="e.xhtml"><sup>3</sup></a> tathāgato&#160;<span class="breathmark">’</span> arahaṁ'
    )
    epub = epub_check.read_epub(
        make_epub(tmp_path, {"a": page("A", "Alpha", "Buddh’ābhitthuti", body)})
    )
    assert epub["a"].paras == ["Yo so tathāgato ’ arahaṁ"]
    assert epub["a"].subtitles == ["Buddh’ābhitthuti"]
    assert epub["a"].h2 == "Alpha"


def test_citation_covers_paragraphs_since_previous_citation(tmp_path: Path) -> None:
    body = (
        para("one")
        + para("two")
        + cite("SN 1.1")
        + para("three")
        + cite("SN 2.2")
        + cite("MN 3")
    )
    f = epub_check.read_epub(make_epub(tmp_path, {"a": page("A", "A", "S", body)}))["a"]
    assert [(c.label, c.first, c.last) for c in f.cites] == [
        ("SN 1.1", 0, 1),
        ("SN 2.2", 2, 2),
        ("MN 3", 2, 2),  # a second citation for the same passage
    ]


def test_override_wins_and_auto_match_uses_every_file(tmp_path: Path) -> None:
    files = {
        "one": page("T", "T", "Alpha-sutta", para("x")),
        "two": page("T", "T", "Alpha sutta", para("y")),
        "odd": page("T", "T", "Something else", para("z")),
    }
    epub = epub_check.read_epub(make_epub(tmp_path, files))
    idx = index_rows((1, "Alphasutta"), (27, "Does not match"))
    got = epub_check.chant_files(idx, epub)
    assert got[1] == ["one", "two"]
    assert got[27] == epub_check.OVERRIDES[27]


def test_chapter_file_is_skipped_but_its_section_can_be_named(tmp_path: Path) -> None:
    chapter = (
        page("C", "Sec A", "Alpha", para("a1"))
        + "<h2><a>Sec B</a></h2>"
        + ('<div class="subtitle">Beta</div>' + para("b1"))
    )
    files = {
        "enumeration-of-phenomena": chapter,
        "beta": page("B", "B", "Beta", para("b1")),
    }
    epub = epub_check.read_epub(make_epub(tmp_path, files))
    assert "enumeration-of-phenomena#0" in epub
    assert epub["enumeration-of-phenomena#0"].paras == ["a1"]
    got = epub_check.chant_files(index_rows((65, "Alpha"), (66, "Beta")), epub)
    assert got[65] == ["enumeration-of-phenomena#0"]
    assert got[66] == ["beta"]  # not also the chapter file or its section


def test_not_in_epub_chant_is_listed_empty(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(epub_check, "NOT_IN_EPUB", {75})
    epub = epub_check.read_epub(
        make_epub(tmp_path, {"a": page("A", "A", "Pubbakicca", para("x"))})
    )
    got = epub_check.chant_files(index_rows((75, "Pubbakicca")), epub)
    assert got == {75: []}


# ---------------------------------------------------------------- Pāli comparison


def ct(*paras: str) -> epub_check.ChantText:
    words = [w for p in paras for w in p.split()]
    kept, key, owner = epub_check.letter_words(words)
    return epub_check.ChantText(kept, key, owner)


def test_pkey_ignores_marks_case_space_and_niggahita_form() -> None:
    k = epub_check.pkey
    assert k("Buddh’ābhitthuti") == k("buddh'ābhitthuti") == k("buddhābhitthuti")
    assert k("Dhammaṁ sa-ṅgho, ") == k("dhammaṃ saṅgho")
    assert k("n’atthi 12") == k("natthi")
    assert k("dukkhaṃ") != k("dukhaṃ")


def test_ellipsis_fragments_must_be_found_and_short_ones_are_ignored() -> None:
    own = ct("Atītaṁ n’ānvāgameyya Nappaṭikaṅkhe anāgataṁ")
    assert epub_check.check_text("atītaṃ n'ānvāgameyya … anāgataṃ", own, {})[0] == ""
    # a short fragment (under 8 letters) is not checked
    assert epub_check.check_text("atītaṃ n'ānvāgameyya … xyz", own, {})[0] == ""
    kind, _, _ = epub_check.check_text("atītaṃ … nappaṭikaṅkhe zzzzzzzz", own, {})
    assert kind == "PALI"


def test_letter_difference_is_reported_with_both_words() -> None:
    own = ct("Bhār’ādānaṁ dukkhaṁ pāṭikaṅkhā no parihāni")
    kind, other, diffs = epub_check.check_text("bhārādānaṃ dukhaṃ", own, {})
    assert (kind, other) == ("PALI", 0)
    assert diffs == [("dukhaṃ", "dukkhaṃ")]


def test_added_epub_word_is_reported_as_a_replaced_word_group() -> None:
    own = ct("vuddhi y’eva bhikkhave bhikkhūnaṁ pāṭikaṅkhā no parihāni")
    diffs = epub_check.check_text(
        "vuddhi y'eva bhikkhūnaṃ pāṭikaṅkhā no parihāni", own, {}
    )[2]
    assert diffs == [("", "bhikkhave")]


def test_sentence_of_another_chant_is_wrong_chant() -> None:
    own = ct("namo tassa bhagavato")
    other = {2: ct("handa mayaṁ buddhassa bhagavato karomase")}
    kind, n, _ = epub_check.check_text(
        "handa mayaṃ buddhassa bhagavato karomase", own, other
    )
    assert (kind, n) == ("WRONG-CHANT", 2)


def test_page_title_and_translation_are_not_sentences(tmp_path: Path) -> None:
    pg = tmp_path / "per-99-x.md"
    pg.write_text(
        "# Verses\n\n**On Protection**\n\nTāyana-gāthā\n\nhanda mayaṃ tāyana-gāthāyo bhaṇāmase\n\n"
        + HEAD
        + "| handa | ind | | now |\n\n"
        "**first line of a\n(or)\nlast line**\n\nsecond sentence\n\n"
        + HEAD
        + "| second | ind | | x |\n",
        encoding="utf-8",
    )
    got = epub_check.page_sentences(pg)
    assert [g.sentence for g in got] == [
        "handa mayaṃ tāyana-gāthāyo bhaṇāmase",
        "second sentence",
    ]
    assert [g.line for g in got] == [7, 17]


HEAD = "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"
SBS_COLS = [
    f"sbs_{what}_{n}"
    for n in (1, 2)
    for what in ("source", "sutta", "example", "chant_pali", "chant_eng", "chapter")
]


def tiny_db(tmp: Path, rows: list[tuple[int, str, str, str]]) -> sqlite3.Connection:
    """rows: (id, example_1, chant_pali_1, source_1)."""
    con = sqlite3.connect(tmp / "t.db")
    con.execute(
        "create table dpd_headwords (id integer primary key, lemma_1 text, pos text, example_1 text, example_2 text)"
    )
    cols = ", ".join(f"{c} text default ''" for c in SBS_COLS)
    con.execute(f"create table sbs (id integer primary key, {cols})")
    for hid, ex, chant, src in rows:
        con.execute("insert into dpd_headwords values (?, 'w', 'ind', '', '')", (hid,))
        con.execute(
            "insert into sbs (id, sbs_example_1, sbs_chant_pali_1, sbs_source_1) values (?,?,?,?)",
            (hid, ex, chant, src),
        )
    con.commit()
    return con


def test_check_pali_page_and_sbs_with_bold_tags(tmp_path: Path) -> None:
    per = tmp_path / "per"
    per.mkdir()
    (per / "per-01-a.md").write_text(
        "# C\n\n**A**\n\nyo so tathāgato arahaṃ\n\n"
        + HEAD
        + "| yo | pron | | who |\n\n"
        "dukhaṃ khayo\n\n" + HEAD + "| dukhaṃ | noun | | x |\n",
        encoding="utf-8",
    )
    index = [
        {
            "index": "1",
            "pali_chant": "Alpha",
            "english_chant": "A",
            "link": "https://x/per-01-a/",
        },
    ]
    texts = {1: ct("Yo so tathāgato arahaṁ", "Dukkhaṁ khayo")}
    con = tiny_db(
        tmp_path,
        [
            (1, "yo so <b>tathāgato</b> arahaṃ", "Alpha", ""),
            (2, "<b>dukhaṃ</b> khayo", "Alpha", ""),
            (3, "yo so tathāgato arahaṃ", "Other", ""),
        ],
    )
    found = epub_check.check_pali(texts, index, per, con)
    assert [(f.kind, f.diffs) for f in found] == [
        ("PAGE-PALI", [("dukhaṃ", "Dukkhaṃ")]),
        ("SBS-PALI", [("dukhaṃ", "Dukkhaṃ")]),
    ]
    assert found[1].data["ids"] == [2]


# ---------------------------------------------------------------- names


def name_fixture(tmp: Path, page_text: str) -> tuple[dict, dict, Path]:
    files = {"a": page("T", "Homage to the Buddha", "Buddh’ābhitthuti", para("x"))}
    epub = epub_check.read_epub(make_epub(tmp, files))
    per = tmp / "per"
    per.mkdir()
    (per / "per-03-a.md").write_text(page_text, encoding="utf-8")
    return epub, {3: ["a"]}, per


def idx(
    pali: str = "Buddh'ābhitthuti", eng: str = "Homage to the Buddha"
) -> list[dict[str, str]]:
    return [
        {
            "index": "3",
            "pali_chant": pali,
            "english_chant": eng,
            "link": "https://x/per-03-a/",
        }
    ]


GOOD_PAGE = (
    "# C\n\n**Homage to the Buddha**\n\nBuddh’ābhitthuti\n\n[SN 1.1](https://x)\nhanda\n\n"
    + HEAD
    + "| handa | ind | | x |\n"
)


def test_names_that_differ_only_in_niggahita_or_hyphen_pass(tmp_path: Path) -> None:
    epub, files, per = name_fixture(tmp_path, GOOD_PAGE)
    assert epub_check.check_names(idx("Buddhābhitthuti"), epub, files, per) == []


def test_pali_name_letter_difference_is_reported(tmp_path: Path) -> None:
    epub, files, per = name_fixture(tmp_path, GOOD_PAGE)
    got = epub_check.check_names(idx("Buddh'ābhithuti"), epub, files, per)
    assert [(f.kind, f.diffs) for f in got] == [
        ("NAME", [("Buddh'ābhithuti", "Buddh’ābhitthuti")])
    ]
    assert got[0].data["column"] == "pali_chant"


def test_english_name_case_difference_is_reported(tmp_path: Path) -> None:
    epub, files, per = name_fixture(tmp_path, GOOD_PAGE)
    got = epub_check.check_names(idx(eng="Homage to The Buddha"), epub, files, per)
    assert [f.data["column"] for f in got] == ["english_chant"]


def test_page_titles_are_checked(tmp_path: Path) -> None:
    bad = GOOD_PAGE.replace(
        "**Homage to the Buddha**", "**Homage to The Buddha**"
    ).replace("\nBuddh’ābhitthuti\n", "\nBuddhābhitthutti\n")
    epub, files, per = name_fixture(tmp_path, bad)
    got = epub_check.check_names(idx(), epub, files, per)
    assert sorted(str(f.data["what"]) for f in got) == ["english", "pali"]
    assert {f.data["line"] for f in got} == {3, 5}


def test_page_with_one_bold_pali_line_accepts_either_name(tmp_path: Path) -> None:
    page_text = (
        "# C\n\n**Buddhābhitthuti**\n\n[SN 1.1](https://x)\nhanda\n\n"
        + HEAD
        + "| handa | ind | | x |\n"
    )
    epub, files, per = name_fixture(tmp_path, page_text)
    assert epub_check.check_names(idx(), epub, files, per) == []


# ---------------------------------------------------------------- citations


def agree(a: str, b: str) -> bool:
    ours = epub_check.cite_tokens(a)
    return not epub_check.cite_unmatched(ours, epub_check.cite_tokens(b))


def test_number_prefix_at_a_dot_boundary_agrees() -> None:
    assert agree("DN16", "DN 16.21")
    assert agree("DN16.21", "DN 16")
    assert not agree("SN12.2", "SN 12.21")  # 12.2 is not a prefix of 12.21 at a `.`


def test_alias_agrees_both_ways() -> None:
    assert agree("TH251", "Thag 16.4")
    assert agree("Thag 16.4", "TH251")
    assert agree("SNP13", "Snp 2.1")
    assert agree("khp 7", "Kp 7")
    assert agree("DS1", "Dhs 1")
    assert not agree("TH251", "Thag 16.10")


def test_different_sutta_is_a_difference() -> None:
    assert not agree("SN45.8", "DN 22")


def test_ranges_ampersand_and_extra_epub_parallels() -> None:
    assert epub_check.cite_tokens("Dhp 277-279") == ["DHP277", "DHP278", "DHP279"]
    assert agree("DHP154", "Dhp 153-154")
    assert agree("AN8.79", "AN 6.22 & AN 8.79")
    assert agree("VIBH6.1", "Vibh 6 / SN 12.2")  # the epub lists more parallels: fine
    assert agree("SN12.2 / VIBH6.1 / VIBH4.1.1", "Vibh 6 / SN 12.2")  # so may the page


def test_tradition_label_is_compared_as_text() -> None:
    assert epub_check.cite_tokens("Sri Lanka") == ["SRILANKA"]
    assert agree("Thai", "THAI")
    assert not agree("Thai", "Trad")


def cite_epub(tmp: Path) -> tuple[dict, dict]:
    body = (
        para("Yo so tathāgato arahaṁ")
        + cite("SN 12.2 / Vibh 6")
        + para("Dukkhaṁ khayo")
        + cite("DN 22")
        + para("Dukkhaṁ khayo")
        + cite("MN 10")
    )
    epub = epub_check.read_epub(
        make_epub(tmp, {"a": page("T", "Alpha", "Alpha", body)})
    )
    return epub, {1: ["a"]}


def cite_page(tmp: Path, label1: str, label2: str) -> Path:
    per = tmp / "per"
    per.mkdir()
    (per / "per-01-a.md").write_text(
        f"# C\n\n**A**\n\n[{label1}](https://x)\nyo so tathāgato arahaṃ\n\n"
        + HEAD
        + "| yo | pron | | who |\n\n"
        + f"[{label2}](https://x)\ndukkhaṃ khayo\n\n"
        + HEAD
        + "| dukkhaṃ | noun | | x |\n",
        encoding="utf-8",
    )
    return per


def cite_index() -> list[dict[str, str]]:
    return [
        {
            "index": "1",
            "pali_chant": "Alpha",
            "english_chant": "Alpha",
            "link": "https://x/per-01-a/",
        }
    ]


def test_page_cite_reported_only_when_the_epub_has_no_partner(tmp_path: Path) -> None:
    epub, files = cite_epub(tmp_path)
    per = cite_page(tmp_path, "SN 12.2", "AN 5.1")
    con = tiny_db(tmp_path, [])
    got = epub_check.check_cites(
        epub_check.Passages(epub, files), cite_index(), per, con
    )
    assert [(f.kind, f.diffs, f.data["line"]) for f in got] == [
        ("PAGE-CITE", [("AN 5.1", "DN 22")], 12)
    ]


def test_passage_found_twice_agrees_if_any_occurrence_agrees(tmp_path: Path) -> None:
    epub, files = cite_epub(tmp_path)
    per = cite_page(
        tmp_path, "SN 12.2", "MN 10"
    )  # "Dukkhaṁ khayo" is under DN 22 and MN 10
    con = tiny_db(tmp_path, [])
    got = epub_check.check_cites(
        epub_check.Passages(epub, files), cite_index(), per, con
    )
    assert got == []


def test_sbs_cite_compared_with_the_epub_citation_of_its_example(
    tmp_path: Path,
) -> None:
    epub, files = cite_epub(tmp_path)
    per = tmp_path / "per"
    per.mkdir()
    con = tiny_db(
        tmp_path,
        [
            (1, "yo so <b>tathāgato</b> arahaṃ", "Alpha", "VIBH6.1"),
            (2, "yo so tathāgato arahaṃ", "Alpha", "SN45.8"),
            (3, "yo so tathāgato arahaṃ", "Alpha", ""),
        ],
    )
    got = epub_check.check_cites(
        epub_check.Passages(epub, files), cite_index(), per, con
    )
    assert [(f.kind, f.diffs, f.data["ids"]) for f in got] == [
        ("SBS-CITE", [("SN45.8", "SN 12.2 / Vibh 6")], [2])
    ]


# ---------------------------------------------------------------- corpus lookup (task 2.1)

PASSAGE = "Yo ca buddhañca dhammañca saṅghañca saraṇaṃ gato"
OTHER = "Sabbapāpassa akaraṇaṃ kusalassa upasampadā sacittapariyodapanaṃ"


def bilara(
    tmp: Path,
    files: dict[str, dict[str, str]],
    refs: dict[str, dict[str, str]] | None = None,
) -> Path:
    """A tiny bilara tree: root files (`sn/sn12/sn12.2` -> segments) and optional reference files; returns the `root/pli/ms/sutta` folder."""
    root = tmp / "bilara" / "root" / "pli" / "ms" / "sutta"
    for rel, segs in files.items():
        p = root / f"{rel}_root-pli-ms.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(segs, ensure_ascii=False), encoding="utf-8")
    for rel, segs in (refs or {}).items():
        p = (
            tmp
            / "bilara"
            / "reference"
            / "pli"
            / "ms"
            / "sutta"
            / f"{rel}_reference.json"
        )
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(segs), encoding="utf-8")
    return root


def test_corpus_epub_citation_verified(tmp_path: Path) -> None:
    root = bilara(
        tmp_path,
        {
            "sn/sn12/sn12.2": {
                "sn12.2:1.1": "Yo ca buddhañca dhammañca, saṅghañca saraṇaṁ gato;"
            },
            "mn/mn7": {"mn7:1.1": OTHER},
        },
    )
    verdict, scores = epub_check.Corpus(root).verdict(PASSAGE, ["MN7"], ["SN12.2"])
    assert verdict == "epub-verified"
    assert scores == {"SN12.2": 1.0, "MN7": 0.0}


def test_corpus_epub_error_when_only_ours_holds_the_passage(tmp_path: Path) -> None:
    root = bilara(
        tmp_path,
        {"sn/sn12/sn12.2": {"sn12.2:1.1": OTHER}, "mn/mn7": {"mn7:1.1": PASSAGE}},
    )
    verdict, _ = epub_check.Corpus(root).verdict(PASSAGE, ["MN7"], ["SN12.2"])
    assert verdict == "epub-error"


def test_corpus_judge_when_neither_is_found_or_outside_sutta(tmp_path: Path) -> None:
    root = bilara(tmp_path, {"sn/sn12/sn12.2": {"sn12.2:1.1": OTHER}})
    verdict, scores = epub_check.Corpus(root).verdict(
        PASSAGE, ["THAI"], ["SN12.2", "VIBH6"]
    )
    assert verdict == "judge"
    assert scores == {"SN12.2": 0.0, "VIBH6": None, "THAI": None}


def test_corpus_range_file_resolves(tmp_path: Path) -> None:
    root = bilara(
        tmp_path,
        {
            "kn/dhp/dhp273-289": {"dhp277:1": PASSAGE},
            "an/an1/an1.1-10": {"an1.5:1": OTHER},
            "kn/dhp/dhp1-20": {"dhp1:1": OTHER},
        },
    )
    corpus = epub_check.Corpus(root)
    assert [p.name for p in corpus.files("DHP277")] == ["dhp273-289_root-pli-ms.json"]
    assert [p.name for p in corpus.files("AN1.5")] == ["an1.1-10_root-pli-ms.json"]
    assert corpus.files("DHP300") == []


def test_corpus_bare_snp_number_is_sequential_sutta_or_verse(tmp_path: Path) -> None:
    files = {f"kn/snp/vagga1/snp1.{k}": {f"snp1.{k}:1.1": OTHER} for k in range(1, 4)}
    files["kn/snp/vagga2/snp2.1"] = {"snp2.1:1.1": PASSAGE}
    refs = {"kn/snp/vagga2/snp2.1": {"snp2.1:1.1": "ms18Sn_260, vnp222, vns224"}}
    corpus = epub_check.Corpus(bilara(tmp_path, files, refs))
    assert [p.name for p in corpus.files("SNP4")] == [
        "snp2.1_root-pli-ms.json"
    ]  # 4th sutta in order
    assert [p.name for p in corpus.files("SNP222")] == [
        "snp2.1_root-pli-ms.json"
    ]  # PTS verse 222
    assert corpus.score(PASSAGE, "SNP222") == 1.0


def test_corpus_same_sutta_under_another_numbering_is_kept(tmp_path: Path) -> None:
    files = {f"kn/snp/vagga1/snp1.{k}": {f"snp1.{k}:1.1": OTHER} for k in range(1, 4)}
    files["kn/snp/vagga2/snp2.1"] = {"snp2.1:1.1": OTHER}
    refs = {"kn/snp/vagga2/snp2.1": {"snp2.1:1.1": "vnp222"}}
    corpus = epub_check.Corpus(bilara(tmp_path, files, refs))
    verdict, _ = corpus.verdict(PASSAGE, ["SNP4"], ["SNP222"])  # sutta no. vs verse no.
    assert verdict == "same-sutta"


# ---------------------------------------------------------------- proposals (task 2.2)


def pali_fixture(
    tmp: Path, sentence: str, cell: str, epub_text: str, sbs: str = ""
) -> tuple[list[epub_check.Finding], sqlite3.Connection]:
    """check_pali findings for one page sentence (with one table cell) and one SBS example, against one epub paragraph."""
    per = tmp / "per"
    per.mkdir()
    (per / "per-01-a.md").write_text(
        f"# C\n\n**A**\n\n{sentence}\n\n" + HEAD + f"| {cell} | noun | | x |\n",
        encoding="utf-8",
    )
    index = [
        {
            "index": "1",
            "pali_chant": "Alpha",
            "english_chant": "A",
            "link": "https://x/per-01-a/",
        }
    ]
    con = tiny_db(tmp, [(7, sbs, "Alpha", "")] if sbs else [])
    found = epub_check.check_pali({1: ct(epub_text)}, index, per, con)
    return found, con


def test_page_word_fix_keeps_page_conventions_and_fixes_the_table_cell(
    tmp_path: Path,
) -> None:
    found, _ = pali_fixture(
        tmp_path, "bhār'ādānaṃ dukhaṃ loke", "dukhaṃ", "Bhār’ādānaṁ dukkhaṁ loke"
    )
    item = epub_check.page_pali_item(found[0], "E1")
    assert item.cls == "RULE"
    assert [(e["line"], e["new"]) for e in item.edits] == [
        (5, "bhār'ādānaṃ dukkhaṃ loke"),  # `'`, `ṃ` and lower case kept
        (9, "| dukkhaṃ | noun | | x |"),
    ]


def test_page_fix_that_adds_a_word_is_judge(tmp_path: Path) -> None:
    found, _ = pali_fixture(
        tmp_path,
        "vuddhi y'eva bhikkhūnaṃ pāṭikaṅkhā",
        "vuddhi",
        "vuddhi y’eva bhikkhave bhikkhūnaṁ pāṭikaṅkhā",
    )
    item = epub_check.page_pali_item(found[0], "E1")
    assert item.cls == "JUDGE"
    assert "adds or removes words" in item.reasons


def test_sbs_change_crossing_a_bold_boundary_is_judge(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    found, con = pali_fixture(
        tmp_path,
        "kāko chuḍḍho kaliṅgaraṃ",
        "kāko",
        "Kāko chuḍḍho kaliṅgaraṁ",
        sbs="kāko chud<b>dho</b> kaliṅgaraṃ",
    )
    monkeypatch.setattr(epub_check.sbs_sync, "DB", str(tmp_path / "t.db"))
    sbs = [f for f in found if f.kind == "SBS-PALI"]
    item = epub_check.sbs_pali_item(sbs[0], "E1", con)
    assert item.cls == "JUDGE"
    assert "the change crosses a <b> boundary" in item.reasons
    assert item.edits == []


def test_sbs_fix_keeps_bold_and_stores_a_dry_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    found, con = pali_fixture(
        tmp_path,
        "kāko chuḍḍho kaliṅgaraṃ",
        "kāko",
        "Kāko chuḍḍho kaliṅgaraṁ",
        sbs="kāko <b>chuddho</b> kaliṅgaraṃ",
    )
    monkeypatch.setattr(epub_check.sbs_sync, "DB", str(tmp_path / "t.db"))
    item = epub_check.sbs_pali_item(
        [f for f in found if f.kind == "SBS-PALI"][0], "E1", con
    )
    assert item.cls == "RULE"
    (edit,) = item.edits
    assert edit["new"] == "kāko <b>chuḍḍho</b> kaliṅgaraṃ"
    assert "dry run" in str(edit["dry_run"])
    assert str(edit["command"]).startswith(epub_check.SBS_SET + " 7 ")


def test_sandhi_and_large_word_changes_are_judge() -> None:
    reasons = epub_check.word_change_reasons
    assert reasons("dukhaṃ", "dukkhaṃ") == []
    assert reasons("balibaddho'va", "balibaddo'va") == []  # not beside the apostrophe
    assert reasons("yatha-indakhīlo", "yath-indakhīlo") == [
        "sandhi: letters added or dropped beside a hyphen or apostrophe"
    ]
    assert "large change in a word" in reasons(
        "mah'ānisaṃsā'ti", "mah'ānisaṃsā'ānāpānassati"
    )


def test_rename_edits_the_index_and_every_db_row_for_both_columns(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    con = tiny_db(tmp_path, [(1, "x", "Devā-ārādhanā", ""), (2, "y", "Other", "")])
    con.execute("update sbs set sbs_chant_pali_2 = 'Devā-ārādhanā' where id = 2")
    con.commit()
    monkeypatch.setattr(epub_check.sbs_sync, "DB", str(tmp_path / "t.db"))
    f = epub_check.Finding(
        "NAME",
        49,
        "index row 49 pali_chant",
        "Devā-ārādhanā",
        [("Devā-ārādhanā", "Deva-ārādhanā")],
        data={"target": "index", "row": 49, "column": "pali_chant"},
    )
    item = epub_check.name_item(f, "E1", con, {49: {"pali_chant": "Devā-ārādhanā"}})
    assert [(e["target"], e.get("id"), e["column"], e["new"]) for e in item.edits] == [
        ("index", None, "pali_chant", "Deva-ārādhanā"),
        ("db", 1, "sbs_chant_pali_1", "Deva-ārādhanā"),
        ("db", 2, "sbs_chant_pali_2", "Deva-ārādhanā"),
    ]


def test_off_limits_columns_are_never_written() -> None:
    for col in ("pat_example", "discourses_source"):
        with pytest.raises(ValueError):
            epub_check.db_edit(1, col, "a", "b")


def test_page_cite_fix_changes_only_the_link_markup(tmp_path: Path) -> None:
    root = bilara(tmp_path, {"an/an3/an3.155": {"an3.155:1": PASSAGE}})
    pg = tmp_path / "per-63-x.md"
    pg.write_text(
        "x\n[AN 3.156](https://s.dhamma.gift/an/an3/index.html#an3.156) [v 1]\n"
    )
    f = epub_check.Finding(
        "PAGE-CITE",
        63,
        "per-63:2",
        "AN 3.156",
        data={
            "path": str(pg),
            "line": 2,
            "epub": ["AN 3.155"],
            "verdict": "epub-verified",
        },
    )
    item = epub_check.page_cite_item(f, "E1", epub_check.Corpus(root))
    assert isinstance(item, epub_check.Item) and item.cls == "RULE"
    assert item.edits[0]["new"] == (
        "[AN 3.155](https://s.dhamma.gift/an/an3/index.html#an3.155) [v 1]"
    )


def test_sbs_cite_follows_the_epub_when_the_page_agrees(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = bilara(
        tmp_path,
        {"dn/dn22": {"dn22:1": PASSAGE}, "sn/sn45/sn45.8": {"sn45.8:1": OTHER}},
    )
    con = tiny_db(tmp_path, [(5, PASSAGE, "Alpha", "SN45.8")])
    monkeypatch.setattr(epub_check.sbs_sync, "DB", str(tmp_path / "t.db"))
    f = epub_check.Finding(
        "SBS-CITE",
        22,
        "5 sbs_source_1",
        "SN45.8",
        data={
            "ids": [5],
            "column": "sbs_source_1",
            "example": PASSAGE,
            "epub": ["DN 22"],
        },
    )
    page_says = epub_check.PageSentence(PASSAGE, 9, "DN 22.18", 8)
    item = epub_check.sbs_cite_item(f, "E1", con, epub_check.Corpus(root), [page_says])
    assert isinstance(item, epub_check.Item) and item.cls == "RULE"
    assert [(e["id"], e["new"]) for e in item.edits] == [(5, "DN22")]
    # with no page sentence the corpus decides: SN 45.8 does not hold the passage, DN 22 does
    item2 = epub_check.sbs_cite_item(f, "E2", con, epub_check.Corpus(root), [])
    assert isinstance(item2, epub_check.Item) and item2.new == "DN22"


# ---------------------------------------------------------------- audit cross-check (task 2.3)

AUDIT_TEXT = """# Audit

## 03 — Homage

`per-03-a.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 03-09 | 90 |  | Pāḷi chant text: `sabyañjaṇaṃ` → `sabyañjanaṃ` | B-Q1 | keep (8) |
| 03-10 | 95 | `sabyañjaṇaṃ` | Grammar ∅ → `adj` | B-P1 | keep (8) |

### H. Data to re-verify

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-03-a.md:91 | `kevalaṃ` | should be `kevālaṃ` | `kevālaṃ` | 6 |
"""


def audit_item(*edits: tuple[int, str, str]) -> epub_check.Item:
    item = epub_check.Item("E1", "PAGE-PALI", "RULE", 3, "per-03-a.md:90", "", "", "")
    item.edits = [
        {"target": "page", "path": "docs/per-03-a.md", "line": n, "old": o, "new": w}
        for n, o, w in edits
    ]
    return item


def test_audit_rows_that_agree_close_and_rows_on_other_cells_are_requoted(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.md").write_text(AUDIT_TEXT, encoding="utf-8")
    item = audit_item(
        (90, "sātthaṃ sabyañjaṇaṃ kevala", "sātthaṃ sabyañjanaṃ kevala"),
        (95, "| sabyañjaṇaṃ | adj | | x |", "| sabyañjanaṃ | adj | | x |"),
    )
    rows = epub_check.audit_rows(tmp_path / "a.md")
    counts = epub_check.cross_check(
        [item], rows, epub_check.Corpus(bilara(tmp_path, {}))
    )
    assert [(a["tag"], a["id"]) for a in item.audit] == [
        ("closes-audit", "03-09"),
        ("requote-audit", "03-10"),
    ]
    assert item.cls == "RULE" and counts["closes-audit"] == 1


def test_audit_row_with_another_reading_conflicts_and_makes_the_item_judge(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.md").write_text(AUDIT_TEXT, encoding="utf-8")
    item = audit_item((91, "kevalaṃ paripuṇṇaṃ", "kevalā paripuṇṇaṃ"))
    rows = epub_check.audit_rows(tmp_path / "a.md")
    assert rows[-1].id.startswith("L") and (rows[-1].file, rows[-1].line) == (
        "per-03-a.md",
        91,
    )
    epub_check.cross_check([item], rows, epub_check.Corpus(bilara(tmp_path, {})))
    assert [a["tag"] for a in item.audit] == ["conflicts-audit"]
    assert item.cls == "JUDGE"


def test_rendered_judge_item_shows_its_recommended_edits() -> None:
    item = {
        "id": "E0001",
        "kind": "SBS-PALI",
        "class": "JUDGE",
        "chant": 1,
        "location": "7 sbs_example_1",
        "old": "a",
        "new": "b",
        "evidence": "a → b",
        "reasons": ["sandhi"],
        "edits": [],
        "recommendation": "edit",
        "reason": "why",
        "manual": True,
        "rec_edits": [
            {
                "target": "db",
                "id": 7,
                "column": "sbs_example_1",
                "old": "x\ny",
                "new": "z",
            },
            {"target": "page", "path": "p.md", "line": 3, "old": "q", "new": "r"},
        ],
    }
    md = epub_check.render_md({"kept": {}, "items": [item]})
    assert "- recommended edit: 7 sbs_example_1: `x / y` → `z`" in md
    assert "- recommended edit: p.md:3: `q` → `r`" in md
    assert "- manual: yes" in md


# ---------------------------------------------------------------- task 4.7: untabled lines, italics, second epub, stable ids


def test_untabled_line_is_a_sentence_but_title_citation_bold_and_nav_are_not(
    tmp_path: Path,
) -> None:
    pg = tmp_path / "per-99-x.md"
    pg.write_text(
        "# Teachings\n\n**Four References**\n\nCattāro mahāpadesā\n\n"
        "[AN 4.180](https://s.dhamma.gift/an/an4/index.html#an4.180)\n"
        "ekaṃ samayaṃ bhagavā bhoganagare\n\n"
        "**On one occasion the Blessed One was dwelling at Bhoganagara.**\n\n"
        "katame bhikkhave\n\n" + HEAD + "| katame | pron | | which |\n\n"
        "**What, monks?**\n\n"
        "tail line one\ntail line two\n\n"
        "[← previous](per-98.md) | [index](../x.md) | [next →](per-100.md)\n",
        encoding="utf-8",
    )
    got = epub_check.page_sentences(pg)
    assert [(g.sentence, g.line, g.untabled) for g in got] == [
        ("ekaṃ samayaṃ bhagavā bhoganagare", 8, True),
        ("katame bhikkhave", 12, False),
        ("tail line one\ntail line two", 20, True),
    ]
    assert got[0].label == "" and got[0].cite_line == 0


def test_italic_line_is_english_never_pali(tmp_path: Path) -> None:
    pg = tmp_path / "pubbakicca-analysis.md"
    pg.write_text(
        "# Pubba-kicca\n\nokāsaṃ me bhante\n\n"
        + HEAD
        + "| okāsaṃ | noun | | permission |\n\n"
        "**May the elder give me permission.**\n\n"
        "*may the senior please give me permission.*\n\n"
        "[thera: karomi okāsaṃ.]\n\n" + HEAD + "| thera | noun | | elder |\n\n"
        "**Elder: I give permission.**\n\n"
        "*[eldest: i give permission.]*\n",
        encoding="utf-8",
    )
    got = epub_check.page_sentences(pg)
    assert [g.sentence for g in got] == [
        "okāsaṃ me bhante",
        "[thera: karomi okāsaṃ.]",
    ]
    assert not any(g.untabled for g in got)


def test_untabled_line_difference_is_reported_and_fixed_on_the_line_only(
    tmp_path: Path,
) -> None:
    per = tmp_path / "per"
    per.mkdir()
    (per / "per-01-a.md").write_text(
        "# C\n\n**A**\n\nbhoganagare viharati dukhaṃ\n\n**Translation.**\n",
        encoding="utf-8",
    )
    index = [
        {
            "index": "1",
            "pali_chant": "Alpha",
            "english_chant": "A",
            "link": "https://x/per-01-a/",
        }
    ]
    con = tiny_db(tmp_path, [])
    found = epub_check.check_pali(
        {1: ct("bhoganagare viharati dukkhaṁ")}, index, per, con
    )
    assert [(f.kind, f.data["untabled"]) for f in found] == [("PAGE-PALI", True)]
    item = epub_check.page_pali_item(found[0], "E1")
    assert item.untabled and item.as_json()["untabled"] is True
    assert item.cls == "RULE"
    assert [(e["line"], e["new"]) for e in item.edits] == [
        (5, "bhoganagare viharati dukkhaṃ")
    ]


def second_epub(tmp: Path) -> Path:
    path = tmp / "nt.epub"
    body = (
        '<html><body><h1>Pāli</h1><p class="intro">〈 opening 〉</p>'
        "<p>namo tassa [3x]</p><p>[MN 6]</p><ul><li>Saṅghatthera: okāsaṃ</li></ul>"
        "<h1>English</h1><p>Homage to him</p></body></html>"
    )
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("OEBPS/Text/pubba-bhaga.xhtml", body)
        z.writestr("OEBPS/Text/cover.xhtml", "<html><body></body></html>")
    return path


def test_second_epub_reads_first_h1_section_pali_only(tmp_path: Path) -> None:
    got = epub_check.read_second(second_epub(tmp_path), ["pubba-bhaga"])
    assert list(got) == ["nt:pubba-bhaga"]
    assert got["nt:pubba-bhaga"].paras == [
        "opening",
        "namo tassa",
        "Saṅghatthera: okāsaṃ",
    ]


def test_second_stems_join_the_chant_files_and_names_skip_them(
    tmp_path: Path,
) -> None:
    epub = epub_check.read_epub(
        make_epub(
            tmp_path,
            {
                "passage-on-preliminary-paying-of-homage-protective": page(
                    "A", "Namo tassa", "Pubba-bhāga", para("namo tassa")
                )
            },
        )
    )
    epub.update(epub_check.read_second(second_epub(tmp_path), ["pubba-bhaga"]))
    index = index_rows((76, "Pubba-bhāga"), (77, "Siluddesa"))
    got = epub_check.chant_files(index, epub)
    assert got[76] == [
        "passage-on-preliminary-paying-of-homage-protective",
        "nt:pubba-bhaga",
    ]
    assert got[77] == []  # its second-source stems were not read here
    ct76 = epub_check.chant_text(epub, got[76])
    assert "okāsaṃ" in ct76.words
    names = epub_check.check_names(index, epub, got, tmp_path / "none")
    assert [f for f in names if f.chant == 76 and "pali" in f.where] == []


def item_at(iid: str, location: str, old: str) -> epub_check.Item:
    return epub_check.Item(iid, "PAGE-PALI", "RULE", 5, location, old, "", "")


def test_ids_stay_stable_new_ones_follow_the_old_maximum(tmp_path: Path) -> None:
    prev = tmp_path / "p.json"
    kept_a, kept_b = item_at("E0003", "per-05.md:9", "a"), item_at("E0007", "x 1", "b")
    prev.write_text(
        json.dumps(
            {
                "items": [
                    kept_a.as_json(),
                    item_at("E0005", "gone.md:1", "z").as_json(),
                    kept_b.as_json(),
                ]
            }
        ),
        encoding="utf-8",
    )
    fresh = [
        item_at("E0001", "x 1", "b"),
        item_at("E0002", "new.md:2", "n"),
        item_at("E0003", "per-05.md:9", "a"),
        item_at("E0004", "new.md:3", "m"),
    ]
    epub_check.stable_ids(fresh, prev)
    assert [i.id for i in fresh] == ["E0007", "E0008", "E0003", "E0009"]
    epub_check.stable_ids(
        fresh, tmp_path / "missing.json"
    )  # no file: ids unchanged in order
    assert [i.id for i in fresh][:1] == ["E0001"]
