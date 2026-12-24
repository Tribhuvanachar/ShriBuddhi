import json
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part8.json',encoding='utf8'))
m={}
for u in U: m.setdefault((u['adhyaya'],str(u['shloka'])),[]).append(u['tika'])
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
n=bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part8.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    ok=set(r)==keys and '\n' not in r['vakya'] and isinstance(r['adhyaya'],int) and any(r['vakya'] in t for t in m.get((r['adhyaya'],r['shloka']),[])) and r['type'] in('kosha','artha','vyakarana','nirukti')
    if not ok: bad+=1;print(r)
print(len(U),n,bad)
