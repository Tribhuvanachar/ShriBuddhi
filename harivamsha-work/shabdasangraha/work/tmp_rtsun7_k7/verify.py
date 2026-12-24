import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part7.json',encoding='utf8'))
T={}
for u in D: T.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
n=bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part7.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    if set(r)!=keys or '\n' in r['vakya'] or not isinstance(r['adhyaya'],int) or not any(r['vakya'] in t for t in T.get((r['adhyaya'],r['shloka']),[])) or r['type'] not in('kosha','artha','vyakarana','nirukti'):
        bad+=1;print(r)
print(len(D),n,bad)
