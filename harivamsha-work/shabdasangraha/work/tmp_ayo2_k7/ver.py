import json
from lib import *
M={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
n=0;f=0
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in M[(r['adhyaya'],r['shloka'])]:f+=1;print('FAIL',r)
print(len(D),'units',n,'rows',f,'fail')
