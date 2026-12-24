import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part6.json',encoding='utf-8'))
from collections import defaultdict
m=defaultdict(str)
for u in d: m[(u['adhyaya'],u['shloka'])]+=u['tika']+'\u0001'
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part6.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r.keys())!=K or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int):bad+=1;print(r)
print(len(d),len(m),n,bad)
