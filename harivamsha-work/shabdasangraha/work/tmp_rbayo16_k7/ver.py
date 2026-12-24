from lib import *
n=0;bad=0
U={(u['adhyaya'],u['shloka']) for u in D}
K={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
for l in open(OUT,encoding='utf8'):
    r=json.loads(l);n+=1
    ok=set(r)==K and '\n' in r['vakya']==False
    ts=[u['tika'] for u in D if u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka']]
    if set(r)!=K or '\n' in r['vakya'] or not any(r['vakya'] in t for t in ts) or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print(r)
print(len(D),n,bad)
