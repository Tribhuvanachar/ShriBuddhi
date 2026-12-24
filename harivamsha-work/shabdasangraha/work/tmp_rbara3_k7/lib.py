import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part3.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part3.jsonl'
def add(rows):
    n=0
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,sh,ar,kq,k,v=r
            u=D[i]; tk=u['tika']
            if isinstance(v,str): a=b=v
            else: a,b=v
            s=tk.find(a)
            if s<0: print('MISSING start',i,a); continue
            e=tk.find(b,s)
            if e<0: print('MISSING end',i,b); continue
            vk=tk[s:e+len(b)]
            if '\n' in vk: print('NL',i,vk); continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":k,"vakya":vk},ensure_ascii=False)+'\n'); n+=1
    print('wrote',n)
