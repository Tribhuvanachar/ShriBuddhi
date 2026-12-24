import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part12.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part12.jsonl'
def emit(R):
    bad=0;lines=[]
    for i,t,s,ar,kq,k,v in R:
        u=D[i]
        if v not in u['tika'] or '\n' in v:
            print('BAD',i,v);bad+=1;continue
        lines.append(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':ar,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False))
    if bad: print('not written');return
    with open(OUT,'a',encoding='utf-8',newline='\n') as f:
        for l in lines: f.write(l+'\n')
    print('wrote',len(lines))
