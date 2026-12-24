import json
p='../bh_pr/out/sk01_part8.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
drop={'भूभारम्','वाचम्','मनसि','प्राणे','इतरे','तत्परत्वे','त्रित्वे','पञ्चत्वम्','एकत्वे'}
out=[]
for r in rows:
    if r['shabda'] in drop and not (r['shabda']=='वाचम्' and r['artha']=='वेदवाणीं'): continue
    if r['artha']=='आनन्दरूपम्': r['shabda']='लब्धरूपम्'
    out.append(r)
with open(p,'w',encoding='utf-8',newline='\n') as o:
    for r in out: o.write(json.dumps(r,ensure_ascii=False)+'\n')
