import json,sys
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_ud4_x1')
from rows import R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/udyoga/part4.json',encoding='utf-8'))
T={(x['adhyaya'],x['shloka']):x['tika'] for x in d}
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
n=0;drop=0
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/udyoga_part4.jsonl','w',encoding='utf-8') as f:
    for r in R:
        if r[7] in T.get((r[0],r[1]),''):
            f.write(json.dumps(dict(zip(keys,r)),ensure_ascii=False)+'\n'); n+=1
        else:
            drop+=1; print('FAIL',r[0],r[1],r[7])
print(n,drop)
