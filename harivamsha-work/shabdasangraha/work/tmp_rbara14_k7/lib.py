import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part14.json',encoding='utf-8'))
def emit(rows,mode='a'):
    bad=0
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part14.jsonl',mode,encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=D[i]
            if v not in u['tika'] or '\n' in v:
                print('FAIL',i,v);bad+=1;continue
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n')
    print('bad',bad,'rows',len(rows))
