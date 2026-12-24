import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part10.json',encoding='utf-8'))
m={}
for u in D: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part10.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=K or '\n' in r['vakya'] or not any(r['vakya'] in t for t in m[(r['adhyaya'],r['shloka'])]) or not isinstance(r['adhyaya'],int) or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print('FAIL',r)
print(len(D),n,bad)
