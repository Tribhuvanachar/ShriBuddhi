import json,sys
rows=[l.rstrip('\n').split('|',1) for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_hs23_x1/data.txt',encoding='utf-8') if l.strip()]
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part23.jsonl','w',encoding='utf-8') as f:
    for i,s in rows: f.write(json.dumps({"id":int(i),"split":" ".join(s.split())},ensure_ascii=False)+"\n")
print(len(rows))
