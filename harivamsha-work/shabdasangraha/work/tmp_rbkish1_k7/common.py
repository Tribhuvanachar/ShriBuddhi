import json,sys
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part1.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part1.jsonl'
rows=[]
def a(i,t,sh,ar,v,kq="",k=""):
    rows.append((i,dict(adhyaya=U[i]['adhyaya'],shloka=U[i]['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v)))
def flush():
    bad=0
    with open(OUT,'a',encoding='utf-8') as f:
        for i,r in rows:
            if r['vakya'] not in U[i]['tika'] or '\n' in r['vakya']:
                bad+=1;print('BAD',i,r['vakya'])
            f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print('rows',len(rows),'bad',bad)
