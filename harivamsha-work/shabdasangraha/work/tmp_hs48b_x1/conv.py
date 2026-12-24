import json,sys,os
src=sys.argv[1]
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part48.jsonl'
os.makedirs(os.path.dirname(out),exist_ok=True)
have=set()
if os.path.exists(out):
    have={json.loads(l)['id'] for l in open(out,encoding='utf-8') if l.strip()}
with open(out,'a',encoding='utf-8') as f:
    for l in open(src,encoding='utf-8'):
        l=l.strip()
        if not l: continue
        i,s=l.split('|',1)
        if i in have or int(i) in have: continue
        d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/part48.json',encoding='utf-8')) if False else None
        f.write(json.dumps({'id':int(i),'split':s.strip()},ensure_ascii=False)+'\n')
