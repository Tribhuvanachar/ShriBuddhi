import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part4.json',encoding='utf-8'))
m={}
for u in D:m[(u['adhyaya'],u['shloka'])]=m.get((u['adhyaya'],u['shloka']),'')+'\n'+u['tika']
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
fail=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part4.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=K or '\n' in r['vakya'] or r['vakya'] not in m.get((r['adhyaya'],r['shloka']),'') or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str):fail+=1;print(r)
print(len(D),n,fail)
