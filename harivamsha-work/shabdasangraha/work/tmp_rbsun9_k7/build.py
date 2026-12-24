import json,sys
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbsun9_k7')
from rows import R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part9.json',encoding='utf-8'))
out='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbsun_part9.jsonl'
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0
with open(out,'w',encoding='utf-8',newline='\n') as f:
    for r in sorted(R,key=lambda x:x[0]):
        u=d[r[0]]
        row=dict(zip(keys,[u['adhyaya'],u['shloka']]+list(r[1:])))
        if '\n' in row['vakya'] or row['vakya'] not in u['tika']: bad+=1;print('BAD',r[0],row['vakya'])
        f.write(json.dumps(row,ensure_ascii=False)+'\n');n+=1
print(len(d),n,bad)
