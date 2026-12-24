from lib import *
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
by={}
for u in d: by.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
n=0;f=0
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or not any(r['vakya'] in t for t in by[(r['adhyaya'],r['shloka'])]): f+=1;print('FAIL',r)
print(len(d),'units',n,'rows',f,'fail')
