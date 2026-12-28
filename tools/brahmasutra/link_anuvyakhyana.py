#!/usr/bin/env python3
"""Point each sutra's Anuvyakhyana link at the verse that treats it.

    python3 tools/brahmasutra/link_anuvyakhyana.py          # rewrite the links
    python3 tools/brahmasutra/link_anuvyakhyana.py --check  # say if any is out of date

The verses of the Anuvyakhyana are numbered through each pada, so its 3.1.4 is
the fourth verse on the pada and not the verse on sutra 3.1.4. The link goes to
the first of these that exists, and `at` says which it is, so that the page can
tell the reader:

    sutra    the verse where the sutra itself is printed, between two oms
    section  the first verse of the sutra's adhikarana
    pada     the first verse on the pada; the sutra is not named there
"""
from __future__ import annotations

import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_study_index import WORK, norm  # noqa: E402

MULA = WORK.parent / "anuvyakhyana_sudha/mula"
LINK = "grantha.html?work=anuvyakhyana_sudha#ref="
# Later matter numbered on after the verses of a pada: not Madhva's verse.
APPENDED = {"गुर्वर्थदीपिका", "प्रश्न-उत्तर"}
OM = re.compile(r"ॐ([^ॐ]{3,300})ॐ")


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def verses() -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for part in sorted(MULA.glob("part-*.json")):
        for u in load(part)["units"]:
            if u.get("adhikarana") not in APPENDED:
                out.setdefault(u["ref"].rsplit(".", 1)[0], []).append(u)
    for units in out.values():
        units.sort(key=lambda u: int(u["ref"].rsplit(".", 1)[1]))
    return out


def section(name: str) -> str:
    """A section name without its number, its bracketed part or its ending."""
    return re.sub(r"(ा?धिकरण.*)$", "", norm(re.sub(r"\([^)]*\)", "", name or "")))


def like(a: str, b: str, least: float) -> bool:
    return bool(a and b) and (a == b or SequenceMatcher(None, a, b, autojunk=False).ratio() >= least)


def links() -> dict[str, dict]:
    by_pada = verses()
    sutras = load(WORK / "sutra/data.json")["units"]
    named: dict[str, str] = {}
    for pada, units in by_pada.items():
        ours = [s for s in sutras if s["ref"].startswith(pada + ".")]
        for u in units:
            for line in OM.findall(u["text"]):
                for s in ours:
                    if s["ref"] not in named and like(norm(s["text"]), norm(line), .9):
                        named[s["ref"]] = u["ref"]
    out = {}
    for s in sutras:
        pada = s["ref"].rsplit(".", 1)[0]
        units, name = by_pada[pada], section(s.get("adhikarana", ""))
        starts = [u["ref"] for u in units if like(name, section(u.get("adhikarana", "")), .85)]
        starts += [named[t["ref"]] for t in sutras if t["ref"] in named
                   and t["ref"].startswith(pada + ".") and t.get("adhikarana") == s.get("adhikarana")]
        if s["ref"] in named:
            to, at = named[s["ref"]], "sutra"
        elif starts:
            to, at = min(starts, key=lambda r: int(r.rsplit(".", 1)[1])), "section"
        else:
            to, at = units[0]["ref"], "pada"
        out[s["ref"]] = {"work": "anuvyakhyana", "link": LINK + to, "at": at}
    return out


def main() -> int:
    want, stale, count = links(), [], {}
    for path in sorted((WORK / "study").glob("[1-4].[1-4].json")):
        doc = load(path)
        for ref, e in doc["sutras"].items():
            e["related"] = [want[ref] if r["work"] == "anuvyakhyana" else r for r in e["related"]]
            count[want[ref]["at"]] = count.get(want[ref]["at"], 0) + 1
        text = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
        if text != path.read_text(encoding="utf-8"):
            stale.append(path.name)
            if "--check" not in sys.argv:
                path.write_text(text, encoding="utf-8")
    print(", ".join(f"{k} {v}" for k, v in sorted(count.items())), "| changed:", " ".join(stale) or "none")
    return 1 if stale and "--check" in sys.argv else 0


if __name__ == "__main__":
    raise SystemExit(main())
