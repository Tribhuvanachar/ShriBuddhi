import json,sys
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part5.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part5.jsonl'
def emit(rows,start=0):
    p=start;n=0
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            t,sh,ar,vk=r[:4]; kq=r[4] if len(r)>4 else ''; k=r[5] if len(r)>5 else ''
            assert '\n' not in vk
            q=p
            while q<len(U) and vk not in U[q]['tika']: q+=1
            if q>=len(U):
                # try from beginning
                print('NOTFOUND-forward',vk); continue
            p=q;u=U[q]
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":k,"vakya":vk},ensure_ascii=False)+'\n');n+=1
    print('rows',n,'last unit',p)
