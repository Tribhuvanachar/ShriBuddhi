import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part1.json',encoding='utf-8'))
U={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part1.jsonl'
def add(rows):
    bad=0;lines=[]
    for r in rows:
        a,s,t,sh,ar,kq,k,v=r
        if v not in U[(a,s)] or '\n' in v: print('BAD',a,s,v);bad+=1;continue
        lines.append(json.dumps(dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False))
    with open(OUT,'a',encoding='utf-8') as f:
        for l in lines:f.write(l+'\n')
    print('added',len(lines),'bad',bad)
