import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part4.json',encoding='utf-8'))
from collections import defaultdict
T=defaultdict(str)
for u in D: T[(u["adhyaya"],u["shloka"])]+=u["tika"]+"\n"
K={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
n=bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part4.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if set(r)!=K or '\n' in r['vakya'] or r['vakya'] not in T[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str): bad+=1;print(r)
print(len(D),n,bad)
