import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
U=json.load(open(B+'in/sk01_part4.json',encoding='utf-8'))
I={(u['adhyaya'],str(u['shloka'])):(n,u['tika']) for n,u in enumerate(U)}
p=B+'out/sk01_part4.jsonl'
R=[json.loads(l) for l in open(p,encoding='utf-8')]
def key(r):
    n,t=I[(r['adhyaya'],str(r['shloka']))]; return (n,t.find(r['vakya']))
R.sort(key=key)
open(p,'w',encoding='utf-8',newline='\n').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
