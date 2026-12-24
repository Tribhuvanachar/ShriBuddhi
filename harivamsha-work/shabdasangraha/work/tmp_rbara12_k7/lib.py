import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part12.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part12.jsonl'
def add(rows):
    bad=0;lines=[]
    for r in rows:
        i,t,sh,ar,kq,ko,vk=r
        u=D[i]
        if vk not in u['tika'] or '\n' in vk:
            print('BAD',i,vk);bad+=1;continue
        lines.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk},ensure_ascii=False))
    if not bad:
        with open(OUT,'a',encoding='utf8') as f:
            f.write('\n'.join(lines)+'\n')
        print('ok',len(lines))
