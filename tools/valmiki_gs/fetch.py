#!/usr/bin/env python3
"""The Sanskrit commentaries on the Valmiki Ramayana from valmiki.gitasupersite.in, sarga by sarga.

    <out>/<kanda>/<commentary>/sarga_001.txt        readable text of that page
    <out>/_html/<kanda>/<commentary>/sarga_001.html.gz   the page exactly as served
    <out>/_index.tsv                                what each request returned

robots.txt asks for 10 seconds between requests; they are made one at a time. Run it again after
any stop: pages already on disk are not asked for again.

    python -I tools/valmiki_gs/fetch.py --out <dir> [--only TILAKA] [--kanda 1] [--limit N]
"""
from __future__ import annotations

import argparse
import gzip
import os
import re
import sys
import time
import urllib.request

from bs4 import BeautifulSoup

URL = ("https://valmiki.gitasupersite.in/commentaries?language=dv"
       "&field_commnetary_tid=%d&field_kanda_tid=%d&field_sarga_value=%d")
UA = "research-text-downloader"
DELAY = 10
#: most wanted first: Tilaka (our weakest layer), then the two we do not have at all
COMMENTARIES = [(13, "TILAKA"), (10, "SIROMANI"), (12, "TATTVADIPIKA"), (14, "BHUSANA"),
                (9, "DHARMAKUTAM"), (8, "KATAKA"), (11, "TANISLOKI")]
KANDAS = {1: "01_BALAKANDA", 2: "02_AYODHYAKANDA", 3: "03_ARANYAKANDA", 4: "04_KISHKINDAKANDA",
          5: "05_SUNDARAKANDA", 6: "06_YUDDHAKANDA"}


def request(tid: int, kanda: int, sarga: int) -> bytes:
    req = urllib.request.Request(URL % (tid, kanda, sarga),
                                 headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=180) as r:
        body = r.read()
        return gzip.decompress(body) if r.headers.get("Content-Encoding") == "gzip" else body


def parse(html: bytes):
    """-> (commentary text, [sarga numbers offered]); raises if this is not the commentary page."""
    soup = BeautifulSoup(html.decode("utf-8", "replace"), "lxml")
    sel = soup.find("select", {"name": "field_sarga_value"})
    if sel is None or b"</html>" not in html[-2000:]:
        raise ValueError("incomplete page")
    sargas = [int(o["value"]) for o in sel.find_all("option") if o.get("value", "").isdigit()]
    body = soup.select_one("div.view-content")
    if body is None:
        return "", sargas
    for br in body.find_all("br"):
        br.replace_with("\n")
    for p in body.find_all(["p", "div"]):
        p.append("\n")
    lines = [re.sub(r"[ \t ﻿]+", " ", x).strip() for x in body.get_text().split("\n")]
    return "\n".join(x for x in lines if x), sargas


def write_safely(path: str, data: bytes) -> None:
    """All or nothing, even across a power cut: written aside, forced to disk, then renamed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".part", "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(path + ".part", path)


def saved_page(raw: str):
    """-> the parsed page on disk, or None if there is none or it is damaged (then fetched again)."""
    if not os.path.exists(raw):
        return None
    try:
        with gzip.open(raw, "rb") as f:
            return parse(f.read())
    except Exception as exc:                             # noqa: BLE001
        print("  damaged, fetching again: %s (%s)" % (raw, str(exc)[:60]), flush=True)
        os.remove(raw)
        return None


def only_one(out: str):
    """-> an open, locked file, or None if another copy is running. The system drops the lock when
    the process ends, however it ends."""
    os.makedirs(out, exist_ok=True)
    f = open(os.path.join(out, "_lock"), "a")
    try:
        if os.name == "nt":
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        f.close()
        return None
    return f


def fetch(out: str, tid: int, name: str, kanda: int, sarga: int):
    """-> (sarga list or None on failure, whether a request was made)"""
    rel = os.path.join(KANDAS[kanda], name, "sarga_%03d" % sarga)
    raw = os.path.join(out, "_html", rel + ".html.gz")
    txt = os.path.join(out, rel + ".txt")
    saved = saved_page(raw)
    if saved:
        text, sargas = saved
        asked = False
    else:
        for attempt in range(1, 6):
            try:
                html = request(tid, kanda, sarga)
                text, sargas = parse(html)
                break
            except Exception as exc:                     # noqa: BLE001
                print("  retry %d %s: %s" % (attempt, rel, str(exc)[:90]), flush=True)
                time.sleep(DELAY * attempt * 2)
        else:
            return None, True
        write_safely(raw, gzip.compress(html))
        asked = True
        with open(os.path.join(out, "_index.tsv"), "a", encoding="utf-8") as f:
            f.write("%s\t%s\t%d\n" % (time.strftime("%Y-%m-%d %H:%M"), rel.replace(os.sep, "/"), len(text)))
    if text:
        want = (text + "\n").encode("utf-8")
        have = None
        if os.path.exists(txt):
            with open(txt, "rb") as f:
                have = f.read()
        if have != want:                                 # missing, or cut short
            write_safely(txt, want)
    return sargas, asked


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", default="", help="one commentary name")
    ap.add_argument("--kanda", type=int, default=0)
    ap.add_argument("--limit", type=int, default=0, help="stop after this many requests")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    made, failed, run_of_failures = 0, [], 0
    for tid, name in COMMENTARIES:
        if a.only and name != a.only.upper():
            continue
        for kanda in KANDAS:
            if a.kanda and kanda != a.kanda:
                continue
            todo, sarga, seen = [1], 1, set()
            while todo:
                sarga = todo.pop(0)
                seen.add(sarga)
                sargas, asked = fetch(a.out, tid, name, kanda, sarga)
                if asked:
                    made += 1
                    time.sleep(DELAY)
                if sargas is None:
                    failed.append((name, kanda, sarga))
                    run_of_failures += 1
                    if run_of_failures >= 5:
                        print("server not answering; waiting 10 minutes", flush=True)
                        time.sleep(600)
                        run_of_failures = 0
                    sargas = []
                    if sarga == 1:                     # the list is unknown; try the next number
                        sargas = [2]
                else:
                    run_of_failures = 0
                todo = sorted(set(todo) | {s for s in sargas if s not in seen})
                if asked and made % 25 == 0:
                    print("%s %d requests; at %s %s sarga %d" % (time.strftime("%H:%M"), made, name,
                                                                KANDAS[kanda], sarga), flush=True)
                if a.limit and made >= a.limit:
                    print("limit reached")
                    return 0
            print("done %s %s: %d sargas" % (name, KANDAS[kanda], len(seen)), flush=True)
    print("finished; requests %d; failed %d %s" % (made, len(failed), failed[:30]))
    return 1 if failed else 0


def keep_going() -> int:
    """Sweep until nothing is left unfetched; a network or disk error means wait, not stop."""
    while True:
        try:
            if main() == 0:
                return 0
        except Exception as exc:                         # noqa: BLE001
            print("error: %r" % exc, flush=True)
        print("%s waiting 10 minutes, then fetching what is still missing" % time.strftime("%H:%M"), flush=True)
        time.sleep(600)


if __name__ == "__main__":
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--out")
    target = pre.parse_known_args()[0].out
    lock = only_one(target) if target else None
    if target and not lock:
        print("another copy is already downloading into %s" % target)
        sys.exit(0)
    sys.exit(keep_going())
