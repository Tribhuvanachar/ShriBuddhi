out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part1.jsonl','a',encoding='utf-8',newline='\n')
bad=0
for (i,t,s,a,kq,k,v) in R:
    u=d[i]
    if v not in u['tika'] or '\n' in v:
        print('FAIL',i,v);bad+=1;continue
    out.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n')
print(len(R),bad)
