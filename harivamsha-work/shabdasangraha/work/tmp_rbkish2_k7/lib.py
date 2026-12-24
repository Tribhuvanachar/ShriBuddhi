import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part2.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part2.jsonl'
def emit(rows):
    bad=0;lines=[]
    for r in rows:
        i,t,s,a,kq,k,v=r
        u=D[i]
        if v not in u['tika'] or '\n' in v:
            print('BAD',i,v);bad+=1;continue
        lines.append(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False))
    if bad: print('fix failures; nothing written');return
    with open(OUT,'a',encoding='utf8') as f:
        for l in lines:f.write(l+'\n')
    print('wrote',len(lines))
def R(i,s,a,v,t='artha',kq='',k=''): return (i,t,s,a,kq,k,v)
