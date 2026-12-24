import json
P=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part6.json',encoding='utf8'))
idx={}
for u in P: idx.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
n=bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part6.jsonl',encoding='utf8'):
    d=json.loads(l);n+=1
    if list(d)!=K or '\n' in d['vakya'] or not any(d['vakya'] in t for t in idx.get((d['adhyaya'],d['shloka']),[])) or d['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(d['adhyaya'],int) or not isinstance(d['shloka'],str): bad+=1;print(d)
print(len(P),n,bad)
