import json,re
rows=[]
for l in open('data.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    i,s=l.split('\t',1); rows.append((int(i),s.strip()))
with open('../hari_split/out/part25.jsonl','w',encoding='utf-8') as f:
    for i,s in rows: f.write(json.dumps({"id":i,"split":s},ensure_ascii=False)+"\n")
print(len(rows))
for i,s in rows:
    if re.search(r'ं(?=\s|$)',s): print('anusvara',i,s)
