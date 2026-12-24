"""The public page repairs of 24 Dec 2026, checked on the real reader code.

- 25 kavya layers (translations, padaccheda, anvaya, sanjivini ...) opened
  blank, because their units hold a commentary and no verse of their own.
- the library listed "Sarga 1, Sarga 10, Sarga 2", half of it in ASCII.
- the Ashtadhyayi page printed its import markup: [[७.२.१]], <i>, "#",
  "प्रत्ययः$3$1$1##", and a "layer: ... ref -> sutrapatha/" line.
- entity-linker.js found Ramayana's "ram" inside "Bala-manorama".
"""
import json
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
ASH = ROOT / "data/vedanga/vyakarana/ashtadhyayi"
SHOWN_LAYERS = ["kashika", "siddhanta_kaumudi", "mahabhashya_patanjali", "balamanorama",
                "tattvabodhini", "nyasa", "vasu", "vasu_kaumudi"]


def node(script):
    run = subprocess.run(["node", "-e", script], capture_output=True, text=True, cwd=ROOT)
    assert run.returncode == 0, run.stderr[-3000:]
    return json.loads(run.stdout)


# ---------------------------------------------------------------- the library

LABELS = """
global.window = {};
require('./js/path-labels.js');
const w = global.window;
"""


def shelf_slugs():
    allow = json.loads((ROOT / "config/library-overrides.json").read_text())["shelf"]["allow"]
    lib = json.loads((ROOT / "data/library.json").read_text())["granthas"]
    out = []
    for g in lib:
        slug = re.sub(r"^data/|/data\.json$", "", g["path"])
        if g.get("populated") and not g.get("hidden") and any(
                slug == a or slug.startswith(a + "/") for a in allow):
            out.append([slug, g["title"]])
    return out


def test_sargas_and_kandas_sort_in_reading_order():
    r = node(LABELS + """
const by = a => a.slice().sort(w.dgeComparePathSegs);
console.log(JSON.stringify([
  by(['sarga_10', 'sarga_2', 'sarga_1']),
  by(['ayodhya_kanda_sarga_01', 'bala_kanda_sarga_02', 'yuddha_kanda_sarga_01', 'bala_kanda_sarga_01'])]));
""")
    assert r[0] == ["sarga_1", "sarga_2", "sarga_10"]
    assert r[1] == ["bala_kanda_sarga_01", "bala_kanda_sarga_02",
                    "ayodhya_kanda_sarga_01", "yuddha_kanda_sarga_01"]


def test_every_folder_and_title_on_the_public_shelf_is_in_sanskrit():
    slugs = shelf_slugs()
    assert len(slugs) > 200
    r = node(LABELS + "const slugs = " + json.dumps(slugs) + """;
const segs = new Set(); const titles = [];
slugs.forEach(([slug, title]) => {
  slug.split('/').forEach(s => { if (!w.dgeSanskritSegName(s)) segs.add(s); });
  const t = w.dgeSanskritTitle(slug, title);
  if (/[A-Za-z]/.test(t)) titles.push([slug, t]);
});
console.log(JSON.stringify([[...segs], titles]));
""")
    assert r == [[], []]


def test_a_title_already_in_sanskrit_is_left_alone():
    r = node(LABELS + """
console.log(JSON.stringify([w.dgeSanskritTitle('a/raghuvamsha/mula', 'रघुवंशम्'),
  w.dgeSanskritTitle('kavya/raghavendra_vijaya/sarga_1', 'Raghavendra Vijaya सर्गः 1'),
  w.dgeSanskritTitle('x/no_such_work/sarga_1', 'Something Else 1')]));
""")
    assert r == ["रघुवंशम्", "राघवेन्द्रविजयः — सर्गः १", "Something Else 1"]


# ------------------------------------------------------- the blank kavya layers

def between(src, start, end):
    i = src.index(start)
    return src[i:src.index(end, i)]


def test_no_text_on_the_public_shelf_opens_blank():
    """Every grantha goes through the reader's own normaliser."""
    slugs = [s for s, _ in shelf_slugs()]
    r = node("""
const any = new Proxy(function () {}, { get: (t, k) => (k === Symbol.toPrimitive ? () => '' : any),
  set: () => true, apply: () => any, construct: () => any });
global.window = new Proxy({}, { get: (t, k) => t[k], set: (t, k, v) => { t[k] = v; return true; } });
window.addEventListener = () => {}; window.location = { search: '', hash: '', pathname: '/render.html', href: 'http://x/' };
global.location = window.location;
global.document = { getElementById: () => null, querySelector: () => null, querySelectorAll: () => [],
  addEventListener: () => {}, documentElement: { style: {}, dataset: {}, classList: any }, body: any, createElement: () => any };
global.localStorage = window.localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
const print = console.log; console.log = console.warn = () => {};
const fs = require('fs');
const normalize = new Function(fs.readFileSync('js/core.js', 'utf8') + '; return dgeNormalizeGranthaData;')();
const blank = [], layer = [];
""" + "const slugs = " + json.dumps(slugs) + """;
slugs.forEach(slug => {
  const raw = JSON.parse(fs.readFileSync('data/' + slug + '/data.json', 'utf8'));
  let d; try { d = normalize(raw, 'x'); } catch (e) { blank.push([slug, String(e)]); return; }
  const units = Object.values((d && d.shlokas) || {});
  const full = units.filter(u => u && String(u.sa || u.sanskrit || u.text || '').trim());
  if (units.length && !full.length) blank.push([slug, units.length]);
});
print(JSON.stringify(blank));
""")
    assert r == []


# --------------------------------------------------------- the Ashtadhyayi page

def ash_functions():
    src = (ROOT / "js/ashtadhyayi.js").read_text()
    return "\n".join([
        "const fs = require('fs');",
        "const items = f => JSON.parse(fs.readFileSync('data/vedanga/vyakarana/ashtadhyayi/' + f + '/data.json', 'utf8')).items;",
        "const state = { sutras: items('sutrapatha'), byId: {}, script: 'devanagari' };",
        "state.sutras.forEach(s => { state.byId[s.id] = s; });",
        "const idByKaumudi = () => '1.1.1'; const tl = t => t;",
        between(src, "function esc(", "function tl("),
        between(src, "function nl2br(", "\n"),
        between(src, "function parseAdhikara(", "// Non-fatal"),
        between(src, "function stripLeakedMarkup(", "function cardHTML("),
    ])


def test_no_import_markup_reaches_the_ashtadhyayi_page():
    r = node(ash_functions() + "const layers = " + json.dumps(SHOWN_LAYERS) + """;
const left = {};
layers.forEach(f => items(f).forEach(it => {
  const html = layerHTML(f.replace('_patanjali', ''), it.sanskrit_text || '', /^vasu/.test(f));
  const text = html.replace(/<(button|span|b|i|br)( [^>]*)?>|<\\/(button|span|b|i)>/g, ' ');
  const m = text.match(/\\[\\[\\d|\\d\\]\\]|&lt;\\/?[a-z]+>|&lt;&lt;|&lt;\\{|\\{\\$|#[^H]|\\*{3,}/);
  if (m) (left[f] = left[f] || []).push(it.id + ' ' + text.substr(Math.max(0, m.index - 20), 50));
}));
console.log(JSON.stringify(left));
""")
    assert r == {}


def test_hash_marks_and_cross_references_read_as_text():
    r = node(ash_functions() + """
console.log(JSON.stringify([repairHashMarks('पूर्वस#ऊत्रेण तदर्थ#ं त #एव ङस्#Hङि'),
  linkBracketRefs('परस्मैपदेषु [[७.२.१]] इति'), linkBracketRefs('([[1.1.1]])'), linkBracketRefs('गुणे [[6.1.897]]')]));
""")
    assert r[0] == "पूर्वसूत्रेण तदर्थं त एव ङस्#Hङि"
    assert 'data-goto="7.2.1"' in r[1] and ">७.२.१</button>)" in r[1] and "[[" not in r[1]
    assert r[2].count("(") == 1
    assert r[3] == "गुणे (6.1.897)"


def test_every_governing_rule_is_a_name_and_a_sutra():
    r = node(ash_functions() + """
const bad = [], one = parseAdhikara('प्रत्ययः$3$1$1##परश्च$3$1$2');
state.sutras.forEach(s => parseAdhikara(s.adhikara).forEach(p => {
  if (/[$#]/.test(p[0]) || (p[1] && !state.byId[p[1]])) bad.push([s.id, p]); }));
console.log(JSON.stringify([one, bad.slice(0, 8), bad.length]));
""")
    assert r[0] == [["प्रत्ययः", "3.1.1"], ["परश्च", "3.1.2"]]
    assert r[1] == [], r[2]


def test_the_page_no_longer_prints_its_file_layout():
    assert "ref → sutrapatha" not in (ROOT / "js/ashtadhyayi.js").read_text()


# ------------------------------------------------------------- the entity linker

@pytest.mark.parametrize("text,ids", [
    ("Bāla-manoramā, a grammar; the rama and the gram", []),
    ("see Ram. 1.1.1 and the Rigveda", ["ramayana", "rigveda"]),
    ("रामायणे च विष्णुपुराणे", ["ramayana", "vishnu_purana"]),
])
def test_roman_names_link_only_as_whole_words(text, ids):
    r = node("""
const EL = require('./js/entity-linker.js');
const ix = EL.buildIndex(JSON.parse(require('fs').readFileSync('data/dge_entities.json', 'utf8')).entities);
console.log(JSON.stringify(EL.findMatches(""" + json.dumps(text) + """, ix).map(m => m.id)));
""")
    assert r == ids
