import json,sys
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part47.jsonl'
have=set()
try:
    for l in open(out,encoding='utf8'):have.add(json.loads(l)['id'])
except FileNotFoundError: pass
n=0
with open(out,'a',encoding='utf8') as f:
    for l in open(sys.argv[1],encoding='utf8'):
        l=l.strip()
        if not l:continue
        i,s=l.split('|',1);i=int(i)
        if i in have:continue
        f.write(json.dumps({'id':i,'split':' '.join(s.split())},ensure_ascii=False)+'\n');n+=1
print(n)
