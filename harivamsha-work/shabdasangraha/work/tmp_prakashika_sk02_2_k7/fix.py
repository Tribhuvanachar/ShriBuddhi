import json
p='../bh_pr/out/prakashika_sk02_part2.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
rep={
 'इच्छामनुसृत्य भवतीत्यनुभूरिति':'इच्छामनुसृत्य भवतीत्यनुभूरिति',
 'आत्मघात आत्मनः स्वस्य नाश इव':'आत्मघात आत्मनः स्वस्य नाश',
}
seen=set();out=[]
u=json.load(open('../bh_pr/in/prakashika_sk02_part2.json',encoding='utf-8'))
for r in rows:
    if r['shloka'] in (22,24): r['shloka']-=1
    if r['shabda']=='कुन्तलैः': r['vakya']='कुन्तलैः केशैर्'
    k=(r['shloka'],r['shabda'],r['artha'])
    if k in seen: continue
    seen.add(k);out.append(r)
open(p,'w',encoding='utf-8',newline='\n').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
