import json,collections
d=json.load(open('../bh_pr/in/prakashika_sk01_part6.json',encoding='utf-8'))
p='../bh_pr/out/prakashika_sk01_part6.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
def key(r):
    for i,u in enumerate(d):
        if u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika']: return (i,u['tika'].find(r['vakya']))
    return None
bad=[r for r in rows if key(r) is None]
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
badk=[r for r in rows if list(r)!=keys or not r['shabda'] or not r['artha'] or r['type'] not in ('kosha','artha','vyakarana','nirukti','samasa')]
if not bad:
    rows.sort(key=key)
    with open(p,'w',encoding='utf-8',newline='\n') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
dup=[k for k,v in collections.Counter((r['adhyaya'],r['shloka'],r['shabda'],r['artha']) for r in rows).items() if v>1]
print(len(rows),len(bad),len(badk),dup)
