import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part3.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part3.jsonl'
def emit(rows):
    bad=0;lines=[]
    for r in rows:
        i,t,s,a,v=r[:5];kq=r[5] if len(r)>5 else '';k=r[6] if len(r)>6 else ''
        u=D[i]
        if v not in u['tika'] or '\n' in v: print('BAD',i,v);bad+=1;continue
        lines.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False))
    with open(OUT,'a',encoding='utf-8') as f:
        for l in lines:f.write(l+'\n')
    print(len(lines),'written',bad,'bad')
