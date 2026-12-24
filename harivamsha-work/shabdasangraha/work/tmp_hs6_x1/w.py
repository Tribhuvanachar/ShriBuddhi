import json
rows=[l.rstrip("\n").split("\t") for l in open("tmp_hs6_x1/splits.txt",encoding="utf8") if l.strip()]
with open("hari_split/out/part6.jsonl","w",encoding="utf8") as f:
    for i,s in rows: f.write(json.dumps({"id":int(i),"split":s},ensure_ascii=False)+"\n")
print(len(rows))
