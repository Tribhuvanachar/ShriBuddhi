import json
rows=[{"adhyaya":67,"shloka":"4648","type":"artha","shabda":"कर्कशैः","artha":"अत्यासक्तैः","kosha_quote":"","kosha":"","vakya":"पाने संसर्गे च कर्कशैरत्यासक्तैः ।"}]
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part7.jsonl','w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part7.json',encoding='utf-8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part7.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])]: bad+=1
print(len(d),len(rows),bad)
