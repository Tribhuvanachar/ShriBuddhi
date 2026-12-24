import json,glob
fix={'4801':[('ब्रह्मण्या नयसम्पन्ना दीन','ब्रह्मण्याः नयसम्पन्नाः दीन')],'4811':[('परावरविशेषज्ञा याम्','परावरविशेषज्ञाः याम्')]}
rows=[]
for f in sorted(glob.glob('?.tsv')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('\t',1)
        for a,b in fix.get(i,[]): s=s.replace(a,b)
        rows.append({'id':int(i) if i.isdigit() else i,'split':s})
src=json.load(open('../hari_split/part17.json',encoding='utf8'))
print(type(src[0]['id']),len(rows),len(src))
t=type(src[0]['id'])
with open('../hari_split/out/part17.jsonl','w',encoding='utf8') as o:
    for r in rows:
        r['id']=t(r['id']); o.write(json.dumps(r,ensure_ascii=False)+'\n')
