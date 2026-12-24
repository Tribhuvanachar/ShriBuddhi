import json,sys
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part52.jsonl'
with open(out,'a',encoding='utf8') as f:
    for l in open(sys.argv[1],encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split('|',1)
        f.write(json.dumps({'id':int(i) if i.isdigit() else i,'split':s},ensure_ascii=False)+'\n')
