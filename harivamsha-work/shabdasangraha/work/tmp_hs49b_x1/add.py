import sys,json
src=sys.argv[1]
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part49.jsonl'
have=set()
try:
    for l in open(out,encoding='utf8'): have.add(json.loads(l)['id'])
except FileNotFoundError: pass
with open(out,'a',encoding='utf8') as f:
    for l in open(src,encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        i,s=l.split('|',1)
        i=int(i)
        if i in have: continue
        f.write(json.dumps({'id':i,'split':' '.join(s.split())},ensure_ascii=False)+'\n')
