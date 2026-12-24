import json
u=json.load(open('../bh_pr/in/prakashika_sk02_part2.json',encoding='utf-8'))
rows=[json.loads(l) for l in open('../bh_pr/out/prakashika_sk02_part2.jsonl',encoding='utf-8')]
bad=[]
for r in rows:
    if not any(str(x['adhyaya'])==str(r['adhyaya']) and str(x['shloka'])==str(r['shloka']) and r['vakya'] in x['tika'] for x in u): bad.append(r)
    assert list(r)==['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
dup=len(rows)-len({(r['adhyaya'],r['shloka'],r['shabda'],r['artha']) for r in rows})
print(len(rows),len(bad),dup,len(u))
for r in bad: print(r['shloka'],r['shabda'],r['vakya'])
