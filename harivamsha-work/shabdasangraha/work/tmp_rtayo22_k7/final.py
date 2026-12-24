import json
from lib import D,OUT
pos={}
for i,u in enumerate(D): pos.setdefault((u['adhyaya'],u['shloka']),i)
rows=[json.loads(l) for l in open(OUT,encoding='utf-8') if l.strip()]
for r in rows:
    if r['shabda']=='वार्ता' and 'कृषिगोरक्ष्यवाणिज्यक्रेयं' in r['kosha_quote']:
        r['kosha_quote']="'कृषिगोरक्ष्यवाणिज्यक्रेयं वार्तेत्युदाहृतम्'"
def tk(r):
    u=D[pos[(r['adhyaya'],r['shloka'])]]['tika']
    return pos[(r['adhyaya'],r['shloka'])],u.find(r['vakya'])
rows.sort(key=tk)
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
fail=0
for r in rows:
    u=D[pos[(r['adhyaya'],r['shloka'])]]['tika']
    if list(r.keys())!=keys or r['vakya'] not in u or '\n' in r['vakya'] or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str): fail+=1;print('F',r)
open(OUT,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(D),len(rows),fail)
