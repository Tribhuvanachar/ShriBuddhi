import json,sys
# usage: add.py rowsfile  ; line: idx;;type;;shabda;;artha;;kq;;kosha;;vakya
d=json.load(open('../ram_b_ara/part8.json',encoding='utf-8'))
out=open('../out/rbara_part8.jsonl','a',encoding='utf-8')
n=0;bad=0
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    f=ln.split(';;')
    assert len(f)==7,ln
    i=int(f[0]);u=d[i]
    if f[6] not in u['tika']: print('BAD',i,f[6]);bad+=1;continue
    out.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':f[1],'shabda':f[2],'artha':f[3],'kosha_quote':f[4],'kosha':f[5],'vakya':f[6]},ensure_ascii=False)+'\n');n+=1
print(n,'written',bad,'bad')
