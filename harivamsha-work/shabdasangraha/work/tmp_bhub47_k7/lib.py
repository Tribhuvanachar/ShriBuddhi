import json,sys
N=7
d=json.load(open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part{N}.json',encoding='utf8'))
OUT=f'C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part{N}.jsonl'
def emit(rows):
    out=[]
    for r in rows:
        i,t,sh,ar,kq,ko,s=r[:7]; e=r[7] if len(r)>7 else None
        tk=d[i]['tika']
        a=tk.find(s)
        if a<0:
            print('FAIL',i,s);continue
        if e is None: b=a+len(s)
        else:
            b=tk.find(e,a); assert b>=0,(i,e); b+=len(e)
        v=tk[a:b]; assert '\n' not in v,(i,s)
        out.append(json.dumps({"adhyaya":d[i]['adhyaya'],"shloka":d[i]['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":v},ensure_ascii=False))
    with open(OUT,'a',encoding='utf8') as f:
        f.write('\n'.join(out)+'\n')
    print(len(out))
