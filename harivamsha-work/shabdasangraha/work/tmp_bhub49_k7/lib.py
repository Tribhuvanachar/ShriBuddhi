import json,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part9.json'
O='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part9.jsonl'
units=json.load(open(P,encoding='utf8'))
def emit(rows):
    n=0
    for r in rows:
        assert '\n' not in r[6] and r[6] in units[r[0]]['tika'],(r[0],r[6])
    with open(O,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            i,t,sh,ar,kq,ko,vk=r
            u=units[i]
            assert '\n' not in vk and vk in u['tika'],(i,vk)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk},ensure_ascii=False)+'\n');n+=1
    print('rows',n)
