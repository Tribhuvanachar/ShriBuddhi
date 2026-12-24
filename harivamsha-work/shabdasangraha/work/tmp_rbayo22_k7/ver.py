import json
from lib import D,OUT
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
rows=[json.loads(l) for l in open(OUT,encoding='utf8')]
tk={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
f=0
for r in rows:
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in tk[(r['adhyaya'],r['shloka'])]: f+=1
print(len(D),len(rows),f)
