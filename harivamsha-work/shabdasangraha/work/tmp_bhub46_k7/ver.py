import json
from common import *
m={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
n=0;f=0;keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'):f+=1
print(len(D),n,f)
