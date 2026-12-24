import json
d=json.load(open('../bh_pr/in/prakashika_sk02_part4.json',encoding='utf-8'))
p='../bh_pr/out/prakashika_sk02_part4.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
# drop proper-name headword
rows=[r for r in rows if r['shabda']!='उरुगायः']
open(p,'w',encoding='utf-8',newline='\n').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
fail=sum(not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d) or list(r)!=keys for r in rows)
print(len(d),len(rows),fail,len(rows)-len({(r['adhyaya'],r['shloka'],r['shabda'],r['artha']) for r in rows}))
