from common import *
import json
fail=0;n=0
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
T={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in T.get((r['adhyaya'],r['shloka']),'') or r['type'] not in('kosha','artha','vyakarana','nirukti'):
        fail+=1;print(r)
print(len(D),n,fail)
