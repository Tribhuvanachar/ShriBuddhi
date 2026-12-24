from lib import *
rs=[json.loads(l) for l in open(OUT,encoding='utf-8')]
order={(u['adhyaya'],u['shloka']):n for n,u in enumerate(D)}
rs.sort(key=lambda x:order[(x['adhyaya'],x['shloka'])])
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
fail=0
for x in rs:
    t=next(u['tika'] for u in D if (u['adhyaya'],u['shloka'])==(x['adhyaya'],x['shloka']))
    if list(x.keys())!=keys or '\n' in x['vakya'] or x['vakya'] not in t or x['type'] not in('kosha','artha','vyakarana','nirukti'): fail+=1; print(x)
open(OUT,'w',encoding='utf-8').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rs))
print(len(D),len(rs),fail)
