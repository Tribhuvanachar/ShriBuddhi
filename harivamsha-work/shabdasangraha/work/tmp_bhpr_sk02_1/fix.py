import json
d=json.load(open('../bh_pr/in/sk02_part1.json',encoding='utf-8'))
tik={}
for u in d: tik.setdefault((u['adhyaya'],u['shloka']),'');tik[(u['adhyaya'],u['shloka'])]+=u['tika']
p='../bh_pr/out/sk02_part1.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
for r in rows:
    if r['shabda']=='आनन्दनिधिम्':
        t=tik[(r['adhyaya'],r['shloka'])]; a=t.index('इत्यानन्दशब्देन'); e=t.index('आनन्दनिधिः',a)+len('आनन्दनिधिः'); r['vakya']=t[a:e]
        r['artha']='कर्माण्युच्यन्ते । तेषां फलपर्यन्तं निधापकत्वेन निधिपालवत् स्वामित्वात् आनन्दनिधिः'
    if r['shabda']=='शोचिषा': r['artha']='रोचिः'
with open(p,'w',encoding='utf-8',newline='\n') as o:
    for r in rows: o.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows),sum(r['vakya'] not in tik[(r['adhyaya'],r['shloka'])] for r in rows))
