import json
d=json.load(open('bh_pr/in/sk01_part1.json',encoding='utf-8'))
rows=[json.loads(l) for l in open('bh_pr/out/sk01_part1.jsonl',encoding='utf-8')]
bad=[r for r in rows if not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d)]
badq=[r for r in rows if r['kosha_quote'] and r['kosha_quote'] not in r['vakya']]
print('rows',len(rows),'bad',len(bad),'badquote',len(badq))
for r in bad+badq: print(r['adhyaya'],r['shloka'],r['shabda'],r['vakya'])
