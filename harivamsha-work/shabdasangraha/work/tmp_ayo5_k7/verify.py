import json
from lib import *
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
fail=0;n=0;bykey={}
for u in D: bykey[(u['adhyaya'],u['shloka'])]=bykey.get((u['adhyaya'],u['shloka']),'')+'\n'+u['tika']
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in bykey[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str): fail+=1;print(r)
print(len(D),n,fail)
