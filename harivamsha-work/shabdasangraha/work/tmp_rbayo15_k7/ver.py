import json
from lib import *
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0
idx={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in idx[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print(r)
print(len(D),n,bad)
