import json
from lib import D,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf8')]
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
by={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
bad=0
for r in rows:
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in by[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'):bad+=1
print(len(D),len(rows),bad)
