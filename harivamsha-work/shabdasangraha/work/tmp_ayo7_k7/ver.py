import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part7.json',encoding='utf-8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
K={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
f=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part7.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if set(r)!=K or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str):
        f+=1;print(r)
print(len(D),n,f)
