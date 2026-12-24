import json
D=json.load(open('../ram_b_kish/part13.json',encoding='utf-8'))
idx={}
for u in D: idx.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0
for l in open('../out/rbkish_part13.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or not any(r['vakya'] in t for t in idx.get((r['adhyaya'],r['shloka']),[])) or r['type'] not in('kosha','artha','vyakarana','nirukti'):bad+=1;print(r)
print(len(D),n,bad)
