import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part1.json',encoding='utf8'))
m={}
for u in D: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
n=bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part1.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or not any(r['vakya'] in t for t in m[(r['adhyaya'],r['shloka'])]) or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print(r)
print(len(D),n,bad)
