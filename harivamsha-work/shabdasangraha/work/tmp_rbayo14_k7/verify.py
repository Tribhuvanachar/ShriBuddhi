import json
from common import D,O
M={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
keys={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
bad=0;n=0
for l in open(O,encoding='utf8'):
    r=json.loads(l);n+=1
    if set(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in M[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int): bad+=1;print(r)
print(len(D),n,bad)
