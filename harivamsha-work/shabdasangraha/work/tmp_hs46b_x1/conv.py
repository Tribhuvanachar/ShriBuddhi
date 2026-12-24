import json,sys,os
src=sys.argv[1]
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part46.jsonl'
os.makedirs(os.path.dirname(out),exist_ok=True)
with open(out,'a',encoding='utf8') as f:
    for l in open(src,encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split(' ',1)
        f.write(json.dumps({'id':int(i) if i.isdigit() else i,'split':s},ensure_ascii=False)+'\n')
