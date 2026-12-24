import json,collections
d=json.load(open('../bh_pr/in/sk01_part2.json',encoding='utf-8'))
U={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
rows=[json.loads(l) for l in open('../bh_pr/out/sk01_part2.jsonl',encoding='utf-8')]
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=[r for r in rows if list(r)!=keys or r['vakya'] not in U[(r['adhyaya'],r['shloka'])] or r['kosha_quote'] not in r['vakya']]
dup=[k for k,c in collections.Counter((r['adhyaya'],r['shloka'],r['shabda'],r['artha']) for r in rows).items() if c>1]
print(len(rows),'fail',len(bad),'dup',len(dup),dup)
print(collections.Counter(r['type'] for r in rows))
order=[(r['adhyaya'],r['shloka']) for r in rows]
print(order==sorted(order))
