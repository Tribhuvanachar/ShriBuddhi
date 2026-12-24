from lib import *
import json
n=0;bad=0
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
by={}
for u in D: by.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    ok=list(r.keys())==keys and '\n' not in r['vakya'] and any(r['vakya'] in t for t in by[(r['adhyaya'],r['shloka'])]) and r['type'] in('kosha','artha','vyakarana','nirukti')
    if not ok: bad+=1;print(r)
print(len(D),n,bad)
