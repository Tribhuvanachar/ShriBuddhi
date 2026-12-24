#!/usr/bin/env python3
"""Restore broken Devanagari letters listed in broken_letters.json.

Each entry is [broken, repaired, basis, count]. Files are edited as raw text,
so nothing but the listed words changes. Entries are applied in order.
A word is replaced only when no Devanagari letter or sign touches it.

    python3 tools/repairs/restore_broken_letters.py --check   # report only
    python3 tools/repairs/restore_broken_letters.py           # write
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
TABLE = pathlib.Path(__file__).with_name("broken_letters.json")
LETTER = "[\u0900-\u0963\u0970-\u097F\u200c\u200d]"


def repair(text, fixes):
    """Return (new text, number replaced)."""
    total = 0
    for old, new, _basis, _count in fixes:
        if " " in old or "।" in old:
            total += text.count(old)
            text = text.replace(old, new)
        else:
            pattern = f"(?<!{LETTER}){re.escape(old)}(?!{LETTER})"
            text, n = re.subn(pattern, lambda _m: new, text)
            total += n
    return text, total


def main(argv):
    check = "--check" in argv
    table = json.loads(TABLE.read_text(encoding="utf-8"))
    grand = 0
    for rel, fixes in table["fixes"].items():
        path = ROOT / rel
        with open(path, encoding="utf-8", newline="") as fh:
            before = fh.read()
        after, n = repair(before, fixes)
        json.loads(after)
        if before.count("\n") != after.count("\n"):
            raise SystemExit(f"line count changed: {rel}")
        if n and not check:
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(after)
        grand += n
        if n:
            print(f"{n:5d}  {rel}")
    print(f"{grand} words {'to repair' if check else 'repaired'}")
    return 1 if check and grand else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
