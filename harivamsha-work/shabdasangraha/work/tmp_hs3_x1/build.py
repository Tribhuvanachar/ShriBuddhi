import json
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part3.jsonl','w',encoding='utf8')
n=0
for f in 'abc':
    for l in open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_hs3_x1/{f}.txt',encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split(' ',1)
        out.write(json.dumps({'id':int(i),'split':s},ensure_ascii=False)+'\n');n+=1
print(n)
