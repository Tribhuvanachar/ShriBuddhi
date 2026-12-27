"""The Bhagavata Saroddhara study: numbering, the build, and the check on its notes.

The notes are written by hand (and by AI), so tools/saroddhara/check_notes.py is
the only thing standing between a slip and the page. The second half of this file
breaks a good note in each way that checker claims to catch, and makes sure it does.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "data/Tattvavada/Itara/Bhagavata_Saroddhara/study"
sys.path.insert(0, str(ROOT / "tools/saroddhara"))
import build_study  # noqa: E402
import check_notes  # noqa: E402


def load(name):
    return json.loads((STUDY / name).read_text("utf-8"))


@pytest.fixture(scope="module")
def index():
    return load("index.json")


@pytest.fixture(scope="module")
def pages(index):
    return [load("prakarana_%02d.json" % p["n"]) for p in index["prakaranas"]]


def test_both_numberings_run_without_a_gap(index, pages):
    assert [s["n"] for s in index["shlokas"]] == list(range(1, 368))
    n = 0
    for page in pages:
        for i, shloka in enumerate(page["shlokas"], 1):
            n += 1
            assert (shloka["n"], shloka["no"]) == (n, "%d.%d" % (page["n"], i))
    assert n == 367


def test_the_first_shloka_and_the_benediction_stand_apart(pages):
    assert pages[0]["shlokas"][0]["mula"][0].startswith("नमः परस्मै पुरुषाय भूयसे")
    assert pages[0]["mangalacharana"]["text"]


def test_a_shloka_that_runs_over_the_page_is_whole(pages):
    # 296 is a prose passage with a number after each part; all five parts belong to it
    s = next(s for p in pages for s in p["shlokas"] if s["n"] == 296)
    assert len(s["mula"]) == 5
    assert s["mula"][-1].startswith("अथ कथञ्चित्") and s["mula"][-1].endswith("भवन्तु ॥")


def test_no_letter_of_a_verse_is_lost_with_its_numbers():
    lines = ["क ख ग ॥ ७ ॥ घ ङ", "च ॥ ८ ॥ छ ज ॥ २९६ ॥ १३ ॥ (६०) ॥"]
    assert build_study.verse_lines(lines) == ["क ख ग ॥", "घ ङ च ॥", "छ ज ॥"]


def test_every_verse_named_on_a_page_is_on_it_or_is_said_to_be_missing(pages):
    for page in pages:
        for s in page["shlokas"]:
            assert s.get("tika") or s.get("tika_covers") or s["n"] in GROUPED, s["n"]
            for loc in s.get("verses", []) + [q["loc"] for q in s.get("quotes", [])]:
                assert loc in page["bhagavata"], (s["n"], loc)
            for q in s.get("quotes", []):
                assert 0 <= q["after"] < len(s["tika"]), (s["n"], q)


# shlokas the print comments on together, under the first of the group
GROUPED = {15, 16, 35, 36, 54, 55, 181}


def _on(page, loc, work):
    return next(c for c in page["bhagavata"][loc]["commentaries"] if c["work"] == work)


def test_both_halves_of_350_are_there(pages):
    s = next(s for p in pages for s in p["shlokas"] if s["n"] == 350)
    assert s["mula"][0].startswith("अविद्यमानोऽप्यवभाति")


def test_a_number_split_by_a_hyphen_is_one_number():
    # the print of 12.12.68 breaks the number over a line: "६-८"
    got = build_study.segments("सत्यधर्मीया\nक ख ।। ६७ ।।\nग घ ।। ६-८ ।।", "सत्यधर्मीया")
    assert [sorted(n) for n, _ in got] == [[67], [68]]


def test_a_footnote_goes_to_the_shloka_that_bears_its_mark(pages):
    foot = {s["n"]: [build_study.flow(f["text"]) for f in s.get("footnotes", [])] for p in pages for s in p["shlokas"]}
    for (_, start), n in build_study.NOTE_OF.items():
        assert any(t.startswith(start) for t in foot[n]), (n, start)


def test_a_verse_the_book_only_echoes_is_not_called_a_quotation(pages):
    links = {(s["n"], q["loc"]) for p in pages for s in p["shlokas"] for q in s.get("quotes", [])}
    assert len(links) > 390
    for n, k in build_study.NOT_QUOTED:
        assert (n, "%d.%d.%d" % k) not in links
    for n, loc in ((58, "3.32.1"), (70, "3.31.8"), (106, "3.26.20"), (239, "6.12.10"), (289, "12.10.2")):
        assert (n, loc) in links  # these were once passed over


def test_the_tatparya_that_one_copy_leaves_out_is_linked(pages):
    for loc in ("7.14.42", "11.3.21"):
        verse = next(p["bhagavata"][loc] for p in pages if loc in p["bhagavata"])
        assert verse["commentaries"][0]["work"] == "tatparya_nirnaya"


def test_each_commentary_stands_under_the_verse_it_explains(pages):
    # 5.3 is cut into shorter passages in the two tikas than in this moola
    page = next(p for p in pages if any(s["n"] == 296 for s in p["shlokas"]))
    assert _on(page, "5.3.4", "tika_padaratnavali")["text"][0].startswith("‘अर्हसि मुहुः’")
    assert _on(page, "5.3.10", "tika_padaratnavali")["numbered"] == [13]
    # a second count in brackets after the verse number closes a passage too
    assert [n for n, _ in build_study.segments("टीका\nक ।। २० ।। (६)\nख ।। २१ ।।", "टीका")] == [{20}, {21}]
    # not in this moola, but the commentators read it there
    commented = {s["n"]: s.get("verses") for p in pages for s in p["shlokas"] if s["n"] in (287, 327)}
    assert commented == {287: ["10.101.35"], 327: ["10.101.34"]}


def test_every_commentary_has_a_name_and_an_author(index, pages):
    works = {c["work"] for p in pages for v in p["bhagavata"].values() for c in v["commentaries"]}
    assert works <= set(index["works"])
    assert all(w["name"] and w["author"] for w in index["works"].values())


def test_the_build_gives_what_is_committed():
    needed = ROOT / "data/ocr_staging/bhagavata_saroddhara"
    if not needed.exists():
        pytest.skip("the page readings are not checked out")
    r = subprocess.run([sys.executable, "tools/saroddhara/build_study.py", "--check"],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


# ---- the notes ------------------------------------------------------------

@pytest.fixture(scope="module")
def first(pages):
    idx = json.loads(check_notes.SUTRAS.read_text("utf-8"))
    return load("notes/001.json"), pages[0], pages[0]["shlokas"][0], dict(zip(idx["ids"], idx["mula"]))


def test_the_notes_hold(index):
    assert check_notes.main() is False
    assert index["notes"] == sorted(int(f.stem) for f in (STUDY / "notes").glob("*.json"))


def _word(note, key):
    return next(w for w in note["words"] if w.get(key))


def drop_a_tika_line(n): n["tika"].pop(3)
def swap_two_tika_lines(n): n["tika"][1], n["tika"][2] = n["tika"][2], n["tika"][1]
def empty_an_explanation(n): n["tika"][2][1] = ""
def drop_a_commentary(n): n["commentaries"]["2.4.12"].pop("tika_padaratnavali")
def drop_a_footnote_line(n): n["footnotes"][0].pop()
def drop_a_word(n): n["words"].pop(0)
def drop_an_anvaya_word(n): n["anvaya"].pop(0)
def drop_a_form(n): n["words"][0]["rupa"] = []
def put_words_in_a_commentators_mouth(n): _word(n, "said")["said"][0]["sa"] += " कल्पितम्"
def misnumber_a_sutra(n): _word(n, "sutras")["sutras"][0] = "1.1.1 " + _word(n, "sutras")["sutras"][0].split(" ", 1)[1]
def leave_devanagari_in_the_kannada(n): n["words"][0]["kn"] += " भगवान्"
def _compound(n): return next(x[2][0] for x in n["tika"] if len(x) > 2)
def take_apart_a_compound_that_is_not_there(n): _compound(n)["sa"] = "गजाननः"
def drop_a_vigraha(n): _compound(n)["steps"] = []
def drop_the_name_of_a_compound(n): _compound(n)["steps"][0][1] = ""
def shorten(n): n["summary_kn"][0] += "…"
def name_the_wrong_case(n): next(w for w in n["words"] if w["rupa"][-1] == "4.1")["rupa"][-1] = "3.1"


@pytest.mark.parametrize("spoil", [
    drop_a_tika_line, swap_two_tika_lines, empty_an_explanation, drop_a_commentary, drop_a_footnote_line,
    drop_a_word, drop_an_anvaya_word, drop_a_form, put_words_in_a_commentators_mouth, misnumber_a_sutra,
    leave_devanagari_in_the_kannada, take_apart_a_compound_that_is_not_there, drop_a_vigraha,
    drop_the_name_of_a_compound, shorten, name_the_wrong_case], ids=lambda f: f.__name__)
def test_the_check_catches(spoil, first):
    note, page, shloka, sutra = first
    assert check_notes.check(note, page, shloka, sutra) == []
    note = copy.deepcopy(note)
    spoil(note)
    assert check_notes.check(note, page, shloka, sutra), "a spoiled note passed"


def test_a_quoted_verse_is_studied_in_its_place(pages, first):
    sutra = first[3]
    page, shloka, own = pages[0], pages[0]["shlokas"][4], {v for p in pages for s in p["shlokas"] for v in s.get("verses", [])}
    note = load("notes/005.json")
    assert check_notes.check(note, page, shloka, sutra, own) == []
    for spoil in (lambda n: n["quoted"].clear(),
                  lambda n: n["quoted"]["1.4.30"]["words"].pop(0),
                  lambda n: n["commentaries"].pop("1.4.30"),
                  lambda n: _word(n["quoted"]["1.4.30"], "said")["said"][0].update(sa="कल्पितं वचनम्")):
        bad = copy.deepcopy(note)
        spoil(bad)
        assert check_notes.check(bad, page, shloka, sutra, own), "a spoiled quotation passed"
