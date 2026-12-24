import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part8.json',encoding='utf-8'))
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part8.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=list(r.keys())==K and '\n' not in r['vakya'] and any(r['vakya'] in t for t in m[(r['adhyaya'],r['shloka'])])
    if not ok: bad+=1;print(r['shabda'],r['vakya'])
print(len(d),n,bad)
