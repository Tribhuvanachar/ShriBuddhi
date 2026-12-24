#!/usr/bin/env python3
"""Check the Brahma Sutra study notes against the texts they quote.

    python3 tools/brahmasutra/check_study.py

The study notes (brahma_sutra/study/<pada>.json) are ours; the lines in them
under `q` are not. Each of those names the text it comes from in `src`, and a
line that is not there word for word is a line put in a commentator's mouth.
This fails on any such line, so a note cannot be merged with one.

`src` is `<layer>#<unit id>` for a layer of brahma_sutra, or `<work>#<n>` for
a work listed in study/works.json, n being the item's place in its file.
Panini references must exist in the sutrapatha and dhatu ids in the
dhatupatha, when those files are present.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DV = ROOT / "data/darshana/vedanta/dvaita/DvaitaVedantaIn"
WORK = DV / "sutra_prasthana/brahma_sutra"
SUTRAPATHA = ROOT / "data/vedanga/vyakarana/ashtadhyayi/sutrapatha/data.json"
DHATUPATHA = ROOT / "data/vedanga/vyakarana/dhatupatha/data.json"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def squash(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


class Sources:
    def __init__(self) -> None:
        self.works = load(WORK / "study/works.json")["works"]
        self.cache: dict[str, dict[str, str]] = {}

    def text(self, src: str) -> str | None:
        name, _, unit = src.partition("#")
        if name not in self.cache:
            if name in self.works:
                items = load(DV / self.works[name]["path"] / "data.json")["items"]
                self.cache[name] = {str(i): x["sanskrit_text"] for i, x in enumerate(items)}
            elif (WORK / name / "data.json").exists():
                self.cache[name] = {u["id"]: u["text"] for u in load(WORK / name / "data.json")["units"]}
            else:
                self.cache[name] = {}
        return self.cache[name].get(unit)


def ids(path: Path) -> set[str] | None:
    return {x["id"] for x in load(path)["items"]} if path.exists() else None


def walk(node, where=""):
    if isinstance(node, dict):
        yield where, node
        for k, v in node.items():
            yield from walk(v, f"{where}/{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{where}[{i}]")


def check() -> tuple[int, list[str]]:
    src, errs, n = Sources(), [], 0
    panini, dhatus = ids(SUTRAPATHA), ids(DHATUPATHA)
    refs = {u["ref"] for u in load(WORK / "sutra/data.json")["units"]}
    for path in sorted((WORK / "study").glob("[0-9]*.json")):
        for ref, entry in load(path)["sutras"].items():
            if ref not in refs or not ref.startswith(path.stem + "."):
                errs.append(f"{path.name}: {ref} is not a sutra of this pada")
            for where, d in walk(entry, ref):
                if "q" in d:
                    n += 1
                    text = src.text(d.get("src", ""))
                    if text is None:
                        errs.append(f"{where}: no such source {d.get('src')!r}")
                    elif squash(d["q"]) not in squash(text):
                        errs.append(f"{where}: not in {d['src']}: {d['q'][:70]}")
                if panini is not None and ref + "/adhikarana" != where:
                    for s in d.get("sutras", []):
                        if s not in panini:
                            errs.append(f"{where}: no Panini sutra {s}")
                if dhatus is not None and d.get("dhatu", None) and d["dhatu"] not in dhatus:
                    errs.append(f"{where}: no dhatu {d['dhatu']}")
    return n, errs


def main() -> int:
    n, errs = check()
    for e in errs:
        print("FAIL", e)
    print(f"{n} quoted lines checked, {len(errs)} problem(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
