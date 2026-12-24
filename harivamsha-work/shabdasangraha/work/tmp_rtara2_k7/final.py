import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part2.json',encoding='utf8'))
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part2.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf8') if l.strip()]
# map to unit index: units may share (adhyaya,shloka)? build list
keys={}
for i,u in enumerate(d): keys.setdefault((u['adhyaya'],u['shloka']),[]).append(i)
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
fail=0;res=[]
for n,r in enumerate(rows):
    if list(r.keys())!=K or not isinstance(r['adhyaya'],int) or r['type'] not in('kosha','artha','vyakarana','nirukti'): fail+=1;print('key',r);continue
    idxs=[i for i in keys.get((r['adhyaya'],r['shloka']),[]) if r['vakya'] in d[i]['tika']]
    if not idxs or '\n' in r['vakya']: fail+=1;print('bad',r['vakya']);continue
    i=idxs[0];res.append((i,d[i]['tika'].find(r['vakya']),n,r))
res.sort(key=lambda x:(x[0],x[1],x[2]))
with open(p,'w',encoding='utf8') as o:
    for *_,r in res:o.write(json.dumps(r,ensure_ascii=False)+'\n')
print('units',len(d),'rows',len(res),'fail',fail)
