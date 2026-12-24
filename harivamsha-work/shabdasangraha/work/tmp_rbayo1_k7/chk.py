import json,sys,importlib
mod=importlib.import_module(sys.argv[1]); out=sys.argv[2]=='write'
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part1.json',encoding='utf8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
bad=0
for r in mod.rows:
    t=T.get((r['adhyaya'],r['shloka']))
    if t is None or '\n' in r['vakya'] or r['vakya'] not in t:
        bad+=1;print('BAD',r['shloka'],r['shabda'],r['vakya'])
print(len(mod.rows),'rows',bad,'bad')
if out and bad==0:
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part1.jsonl','a',encoding='utf8') as f:
        for r in mod.rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
