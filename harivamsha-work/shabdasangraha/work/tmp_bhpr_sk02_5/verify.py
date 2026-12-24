import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('../bh_pr/in/sk02_part5.json',encoding='utf-8'))
keys={}
for u in d: keys.setdefault((str(u['adhyaya']),str(u['shloka'])),[]).append(u['tika'])
rows=[json.loads(l) for l in open('../bh_pr/out/sk02_part5.jsonl',encoding='utf-8')]
bad=[x for x in rows if not any(x['vakya'] in t for t in keys.get((str(x['adhyaya']),str(x['shloka'])),[]))]
print('rows',len(rows),'bad',len(bad),sorted(keys))
for x in bad: print(x['adhyaya'],x['shloka'],x['shabda'],x['vakya'],'|',keys.get((str(x['adhyaya']),str(x['shloka']))))
