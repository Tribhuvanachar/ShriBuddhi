#!/usr/bin/env python3
"""Take the source edition's scansion lines out of the Kathāsaritsāgara mūla.

Every verse arrived with the e-text's metre apparatus in front of it
("% v -| - - v -| - v| % A pathyā"), so a reader met four lines of dashes
before each verse. This removes those lines and nothing of the verse:

  * a line holding a "%" is apparatus and goes, with the "(वेत्_३.९३)"
    cross-number that shares the line in the Vetāla chapters;
  * a stray Latin "f" (the e-text's footnote mark) goes from seven verses;
  * the e-text's own English notes on emendations, which the importer had
    transliterated letter by letter ("एम्. fओर्"), read as English again.

Edits the raw text, never json.load/json.dump, so the diff is the change.
Safe to run twice. Prints what it did; --check only reports.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "data/kavya_alankara/kathasaritsagara/mula/data.json"

FIELD = re.compile(r'"sanskrit_text":("(?:[^"\\]|\\.)*")')

# The transliterated English notes, longest first.
NOTES = [
    ("अल्तेर्नतिवे रेअदिन्ग् fओर् च्द्:", "alternative reading for cd:"),
    ("fओल्लोwइन्ग् तwनेय्ऽस् त्रन्स्लतिओन्", "following Tawney's translation"),
    ("एम्. - नोत् इन् एद्", "em. - not in ed."),
    ("एम्. तwनेय् fओर्", "em. Tawney for"),
    ("एम्. fओर् ओf", "em. for"),
    ("एम्. fओर्", "em. for"),
]


def clean(text):
    lines = [ln for ln in text.split("\n") if "%" not in ln]
    out = []
    for ln in lines:
        for bad, good in NOTES:
            ln = ln.replace(bad, good)
        ln = re.sub(r"(em\. for)(?=[\u0900-\u097F])", r"\1 ", ln)
        if "[" not in ln:
            ln = re.sub(r"(?<=[\u0900-\u097F])f", "", ln)
        out.append(ln)
    return "\n".join(out).strip("\n")


def main():
    raw = TARGET.read_text(encoding="utf-8")
    changed, emptied = 0, []

    def sub(m):
        nonlocal changed
        old = json.loads(m.group(1))
        new = clean(old)
        if new == old:
            return m.group(0)
        changed += 1
        if not new.strip():
            emptied.append(m.start())
        return '"sanskrit_text":' + json.dumps(new, ensure_ascii=False)

    out = FIELD.sub(sub, raw)
    assert out.count("\n") == raw.count("\n"), "line count moved"
    json.loads(out)
    print(f"{changed} verse(s) cleaned, {len(emptied)} left with no text")
    if "--check" not in sys.argv:
        TARGET.write_text(out, encoding="utf-8")


if __name__ == "__main__":
    main()
