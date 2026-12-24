base='C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_bhpr5_k7/'
g={}
exec(open(base+'gen1.py',encoding='utf-8').read(),g)
exec(open(base+'gen2.py',encoding='utf-8').read(),g)
out='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/out/sk01_part5.jsonl'
with open(out,'w',encoding='utf-8',newline='\n') as f:
    for i,o in g['R']:
        f.write(json.dumps(o,ensure_ascii=False)+'\n') if 'json' in dir() else None
    
import json
with open(out,'w',encoding='utf-8',newline='\n') as f:
    for i,o in g['R']:
        f.write(json.dumps(o,ensure_ascii=False)+'\n')
d=g['d']
bad=[(i,o['shabda'],o['vakya']) for i,o in g['R'] if o['vakya'] not in d[i]['tika']]
print('rows',len(g['R']),'bad',len(bad),'units',len(d),'units with rows',len({i for i,_ in g['R']}))
for b in bad: print(b)
