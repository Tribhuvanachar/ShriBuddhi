#!/usr/bin/env python3
"""Build the index the Brahma Sutra study page opens with.

    python3 tools/brahmasutra/build_study_index.py [--check]

Writes brahma_sutra/study/index.json: for every sutra its text, adhikarana,
how many passages each commentary has on it, and the number it carries in the
Shankara patha, so the page can list, search and number all 564 without
opening the 25 MB of commentaries. `--check` fails if the file is out of date.

The Shankara number comes from aligning the two sutra lists pada by pada on
their text. A sutra with no counterpart gets none; where one school's sutra is
part of another's, JOINED says which.
"""
from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "data/darshana/vedanta/dvaita/DvaitaVedantaIn/sutra_prasthana/brahma_sutra"
SHANKARA = ROOT / "data/darshana/vedanta/advaita/shankara_bhashya/brahmasutra_bhashya/bhashya/data.json"
OUT = WORK / "study/index.json"

# Sutras of this patha that are a part of a longer sutra in the Shankara patha.
JOINED = {"1.4.6": "1.4.5", "3.1.9": "3.1.8", "3.2.25": "3.2.25", "3.3.4": "3.3.3",
          "3.3.51": "3.3.50", "4.2.19": "4.2.19", "4.4.17": "4.4.17"}
# Same sutra, different place in the pada: the alignment cannot cross.
MOVED = {"4.4.5": "4.4.7"}

# What the page says where this list and the commentaries part company.
LIST_NOTES = [
    {"from": "3.1.27", "to": "3.1.28", "en":
     "Madhva's bhashya, the Tantradipika and the Sutradipika have one more sutra here, "
     "अशुद्धमिति चेन्न शब्दात्, before रेतस्सिग्योगोऽथ. This list does not carry it, so the "
     "commentaries on it stand under 3.1.27."},
    {"from": "3.2.33", "to": "3.2.43", "en":
     "Sutra 3.2.33 of this list, सामान्यात्तु, is not in Madhva's bhashya, the Tantradipika or "
     "the Sutradipika. From here to the end of the pada some commentaries may stand one sutra away."},
    {"from": "4.4.5", "to": "4.4.7", "en":
     "Madhva's bhashya, the Tantradipika and the Shankara patha order these three as "
     "ब्राह्मेण…, चितिमात्रेण…, एवमप्युपन्यासात्…. This list puts एवमप्युपन्यासात् first."},
]


def norm(s: str) -> str:
    s = s.replace("श्र्च", "श्च").replace("श्र्व", "श्व")
    s = re.sub(r"[ॐ।॥|0-9०-९\-–—\s:ः‘’“”\"'.,;?!()\[\]ऽ\u200c\u200d]", "", s).replace("ँ", "ं")
    s = re.sub("ङ्(?=[कखगघ])|ञ्(?=[चछजझ])|ण्(?=[टठडढ])|न्(?=[तथदध])|म्(?=[पफबभ])", "ं", s)
    s = re.sub(r"र्([क-ह])्\1", r"र्\1", s)
    return re.sub(r"म्$", "ं", s).replace("त्त्व", "त्व")


def align(a: list[str], b: list[str], gap: float = -0.45) -> list[tuple[int, int]]:
    """Pairs (i, j) of a global alignment of two short lists of strings."""
    n, m = len(a), len(b)
    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    step = [[""] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        best[i][0], step[i][0] = i * gap, "u"
    for j in range(1, m + 1):
        best[0][j], step[0][j] = j * gap, "l"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            r = difflib.SequenceMatcher(None, a[i - 1], b[j - 1], autojunk=False).ratio()
            best[i][j], step[i][j] = max((best[i - 1][j - 1] + 2 * r - 1, "d"),
                                         (best[i - 1][j] + gap, "u"), (best[i][j - 1] + gap, "l"))
    out, i, j = [], n, m
    while i or j:
        s = step[i][j]
        i, j = i - (s != "l"), j - (s != "u")
        if s == "d":
            out.append((i, j))
    return out[::-1]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def by_pada(pairs) -> dict[str, list[tuple[str, str]]]:
    out: dict[str, list[tuple[str, str]]] = {}
    for ref, text in pairs:
        out.setdefault(ref.rsplit(".", 1)[0], []).append((ref, text))
    return out


def shankara_numbers(sutras) -> dict[str, str]:
    theirs = []
    for x in load(SHANKARA)["items"]:
        m = re.fullmatch(r"BS_C(\d+)_S(\d+)_V(\d+)", x["id"])
        if m:
            theirs.append((".".join(str(int(g)) for g in m.groups()), x["sanskrit_text"].split("॥")[0]))
    ours, theirs = by_pada((u["ref"], u["text"]) for u in sutras), by_pada(theirs)
    out = {**JOINED, **MOVED}
    for pada, rows in ours.items():
        for i, j in align([norm(t) for _, t in rows], [norm(t) for _, t in theirs[pada]]):
            out.setdefault(rows[i][0], theirs[pada][j][0])
    return out


def build() -> str:
    work = load(WORK / "work.json")
    layers = [L for L in work["layers"] if L["slug"] != "sutra"]
    counts: dict[str, dict[str, int]] = {}
    for L in layers:
        c = counts[L["slug"]] = {}
        for u in load(WORK / L["slug"] / "data.json")["units"]:
            if u.get("kind") != "heading":
                c[u["ref"]] = c.get(u["ref"], 0) + 1
    sutras = load(WORK / "sutra/data.json")["units"]
    sh = shankara_numbers(sutras)
    studied = sorted((r for p in (WORK / "study").glob("[0-9]*.json") for r in load(p)["sutras"]),
                     key=lambda r: [int(x) for x in r.split(".")])
    head = {"schema": "brahmasutra_index_v1", "generated_by": "tools/brahmasutra/build_study_index.py",
            "layers": [{k: L[k] for k in ("slug", "title", "author", "commentary_on", "text_status") if k in L}
                       for L in layers],
            "studied": studied, "notes": LIST_NOTES}
    rows = [{"r": u["ref"], "t": u["text"], "a": u.get("adhikarana", ""), "sh": sh.get(u["ref"], ""),
             "c": [counts[L["slug"]].get(u["ref"], 0) for L in layers]} for u in sutras]
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return dump(head)[:-1] + ',"sutras":[\n' + ",\n".join(map(dump, rows)) + "\n]}\n"


def main() -> int:
    text = build()
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("index is up to date" if ok else "index is out of date: run tools/brahmasutra/build_study_index.py")
        return 0 if ok else 1
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(text.encode())} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
