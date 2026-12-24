#!/usr/bin/env python3
"""Split two pada-wise Brahma Sutra commentaries into one unit per sutra.

    python3 tools/brahmasutra/build_sutra_layers.py [--check]

Two short commentaries that explain every sutra word by word were already in
the corpus, but not addressed the way the other thirteen are, so the sutra
reader could not show them beside the sutra they explain:

  tantradipika   Raghavendra Tirtha. Whole padas in single items; each sutra
                 stands on a line of its own between two ॐ.
  sutradipika    Jagannatha Yati. Keyed by sutra, but from an uncorrected OCR
                 whose notes run on into the 2002 editor's English gist.

This writes them as grantha_layer_v2 layers beside the bhashya. The sources
are left as they are. Nothing is reworded: a line is either carried over,
attached to a sutra, or dropped by one of the rules below, and `--check`
prints what was dropped.

Addressing. Lines are matched to the sutra list by their TEXT, per pada, with
a sequence alignment, and never by the printed number: the Tantradipika
prints 498 for 418, skips 329 and 541, and repeats three sutra lines. A gloss
whose sutra the list does not carry goes to the sutra before which it stands,
as a unit of its own with `sutra_text` naming the sutra it explains.
"""
from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DV = ROOT / "data/darshana/vedanta/dvaita/DvaitaVedantaIn"
WORK = DV / "sutra_prasthana/brahma_sutra"
TANTRA = DV / "later_acharyas/tantradipika/mula/data.json"
SUTRAD = DV / "sutra_prasthana/brahmasutra_dipika"

PADAS = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "2.4",
         "3.1", "3.2", "3.3", "3.4", "4.1", "4.2", "4.3", "4.4"]


# ---- matching --------------------------------------------------------------
def norm(s: str) -> str:
    """Letters only, with the spellings that vary between prints levelled."""
    s = s.replace("श्र्च", "श्च").replace("श्र्व", "श्व")
    s = re.sub(r"[^\u0904-\u0963]", "", s).replace("ँ", "ं")
    s = re.sub("[।॥ॐऽःऽ]", "", s)
    s = re.sub("ङ्(?=[कखगघ])|ञ्(?=[चछजझ])|ण्(?=[टठडढ])|न्(?=[तथदध])|म्(?=[पफबभ])", "ं", s)
    s = re.sub(r"र्([क-ह])्\1", r"र्\1", s)
    return re.sub(r"म्$", "ं", s).replace("त्त्व", "त्व")


def sim(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def align(want: list[str], have: list[str], gap: float = -0.45):
    """Global alignment of two ordered lists; yields (i|None, j|None)."""
    n, m = len(want), len(have)
    score = [[0.0] * (m + 1) for _ in range(n + 1)]
    step = [[""] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        score[i][0], step[i][0] = i * gap, "u"
    for j in range(1, m + 1):
        score[0][j], step[0][j] = j * gap, "l"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score[i][j], step[i][j] = max(
                (score[i - 1][j - 1] + 2 * sim(want[i - 1], have[j - 1]) - 1, "d"),
                (score[i - 1][j] + gap, "u"), (score[i][j - 1] + gap, "l"))
    out, i, j = [], n, m
    while i or j:
        s = step[i][j]
        if s == "d":
            i, j = i - 1, j - 1
            out.append((i, j))
        elif s == "u":
            i -= 1
            out.append((i, None))
        else:
            j -= 1
            out.append((None, j))
    return out[::-1]


def pair_up(want: list[str], have: list[str]):
    """align(), then join what order alone kept apart: the prints set two
    sutras in another place in their pada (4.2.16, 4.4.5)."""
    pairs = align(want, have)
    for i in [a for a, b in pairs if b is None]:
        for j in [b for a, b in pairs if a is None]:
            if sim(want[i], have[j]) > .92:
                k = pairs.index((i, None))
                pairs[k] = (i, j)
                pairs.remove((None, j))
                break
    return pairs


def sutra_list() -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {p: [] for p in PADAS}
    for u in json.loads((WORK / "sutra/data.json").read_text("utf-8"))["units"]:
        out[u["ref"].rsplit(".", 1)[0]].append(u)
    return out


# ---- Tantradipika ----------------------------------------------------------
HEADING = re.compile(r"^[॥\s०-९\d.]*\S*(?:\s\S+){0,3}?[ािेैाधअ]*धिकरणम्[\s\-–—।॥|०-९\d]*$")
PADA_HEAD = re.compile(r"^[॥\s]*(?:अथ\s)?\S*(?:ध्यायस्य|ध्याये)\s\S+\sपादः[\s॥|]*(?:॥?\s*श्री गुरुभ्यो नमः.*)?$")
DEBRIS = re.compile(r"^\s*(?:\[(?:if|endif)[^\]]*\]|॥?\s*श्री गुरुभ्यो नमः.*|हरिः ॐ)\s*[॥।]*\s*$")

# Broken headings and list numbers left on a line of their own.
STRAY = re.compile(r"^(?:[०-९]+\.\s*(?:\S*करणम्)?|अ|अविभा गा धिकरणम्)$")


def is_sutra_line(line: str) -> bool:
    if len(line) > 400 or "गुरुभ्यो" in line or DEBRIS.match(line) \
            or line.startswith("॥ ॐ ॥"):
        return False
    if line.count("ॐ") >= 2:
        return True
    return "ॐ" in line and bool(
        re.match(r"^\s*(?:सूत्रम्|॥\s*ॐ)", line) or re.search(r"ॐ\s*॥\s*[\d०-९]+[-–][\d०-९]", line)) \
        and len(line) < 200


def sutra_of(line: str) -> str:
    line = re.sub(r"^\s*सूत्रम्\s*:?\s*[०-९\d]*", "", line)
    line = re.sub(r"[॥|]?\s*[\d०-९]+\s*[-–]\s*[\d०-९][\d०-९\s\-–]*[॥|]*\s*$", "", line)
    return line.replace("ॐ", " ").strip(" ॥।|\t")


def tidy(line: str) -> str:
    line = re.sub(r"\|\|", "॥", line)
    line = re.sub(r"(?<=[\u0900-\u097f\s])\|(?=\s|$)", "।", line)
    # The avagraha was typed as a Latin s: तयाssदौ, सत्त्वेsपि.
    line = re.sub(r"(?<=[\u0900-\u097f])[sS]+ ?(?=[\u0900-\u097f])",
                  lambda m: "ऽ" * len(m.group(0).strip()), line)
    line = re.sub(r"(?<=[\u0900-\u097f] )I(?= )", "।", line)
    return re.sub(r"[ \t]+", " ", line).strip()


def is_lead_in(line: str) -> bool:
    """A line that introduces the sutra after it: '… इत्यत आह-'."""
    return bool(re.search(r"(?:आह|त्याह|च्यते|ऽऽह)\s*[-–—।॥|]*\s*$|[-–—]\s*$", line)) and len(line) < 700


def tantradipika(sutras: dict[str, list[dict]], dropped: list[str]) -> list[dict]:
    items = json.loads(TANTRA.read_text("utf-8"))["items"]
    # 3.1 is printed over two items; every other pada is one.
    order = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "2.4",
             "3.1", "3.1", "3.2", "3.3", "3.4", "4.1", "4.2", "4.3", "4.4"]
    lines: dict[str, list[str]] = {p: [] for p in PADAS}
    for it, p in zip(items[1:], order, strict=True):
        lines[p] += it["sanskrit_text"].split("\n")
    units = [{"id": "0.0.0.p1", "ref": "0.0.0", "on": ["0.0.0"],
              "text": "\n".join(tidy(x) for x in items[0]["sanskrit_text"].split("\n")
                                if x.strip() and x.strip() != "मङ्गलाचरणम्")}]
    for p in PADAS:
        blocks: list[dict] = []       # {sutra, lead, body}
        lead: list[str] = []
        body: list[str] = lead
        for raw in lines[p]:
            line = raw.strip()
            if not line:
                continue
            if is_sutra_line(line):
                # Lines standing directly before a sutra and introducing it
                # belong to it, not to the gloss they are printed under.
                pull: list[str] = []
                if blocks:
                    while blocks[-1]["body"] and is_lead_in(blocks[-1]["body"][-1]) \
                            and len(blocks[-1]["body"]) > 1:
                        pull.insert(0, blocks[-1]["body"].pop())
                    if blocks[-1]["after_heading"]:
                        pull = blocks[-1]["after_heading"] + pull
                        blocks[-1]["after_heading"] = []
                else:
                    pull = lead
                    lead = []
                s = sutra_of(line)
                if blocks and not blocks[-1]["body"] and sim(norm(blocks[-1]["sutra"]), norm(s)) > .9:
                    dropped.append(f"{p} repeated sutra line: {line}")
                    body = blocks[-1]["body"]
                    continue
                blocks.append({"sutra": s, "lead": pull, "body": [], "after_heading": []})
                body = blocks[-1]["body"]
            elif DEBRIS.match(line) or PADA_HEAD.match(line) or (HEADING.match(line) and len(line) < 60):
                dropped.append(f"{p} heading: {line}")
                if blocks:
                    body = blocks[-1]["after_heading"]
            else:
                body.append(tidy(line)) if body is not lead else lead.append(tidy(line))
        for b in blocks:              # colophon after a trailing heading
            b["body"] += b["after_heading"]
        su = sutras[p]
        pairs = pair_up([norm(u["text"]) for u in su], [norm(b["sutra"]) for b in blocks])
        n_at: dict[str, int] = {}
        for k, (i, j) in enumerate(pairs):
            if j is None:
                dropped.append(f"{p} NO GLOSS for {su[i]['ref']} {su[i]['text']}")
                continue
            extra = i is None
            if extra:
                nxt = next((a for a, _ in pairs[k + 1:] if a is not None), len(su) - 1)
                ref = su[nxt]["ref"]
                dropped.append(f"{p} NOT IN LIST, put at {ref}: {blocks[j]['sutra']}")
            else:
                ref = su[i]["ref"]
            body = [x for x in blocks[j]["body"] if not STRAY.match(x)]
            text = "\n".join(blocks[j]["lead"] + body).strip()
            if not text:
                dropped.append(f"{p} EMPTY gloss {ref} {blocks[j]['sutra']}")
                continue
            n_at[ref] = n_at.get(ref, 0) + 1
            u = {"id": f"{ref}.p{n_at[ref]}", "ref": ref, "text": text, "on": [ref]}
            if extra:
                u["sutra_text"] = blocks[j]["sutra"]
            units.append(u)
    return units


# ---- Sutradipika -----------------------------------------------------------
def sutradipika(sutras: dict[str, list[dict]], dropped: list[str]) -> list[dict]:
    units: list[dict] = []
    for p in PADAS:
        a, q = p.split(".")
        f = SUTRAD / f"adhyaya_{a}_pada_{q}/data.json"
        if not f.exists():
            dropped.append(f"{p} no file")
            continue
        sh = json.loads(f.read_text("utf-8"))["shlokas"]
        rows = sorted(sh.items(), key=lambda kv: float(kv[0]))
        su = sutras[p]
        pairs = pair_up([norm(u["text"]) for u in su], [norm(v["sa"]) for _, v in rows])
        n_at: dict[str, int] = {}
        for k, (i, j) in enumerate(pairs):
            if j is None:
                dropped.append(f"{p} NO GLOSS for {su[i]['ref']} {su[i]['text']}")
                continue
            sa = rows[j][1]["sa"]
            extra = i is None
            if extra:
                nxt = next((x for x, _ in pairs[k + 1:] if x is not None), len(su) - 1)
                ref = su[nxt]["ref"]
                dropped.append(f"{p} NOT IN LIST, put at {ref}: {sa}")
            else:
                ref = su[i]["ref"]
            text = sanskrit_only(rows[j][1]["commentaries"].get("sutradipika", ""))
            if len(norm(text)) < 8:
                dropped.append(f"{p} EMPTY gloss {ref} {sa}: {text!r}")
                continue
            n_at[ref] = n_at.get(ref, 0) + 1
            u = {"id": f"{ref}.p{n_at[ref]}", "ref": ref, "text": text, "on": [ref]}
            if extra:
                u["sutra_text"] = sa
            units.append(u)
    return units


def sanskrit_only(raw: str) -> str:
    """The gloss, without the 2002 editor's English gist and page furniture."""
    keep: list[str] = []
    for line in raw.split("\n"):
        t = line.strip()
        latin = len(re.findall(r"[A-Za-z\u00c0-\u024f\u1e00-\u1eff]", t))
        deva = len(re.findall(r"[\u0904-\u0939]", t))
        if latin > 3 and latin >= deva:
            if keep:
                break                 # the English gist follows the gloss
            continue
        if not deva or t in ("ब्रह्मसूत्रदीपिका", "ब्रह्मसूत्रदीपिकायां"):
            continue
        keep.append(t)
    out = ""
    for t in keep:
        if out.endswith("-"):
            out = out[:-1] + t        # a word broken at the line end
        else:
            out += (" " if out else "") + t
    out = re.sub(r"\s*[।|]\s*[।|]\s*[०-९\d]*\s*(?:[।|]\s*[।|]\s*)?(?:[०-९\d]+\s*[।॥|]*)?\s*$", " ॥", out)
    out = re.sub(r"।\s?।", "॥", out)
    out = re.sub(r"(?<=[\u0900-\u097f])-\s+(?=[\u0900-\u097f])", "", out)
    return re.sub(r"\s+", " ", out).strip()


# ---- writing ---------------------------------------------------------------
LAYERS = [
    ("tika_tantradipika", "तन्त्रदीपिका", "श्रीराघवेन्द्रतीर्थः", tantradipika, {}),
    ("tika_sutradipika", "सूत्रदीपिका", "श्रीजगन्नाथयतिः", sutradipika,
     {"text_status": "uncorrected_ocr"}),
]


def main(argv: list[str]) -> int:
    check = "--check" in argv
    sutras = sutra_list()
    raw = (WORK / "work.json").read_text("utf-8")
    for slug, title, author, build, extra in LAYERS:
        dropped: list[str] = []
        units = build(sutras, dropped)
        covered = {u["ref"] for u in units if u["ref"] != "0.0.0"}
        print(f"{slug}: {len(units)} units on {len(covered)} of 564 sutras")
        if check:
            print("\n".join("   " + d for d in dropped))
            continue
        out = WORK / slug / "data.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps({"schema": "grantha_layer_v2", "work": "brahma_sutra",
                                   "layer": slug, "units": units},
                                  ensure_ascii=False, indent=1) + "\n", "utf-8")
        # work.json is kept on one line by its own compiler, so the entry is
        # put in as text and the rest of the file is not touched.
        entry = json.dumps({"slug": slug, "title": title, "author": author,
                            "units": len(units), "commentary_on": "sutra", **extra},
                           ensure_ascii=False, separators=(",", ":"))
        old = re.search(r',\{"slug":"%s"[^}]*\}' % slug, raw)
        raw = raw.replace(old.group(0), "," + entry) if old else \
            raw.replace('],"licence_note"', "," + entry + '],"licence_note"', 1)
    if not check:
        json.loads(raw)
        (WORK / "work.json").write_text(raw, "utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
