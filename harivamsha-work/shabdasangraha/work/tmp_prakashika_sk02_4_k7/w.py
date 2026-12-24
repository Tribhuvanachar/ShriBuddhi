import json,sys
d=json.load(open('../bh_pr/in/prakashika_sk02_part4.json',encoding='utf-8'))
def emit(txt,mode='a'):
    bad=0;out=[]
    for line in txt.strip().split('\n'):
        p=line.split('|')
        i=int(p[0]);t={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}[p[1]]
        sh,ar,vk=p[2],p[3],p[4].replace('\\n','\n')
        kq=p[5] if len(p)>5 else '';ko=p[6] if len(p)>6 else ''
        u=d[i]
        if vk not in u['tika']: print('BAD',i,sh,vk);bad+=1;continue
        out.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk},ensure_ascii=False))
    open('../bh_pr/out/prakashika_sk02_part4.jsonl',mode,encoding='utf-8',newline='\n').write(''.join(x+'\n' for x in out))
    print(len(out),'written',bad,'bad')
