import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ayo2/part2.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtayo2_part2.jsonl'
def emit(rows):
    bad=0;lines=[]
    for r in rows:
        idx,t,sh,ar,vk=r[:5];q=r[5] if len(r)>5 else '';k=r[6] if len(r)>6 else ''
        u=D[idx]
        if vk not in u['tika'] or '\n' in vk: print('BAD',idx,vk);bad+=1;continue
        lines.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":q,"kosha":k,"vakya":vk},ensure_ascii=False))
    if bad: print('FAILED',bad)
    open(OUT,'a',encoding='utf-8').write('\n'.join(lines)+'\n');print('appended',len(lines))
