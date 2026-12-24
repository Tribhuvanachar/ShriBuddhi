import json
from lib import D,O
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
U={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
bad=0;n=0
for l in open(O,encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=K or '\n' in r['vakya'] or r['vakya'] not in U[(r['adhyaya'],r['shloka'])] or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str): bad+=1;print(r)
print(len(D),n,bad)
