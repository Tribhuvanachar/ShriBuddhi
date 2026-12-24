from lib import *
import collections
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0;units=set()
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=list(r.keys())==keys and '\n' not in r['vakya'] and r['type'] in('kosha','artha','vyakarana','nirukti')
    ok=ok and any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in D)
    if not ok: bad+=1;print('FAIL',r['shabda'],r['vakya'])
print(len(D),n,bad)
