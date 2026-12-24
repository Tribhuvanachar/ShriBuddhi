import json
from lib import *
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
tk={}
for u in D: tk.setdefault((u['adhyaya'],u['shloka']),'')
for u in D: tk[(u['adhyaya'],u['shloka'])]+=u['tika']+'\n'
n=f=0
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in tk[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'): f+=1;print('FAIL',r)
print(len(D),n,f)
