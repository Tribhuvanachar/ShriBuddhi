import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ayo2/part4.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtayo2_part4.jsonl'
def emit(rows):
    n=0;bad=0
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for i,t,sh,ar,q,k,v in rows:
            u=D[i]
            if '\n' in v or v not in u['tika']:
                print('BAD',i,v);bad+=1;continue
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':sh,'artha':ar,'kosha_quote':q,'kosha':k,'vakya':v},ensure_ascii=False)+'\n');n+=1
    print(n,'rows',bad,'bad')
