import json
from lib import *
from collections import defaultdict
m=defaultdict(str)
for u in units: m[(u["adhyaya"],u["shloka"])]+=u["tika"]+"\n#\n"
bad=0;n=0
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'] or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])]: bad+=1;print(r)
print(len(units),n,bad)
