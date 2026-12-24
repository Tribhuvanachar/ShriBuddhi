import json,sys,glob
rows={}
for f in sorted(glob.glob('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_hs5_x1/b*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('\t',1); rows[int(i)]=' '.join(s.split())
ids=[r['id'] for r in json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/part5.json',encoding='utf8'))]
print(len(rows),[i for i in ids if i not in rows][:5],[i for i in rows if i not in ids])
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part5.jsonl','w',encoding='utf8') as o:
    for i in ids:
        if i in rows: o.write(json.dumps({'id':i,'split':rows[i]},ensure_ascii=False)+'\n')
