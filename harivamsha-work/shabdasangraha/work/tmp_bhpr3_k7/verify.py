import json
base='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
U=json.load(open(base+'in/sk01_part3.json',encoding='utf-8'))
R=[json.loads(l) for l in open(base+'out/sk01_part3.jsonl',encoding='utf-8')]
bad=[r for r in R if not any(u['adhyaya']==r['adhyaya'] and str(u['shloka'])==str(r['shloka']) and r['vakya'] in u['tika'] for u in U)]
print('rows',len(R),'failures',len(bad),'units',len(U),'max vakya',max(len(r['vakya']) for r in R))
