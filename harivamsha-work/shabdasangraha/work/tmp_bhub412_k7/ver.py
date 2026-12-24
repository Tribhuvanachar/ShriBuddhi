from common import *
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0;pos=-1;keys=list(T)
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=K or r['type'] not in('kosha','artha','vyakarana','nirukti') or '\n' in r['vakya'] or r['vakya'] not in T[(r['adhyaya'],r['shloka'])] or not isinstance(r['adhyaya'],int): bad+=1;print(r)
    i=keys.index((r['adhyaya'],r['shloka']))
    if i<pos: bad+=1;print('order',r)
    pos=i
print(len(D),n,bad)
