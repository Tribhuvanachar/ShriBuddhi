import json
from lib import U,O
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
um={}
for u in U: um.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
n=0;bad=0
for l in open(O,encoding='utf8'):
    r=json.loads(l);n+=1
    ok=list(r)==K and '\n' not in r['vakya'] and r['type'] in('kosha','artha','vyakarana','nirukti') and any(r['vakya'] in t for t in um[(r['adhyaya'],r['shloka'])])
    if not ok: bad+=1;print(l)
print(len(U),n,bad)
