import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part1.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part1.jsonl'
def emit(rows,first):
    mode='w' if first else 'a'
    bad=0
    with open(OUT,mode,encoding='utf-8',newline='\n') as f:
        for r in rows:
            i,t,sh,ar,kq,ko,vk=r
            u=d[i]
            if vk not in u['tika'] or '\n' in vk:
                print('BAD',i,vk[:60]);bad+=1;continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk},ensure_ascii=False)+'\n')
    print('rows',len(rows),'bad',bad)
