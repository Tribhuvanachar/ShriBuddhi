import sys, json, os
src = sys.argv[1]
out = r"C:\GitHub\Vyakhyana_shabdasangraha\work\hari_split\out\part40.jsonl"
os.makedirs(os.path.dirname(out), exist_ok=True)
have = set()
if os.path.exists(out):
    for l in open(out, encoding="utf-8"):
        if l.strip():
            have.add(json.loads(l)["id"])
n = 0
with open(out, "a", encoding="utf-8") as f:
    for l in open(src, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l:
            continue
        i, s = l.split("\t", 1)
        i = int(i) if i.isdigit() else i
        if i in have:
            continue
        f.write(json.dumps({"id": i, "split": s.strip()}, ensure_ascii=False) + "\n")
        n += 1
print("appended", n)
