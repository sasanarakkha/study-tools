"""Tests for scripts/sbs_check.py: read-only comparison of per/sutta pages with the SBS table, on a fixture DB."""

import sqlite3
import subprocess
from pathlib import Path

import pytest

from kamma.edits.scripts import sbs_sync
from scripts import sbs_check

SBS_COLS = [
    "sbs_source_1",
    "sbs_sutta_1",
    "sbs_example_1",
    "sbs_chant_pali_1",
    "sbs_chant_eng_1",
    "sbs_chapter_1",
    "sbs_source_2",
    "sbs_sutta_2",
    "sbs_example_2",
    "sbs_chant_pali_2",
    "sbs_chant_eng_2",
    "sbs_chapter_2",
    "discourses_source",
    "discourses_sutta",
    "discourses_example",
]

SENT = "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallaṃ nu taṃ samanupassituṃ?"
TABLE_HEAD = "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"


def sutta_page(
    sentence: str = SENT,
    pos: str = "ind",
    word: str = "kallaṃ",
    cite: str = "SN 22.59",
) -> str:
    return (
        f"# [{cite}](https://s.dhamma.gift/x) Anattalakkhaṇasutta\n\n"
        f"{sentence}\n\n"
        f"{TABLE_HEAD}"
        f"| {word} | {pos} | | proper |\n"
    )


class Fixture:
    def __init__(self, tmp: Path) -> None:
        self.tmp = tmp
        self.db = tmp / "dpd.db"
        self.suttas = tmp / "docs/6-pali-class/suttas"
        self.per = tmp / "docs/6-pali-class/sbs-per-analysis"
        self.suttas.mkdir(parents=True)
        self.per.mkdir(parents=True)
        self.con = sqlite3.connect(self.db)
        self.con.execute(
            "create table dpd_headwords (id integer primary key, lemma_1 text, pos text, example_1 text, example_2 text)"
        )
        cols = ", ".join(f"{c} text default ''" for c in SBS_COLS)
        self.con.execute(f"create table sbs (id integer primary key, {cols})")

    def head(
        self, hid: int, lemma: str, pos: str, ex1: str = "", ex2: str = ""
    ) -> None:
        self.con.execute(
            "insert into dpd_headwords values (?,?,?,?,?)", (hid, lemma, pos, ex1, ex2)
        )

    def sbs(self, hid: int, **cols: str) -> None:
        names = ", ".join(["id", *cols])
        marks = ", ".join("?" * (len(cols) + 1))
        self.con.execute(
            f"insert into sbs ({names}) values ({marks})", (hid, *cols.values())
        )
        self.con.commit()

    def page(self, name: str, text: str, folder: str = "suttas") -> Path:
        path = (self.suttas if folder == "suttas" else self.per) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


@pytest.fixture
def fx(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Fixture:
    f = Fixture(tmp_path)
    monkeypatch.setattr(sbs_sync, "DB", str(f.db))
    return f


def kallam(fx: Fixture, pos: str = "ind", ex1: str = "") -> None:
    fx.head(20715, "kallaṃ", pos, ex1)
    fx.sbs(
        20715,
        discourses_source="SN22.59",
        discourses_example="<b>kallaṃ</b> nu taṃ samanupassituṃ",
    )


def run(capsys: pytest.CaptureFixture[str], *argv: str | Path) -> tuple[int, list[str]]:
    code = sbs_check.main([str(a) for a in argv])
    return code, capsys.readouterr().out.splitlines()


def issues(lines: list[str], kind: str) -> list[str]:
    return [ln for ln in lines if ln.startswith(kind + " ")]


# ---------------------------------------------------------------- cites


def test_cites_shapes() -> None:
    assert sbs_check.cites("SN 12.2 / VIBH 6.1 / VIBH 4.1.1") == [
        "SN12.2",
        "VIBH6.1",
        "VIBH4.1.1",
    ]
    assert sbs_check.cites("MN 27 / 38 / 51") == ["MN27", "MN38", "MN51"]
    assert sbs_check.cites("TH 8.195 dhammika-theragāthā") == ["TH8.195"]
    assert sbs_check.cites("SN 43.14 - 43 anatasutta etc") == ["SN43.14-43"]
    assert sbs_check.cites("SN46.1 himavantasutta") == ["SN46.1"]
    assert sbs_check.cites("") == []


# ---------------------------------------------------------------- build_sentences


def test_build_sentences_continuation_and_stub() -> None:
    text = (
        "# [SN 1.1](https://x.org/a) t\n\n"
        "so gacchati\n\n"
        f"{TABLE_HEAD}"
        "| so | pron | masc.nom.sg | he |\n"
        "| stub | | | |\n\n"
        "**He goes.**\n\n"
        f"{TABLE_HEAD}"
        "| gacchati | verb | pr.3rd.sg | goes |\n"
    )
    sentences, skipped = sbs_check.build_sentences(text, "p.md", "sutta")
    assert skipped == 0
    assert len(sentences) == 1
    s = sentences[0]
    assert s.source == "SN1.1"
    assert s.translation == ""
    assert [c for c, _ in s.table] == ["so", "gacchati"]


def test_build_sentences_counts_orphan_table() -> None:
    text = f"{TABLE_HEAD}| so | pron | masc.nom.sg | he |\n"
    sentences, skipped = sbs_check.build_sentences(text, "p.md", "sutta")
    assert sentences == []
    assert skipped == 1


# ---------------------------------------------------------------- sutta mode


def test_sutta_clean_pair(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    kallam(fx)
    page = fx.page("22-59.md", sutta_page())
    code, out = run(capsys, page)
    assert code == 0
    assert not [ln for ln in out if "20715" in ln]
    assert not issues(out, "POS") and not issues(out, "PALI")


def test_sutta_pos(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    kallam(fx)
    page = fx.page("22-59.md", sutta_page(pos="adj"))
    _, out = run(capsys, page)
    pos = issues(out, "POS")
    assert len(pos) == 1 and "id 20715" in pos[0]


def test_sutta_pos_dpd_example_flag(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    kallam(fx, ex1=SENT)
    page = fx.page("22-59.md", sutta_page(pos="adj"))
    _, out = run(capsys, page)
    assert issues(out, "POS")[0].endswith(
        "DPD example = this sentence: question the key"
    )


def test_sutta_pali(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    fx.head(20715, "kallaṃ", "ind")
    fx.sbs(
        20715,
        discourses_source="SN22.59",
        discourses_example="yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallam nu taṃ samanupassituṃ?",
    )
    page = fx.page("22-59.md", sutta_page())
    _, out = run(capsys, page)
    assert len(issues(out, "PALI")) == 1


def test_sutta_orphan(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    kallam(fx)
    fx.head(9, "xxx", "ind")
    fx.sbs(
        9,
        discourses_source="SN22.59",
        discourses_example="nothing like the page text at all here",
    )
    page = fx.page("22-59.md", sutta_page())
    _, out = run(capsys, page)
    orphans = issues(out, "ORPHAN")
    assert len(orphans) == 1 and "ids 9" in orphans[0]


def test_sutta_no_sbs(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    fx.head(1, "other", "ind")
    fx.sbs(1, discourses_source="SN22.59", discourses_example="a b c d e f g")
    page = fx.page("22-59.md", sutta_page())
    _, out = run(capsys, page)
    assert len(issues(out, "NO-SBS")) == 1


def test_sutta_stub_rows_skipped(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    fx.head(5, "tasmā", "ind")
    fx.sbs(
        5,
        discourses_source="SN22.59",
        discourses_example="<b>tasmā</b> nu taṃ samanupassituṃ",
    )
    page = fx.page(
        "22-59.md",
        "# [SN 22.59](https://x.org/a) t\n\n"
        "tasmā nu taṃ samanupassituṃ\n\n"
        f"{TABLE_HEAD}| tasmā | | | |\n",
    )
    _, out = run(capsys, page)
    assert not issues(out, "POS")


def test_sutta_continuation_table(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    kallam(fx, pos="noun")
    text = (
        "# [SN 22.59](https://x.org/a) t\n\n"
        "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ,\n\n"
        f"{TABLE_HEAD}| yaṃ | pron | | which |\n\n"
        "**which is subject to change,**\n\n"
        f"{TABLE_HEAD}| kallaṃ | adj | | proper |\n"
    )
    # one sentence (the continuation joins it); the SBS example is not on it, so the
    # point here is only that the second table's POS cell reaches compare
    page = fx.page("22-59.md", text)
    sentences, _ = sbs_check.build_sentences(text, str(page), "sutta")
    assert len(sentences) == 1
    assert ("kallaṃ", "adj ") in sentences[0].table
    code, _ = run(capsys, page)
    assert code == 0


def test_sutta_collection_h2_sources(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    fx.head(1, "aa", "ind")
    fx.head(2, "bb", "ind")
    fx.sbs(1, discourses_source="SN46.1", discourses_example="<b>aa</b> bb cc dd ee")
    fx.sbs(2, discourses_source="SN46.2", discourses_example="<b>bb</b> ff gg hh ii")
    text = (
        "# Collection\n\n"
        "## [SN46.1](https://x.org/1) himavanta\n\n"
        f"aa bb cc dd ee\n\n{TABLE_HEAD}| aa | ind | | x |\n\n"
        "## [SN46.2](https://x.org/2) other\n\n"
        f"bb ff gg hh ii\n\n{TABLE_HEAD}| bb | ind | | x |\n"
    )
    sentences, _ = sbs_check.build_sentences(text, "c.md", "sutta")
    assert [s.source for s in sentences] == ["SN46.1", "SN46.2"]
    page = fx.page("coll.md", text)
    code, out = run(capsys, page)
    assert code == 0
    assert not issues(out, "ORPHAN") and not issues(out, "NO-SBS")


def test_pairing_uses_shared_compare(
    fx: Fixture, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    kallam(fx)
    calls: list[tuple] = []

    def spy(sentences, rows, label, scope):
        calls.append((sentences, rows, label, scope))
        return [sbs_sync.Issue("PALI", "7", "spy says so")], "-- {n} issues"

    monkeypatch.setattr(sbs_check, "compare", spy)
    page = fx.page("22-59.md", sutta_page())
    _, out = run(capsys, page)
    assert len(calls) == 1
    assert all(s.translation == "" for s in calls[0][0])
    assert len(calls[0][1]) == 1
    assert any("spy says so" in ln for ln in out)


def test_refuses_pat_and_tsv(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    pat = fx.tmp / "docs/6-pali-class/bhikkhu-patimokkha/x.md"
    pat.parent.mkdir(parents=True)
    pat.write_text("# x\n", encoding="utf-8")
    code, out = run(capsys, pat)
    assert code == 1 and out
    code, out = run(capsys, "data/patimokkha_word_by_word.tsv")
    assert code == 1 and out


# ---------------------------------------------------------------- per mode

CHANT = "Buddh'ādi-āmisa-pūjā"
INDEX_HEAD = "index\tpali_chant\tenglish_chant\tchapter\tlink\n"
LINK = "https://sasanarakkha.github.io/study-tools/6-pali-class/sbs-per-analysis/"


def write_index(fx: Fixture, *rows: tuple[str, str, str, str]) -> Path:
    """Index rows as (pali_chant, english_chant, chapter, link tail)."""
    lines = [
        f"{n}\t{pali}\t{eng}\t{chap}\t{LINK}{tail}"
        for n, (pali, eng, chap, tail) in enumerate(rows, start=1)
    ]
    path = fx.tmp / "sbs_index.csv"
    path.write_text(INDEX_HEAD + "\n".join(lines) + "\n", encoding="utf-8")
    return path


def per_page(
    chapter: str = "Homage to the Triple Gem",
    title: str = "Dedication of Offerings",
    cite: str = "SN 22.59",
    sentence: str = "so gacchati",
    pos: str = "pron",
) -> str:
    return (
        f"# {chapter}\n\n**{title}**\n\n{CHANT}\n\n"
        f"[{cite}](https://x.org/a)\n{sentence}\n\n"
        f"{TABLE_HEAD}| so | {pos} | masc.nom.sg | he |\n"
    )


def per_row(
    fx: Fixture,
    hid: int,
    n: str = "1",
    pos: str = "pron",
    chant: str = CHANT,
    example: str = "<b>so</b> gacchati",
    source: str = "SN22.59",
) -> None:
    fx.head(hid, f"w{hid}", pos)
    fx.sbs(
        hid,
        **{
            f"sbs_source_{n}": source,
            f"sbs_example_{n}": example,
            f"sbs_chant_pali_{n}": chant,
        },
    )


def per_index(fx: Fixture) -> Path:
    return write_index(
        fx,
        (CHANT, "Dedication of Offerings", "Homage to the Triple Gem", "per-01-x/"),
    )


def test_per_scope_from_index(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    index = per_index(fx)
    per_row(fx, 1)
    per_row(fx, 2, chant="Other-chant", example="<b>zz</b> yy xx ww")
    per_row(fx, 3, example="<b>qq</b> rr ss tt uu")
    page = fx.page("per-01-x.md", per_page(), "per")
    code, out = run(capsys, page, "--index", index)
    assert code == 0
    orphans = issues(out, "ORPHAN")
    assert len(orphans) == 1 and "ids 3" in orphans[0]


def test_per_sbs2_rows_compared(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    index = per_index(fx)
    per_row(fx, 1, n="2", pos="ind")
    page = fx.page("per-01-x.md", per_page(pos="pron"), "per")
    _, out = run(capsys, page, "--index", index)
    pos = issues(out, "POS")
    assert len(pos) == 1 and "id 1 " in pos[0]


def test_per_two_chants_one_page(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    index = write_index(
        fx,
        ("Chant-a", "Homage A", "Post", "post-patimokkha/#a"),
        ("Chant-b", "Homage B", "Post", "post-patimokkha/#b"),
    )
    per_row(fx, 1, chant="Chant-a", example="<b>aa</b> bb cc dd ee")
    per_row(fx, 2, chant="Chant-b", example="<b>ff</b> gg hh ii jj")
    page = fx.page("post-patimokkha.md", per_page(), "per")
    _, out = run(capsys, page, "--index", index)
    ids = " ".join(issues(out, "ORPHAN"))
    assert "ids 1 " in ids + " " and "ids 2 " in ids + " "


def test_per_not_in_index_skipped(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    index = per_index(fx)
    page = fx.page("not-listed.md", per_page(), "per")
    code, out = run(capsys, page, "--index", index)
    assert code == 0
    assert "skipped" in " ".join(out)
    assert not issues(out, "NO-SBS")


def meta_lines(out: list[str], word: str) -> list[str]:
    return [ln for ln in issues(out, "META") if word in ln]


def test_meta_chapter(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    index = write_index(
        fx,
        (CHANT, "Dedication of Offerings", "Thanksgiving Recitations", "per-01-x/"),
        ("Chant-2", "Sharing", "Sharing of Merits", "per-02-y/"),
    )
    per_row(fx, 1)
    per_row(fx, 2, chant="Chant-2")
    a = fx.page("per-01-x.md", per_page(chapter="Thanksgiving Recitation"), "per")
    b = fx.page(
        "per-02-y.md",
        per_page(chapter="Sharing Of Merits", title="Sharing").replace(
            CHANT, "Chant-2"
        ),
        "per",
    )
    _, out = run(capsys, a, "--index", index)
    assert len(meta_lines(out, " | chapter | ")) == 1
    _, out = run(capsys, b, "--index", index)
    assert not meta_lines(out, " | chapter | ")


def test_meta_title(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    index = write_index(
        fx,
        ("Pañca", "Five Subjects for Frequent Reflection", "Reflections", "per-35-x/"),
        ("Dhammacakkappavattana-sutta", "First Sermon", "Suttas", "per-36-y/"),
    )
    a = fx.page(
        "per-35-x.md",
        per_page(
            chapter="Reflections", title="Five Subjects for Frequent Recollection"
        ),
        "per",
    )
    b = fx.page(
        "per-36-y.md",
        per_page(chapter="Suttas", title="DhammacakkappavattanaSutta"),
        "per",
    )
    _, out = run(capsys, a, "--index", index)
    assert len(meta_lines(out, " | title | ")) == 1
    _, out = run(capsys, b, "--index", index)
    assert not meta_lines(out, " | title | ")


def test_meta_citation_grouped(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    index = per_index(fx)
    for hid in (1, 2, 3):
        per_row(fx, hid, source="SN45.8")
    per_row(fx, 4, source="Thai")
    page = fx.page("per-01-x.md", per_page(cite="DN 22.18"), "per")
    _, out = run(capsys, page, "--index", index)
    cite = meta_lines(out, " | citation | ")
    assert len(cite) == 1
    assert "DN22.18" in cite[0] and "SN45.8" in cite[0] and "3 rows" in cite[0]
    assert not [ln for ln in out if "Thai" in ln]


def test_meta_sutta_source_without_rows(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    page = fx.page("56-27.md", sutta_page(cite="SN 56.27"))
    _, out = run(capsys, page)
    assert len(meta_lines(out, "SN56.27")) == 1


def test_meta_sutta_db_source_without_page(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    kallam(fx)
    for hid in (31, 32):
        fx.head(hid, f"v{hid}", "ind")
        fx.sbs(hid, discourses_source="SN56.11", discourses_example="aa bb cc dd ee")
    page = fx.page("22-59.md", sutta_page())
    _, out = run(capsys, page)
    assert not meta_lines(out, "SN56.11")
    _, out = run(capsys, fx.suttas)
    lines = meta_lines(out, "SN56.11")
    assert len(lines) == 1 and "2 rows" in lines[0]


def git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=repo,
        check=True,
        capture_output=True,
    )


def test_since(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    kallam(fx)
    fx.head(9, "xxx", "ind")
    fx.sbs(
        9,
        discourses_source="SN22.59",
        discourses_example="nothing like the page at all",
    )
    page = fx.page("22-59.md", sutta_page())
    git(fx.tmp, "init", "-q")
    git(fx.tmp, "add", "docs")
    git(fx.tmp, "commit", "-q", "-m", "x")
    page.write_text(sutta_page(pos="adj"), encoding="utf-8")
    _, full = run(capsys, page)
    _, new = run(capsys, page, "--since", "HEAD")
    assert len(issues(full, "ORPHAN")) == 1 and len(issues(full, "POS")) == 1
    assert not issues(new, "ORPHAN") and len(issues(new, "POS")) == 1
    code, out = run(capsys, page, "--since", "no-such-rev")
    assert code == 1 and out


def test_since_page_added_after_rev(
    fx: Fixture, capsys: pytest.CaptureFixture[str]
) -> None:
    kallam(fx)
    fx.page("22-59.md", sutta_page())
    git(fx.tmp, "init", "-q")
    git(fx.tmp, "add", "docs")
    git(fx.tmp, "commit", "-q", "-m", "x")
    fx.page("22-60.md", sutta_page(pos="adj"))
    code, out = run(capsys, fx.suttas, "--since", "HEAD")
    assert code == 0
    assert len(issues(out, "POS")) == 1 and "22-60.md" in issues(out, "POS")[0]
    assert any(ln.startswith("-- 2 of 2 pages checked") for ln in out)


def test_only(fx: Fixture, capsys: pytest.CaptureFixture[str]) -> None:
    page = fx.page("56-27.md", sutta_page(cite="SN 56.27"))
    _, out = run(capsys, page, "--only", "META")
    body = [ln for ln in out if not ln.startswith(("--", " "))]
    assert body and all(ln.startswith("META") for ln in body)
