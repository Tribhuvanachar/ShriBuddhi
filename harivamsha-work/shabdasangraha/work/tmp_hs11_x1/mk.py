import json
src=json.load(open('../hari_split/part11.json',encoding='utf8'))
L=[l.rstrip('\n') for l in open('lines.txt',encoding='utf8') if l.strip()]
print(len(src),len(L))
import os
os.makedirs('../hari_split/out',exist_ok=True)
with open('../hari_split/out/part11.jsonl','w',encoding='utf8') as f:
    for s,l in zip(src,L):
        f.write(json.dumps({"id":s["id"],"split":l},ensure_ascii=False)+"\n")
