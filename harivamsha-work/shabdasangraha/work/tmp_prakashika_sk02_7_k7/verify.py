import json
d=json.load(open('../bh_pr/in/prakashika_sk02_part7.json',encoding='utf-8'))
L=[json.loads(l) for l in open('../bh_pr/out/prakashika_sk02_part7.jsonl',encoding='utf-8')]
f=[x for x in L if not any(u['adhyaya']==x['adhyaya'] and u['shloka']==x['shloka'] and x['vakya'] in u['tika'] for u in d)]
print('rows',len(L),'failures',len(f),'dups',len(L)-len({json.dumps(x,ensure_ascii=False,sort_keys=True) for x in L}))
