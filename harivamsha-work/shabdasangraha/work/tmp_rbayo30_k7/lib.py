import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part30.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part30.jsonl'
def emit(rows):
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for (i,t,sh,ar,kq,ko,s,e) in rows:
            u=D[i];tk=u['tika']
            a=tk.find(s)
            assert a>=0,(i,s)
            if e:
                b=tk.find(e,a)
                assert b>=0,(i,e)
                v=tk[a:b+len(e)]
            else: v=s
            assert '\n' not in v,(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":v},ensure_ascii=False)+'\n')
    print('ok',len(rows))
