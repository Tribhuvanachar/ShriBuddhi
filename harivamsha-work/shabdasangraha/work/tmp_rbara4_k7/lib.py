import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part4.json',encoding='utf-8'))
def emit(rows):
    bad=[(r[0],r[6]) for r in rows if r[6] not in d[r[0]]['tika'] or '\n' in r[6]]
    if bad:
        print('BAD',bad);return
    n=0
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part4.jsonl','a',encoding='utf-8') as f:
        for r in rows:
            i,t,sh,ar,kq,ko,vk=r
            u=d[i]
            assert vk in u['tika'] and '\n' not in vk,(i,vk)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk},ensure_ascii=False)+"\n");n+=1
    print(n)
