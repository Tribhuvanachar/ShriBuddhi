import json
d=json.load(open('../ram_t_ayo2/part3.json',encoding='utf-8'))
idx={}
for u in d: idx.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
bad=0;n=0
for l in open('../out/rtayo2_part3.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=set(r)==K and isinstance(r['adhyaya'],int) and r['type'] in('kosha','artha','vyakarana','nirukti') and '\n' not in r['vakya'] and any(r['vakya'] in t for t in idx.get((r['adhyaya'],r['shloka']),[]))
    if not ok: bad+=1;print(r)
print(len(d),n,bad)
