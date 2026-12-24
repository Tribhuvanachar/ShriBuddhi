import json
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part6.jsonl'
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part6.json',encoding='utf-8'))
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
fix={'तुमुलं सङ्कुलम्':'तुमुलं सङ्कुलं','भैरवं भयङ्करम्':'भैरवं भयङ्करं'}
for r in rows:
    r['vakya']=fix.get(r['vakya'],r['vakya'])
open(p,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
by={}
for u in d: by.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
f=0
for r in rows:
    if list(r)!=keys or '\n' in r['vakya'] or not any(r['vakya'] in t for t in by[(r['adhyaya'],r['shloka'])]): f+=1;print(r)
print(len(d),len(rows),f)
