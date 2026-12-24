import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part9.json',encoding='utf8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
K={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
n=bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part9.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    if set(r)!=K or '\n' not in '\n' or '\n' in r['vakya'] or r['vakya'] not in T.get((r['adhyaya'],r['shloka']),'') or r['type'] not in('kosha','artha','vyakarana','nirukti'):
        bad+=1;print(r)
print(len(D),n,bad)
