import json
from lib import D,OUT
idx={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
n=f=0
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in idx[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'): f+=1
print(len(D),n,f, len({(u['adhyaya'],u['shloka']) for u in D}))
