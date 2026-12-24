import json,sys
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbara16_k7')
import rowsA,rowsB,rowsC
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part16.json',encoding='utf-8'))
rows=rowsA.ROWS+rowsB.ROWS+rowsC.ROWS
rows.sort(key=lambda r:r[0])  # stable: keeps within-unit order
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part16.jsonl','w',encoding='utf-8')
bad=0
for i,t,sh,ar,kq,ko,vk in rows:
    u=d[i]
    if vk not in u['tika'] or '\n' in vk:
        bad+=1;print('BAD',i,vk)
    out.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':sh,'artha':ar,'kosha_quote':kq,'kosha':ko,'vakya':vk},ensure_ascii=False)+'\n')
out.close()
print(len(d),len(rows),bad)
