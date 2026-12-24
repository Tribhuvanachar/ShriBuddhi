import sys,json;sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rtara3_k7')
from common import D,OUT
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
m={}
for u in D:m.setdefault((u['adhyaya'],u['shloka']),'');m[(u['adhyaya'],u['shloka'])]+=u['tika']+'\0'
bad=0
for r in rows:
    if list(r.keys())!=K or r['vakya'] not in m.get((r['adhyaya'],r['shloka']),'\0') or '\n' in r['vakya'] or r['type'] not in('kosha','artha','vyakarana','nirukti'):bad+=1;print(r)
print(len(D),len(rows),bad)
