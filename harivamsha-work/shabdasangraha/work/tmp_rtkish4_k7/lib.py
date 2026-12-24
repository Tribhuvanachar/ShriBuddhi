import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part4.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part4.jsonl'
def emit(rows):
    n=0
    bad=[(r[0],r[4]) for r in rows if r[4] not in D[r[0]]['tika'] or '\n' in r[4]]
    if bad:
        print(bad);sys.exit(1)
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,sh,ar,vk=r[:5]
            kq=r[5] if len(r)>5 else ''
            ko=r[6] if len(r)>6 else ''
            u=D[i]
            assert vk in u['tika'] and '\n' not in vk,(i,vk)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk},ensure_ascii=False)+'\n');n+=1
    print(n)
