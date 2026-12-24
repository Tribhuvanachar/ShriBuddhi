import sys,json
src=sys.argv[1]
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part32.jsonl'
have=set()
try:
    for l in open(out,encoding='utf8'): have.add(json.loads(l)['id'])
except FileNotFoundError: pass
n=0
with open(out,'a',encoding='utf8') as f:
    for l in open(src,encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split(' ',1)
        if int(i) in have or i in have: continue
        f.write(json.dumps({'id':int(i),'split':s},ensure_ascii=False)+'\n'); n+=1
print(n)
