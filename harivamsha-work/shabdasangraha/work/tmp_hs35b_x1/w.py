import json,sys
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part35.jsonl'
with open(out,'a',encoding='utf8') as f:
    for line in open(sys.argv[1],encoding='utf8'):
        line=line.strip()
        if not line: continue
        i,s=line.split('|',1)
        f.write(json.dumps({'id':int(i) if i.isdigit() else i,'split':s.strip()},ensure_ascii=False)+'\n')
