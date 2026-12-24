import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part1.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part1.jsonl'
def flush(rows):
    bad=0
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            i,t,sh,ar,vk=r[:5]; kq=r[5] if len(r)>5 else ''; k=r[6] if len(r)>6 else ''
            u=D[i]
            if vk not in u['tika'] or '\n' in vk:
                print('BAD',i,sh,vk); bad+=1; continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":k,"vakya":vk},ensure_ascii=False)+"\n")
    print('done',len(rows),'bad',bad)
