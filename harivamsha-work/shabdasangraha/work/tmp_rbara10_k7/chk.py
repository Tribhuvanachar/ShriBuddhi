import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part10.json',encoding='utf8'))
bad=0
for ln in open('b1.tsv',encoding='utf8'):
    p=ln.rstrip('\n').split('\t')
    if len(p)!=7: print('LEN',len(p),ln[:60]);bad+=1;continue
    if p[6] not in d[int(p[0])]['tika']: print('BAD',p[0],p[6][:60]);bad+=1
print('bad',bad)
