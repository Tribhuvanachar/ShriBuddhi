from lib import *
import json
n=0;bad=0
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
m={}
for u in D: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' not in '' and '\n' in r['vakya'] or not any(r['vakya'] in t for t in m.get((r['adhyaya'],r['shloka']),[])): bad+=1;print(r)
print(len(D),n,bad)
