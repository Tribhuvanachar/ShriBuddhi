import json,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/'
D=json.load(open(P+'ram_b_ara/part2.json',encoding='utf-8'))
OUT=P+'out/rbara_part2.jsonl'
def vk(t,spec):
    if '~~' in spec:
        a,b=spec.split('~~',1)
        i=t.index(a); j=t.index(b,i+len(a)) if not t.startswith(b,i) else i
        j=t.index(b,i); return t[i:j+len(b)]
    assert spec in t,spec
    return spec
def emit(rows,reset=False):
    out=[]
    for r in rows:
        idx,ty,sh,ar,kq,ko,sp=r
        u=D[idx]; v=vk(u['tika'],sp); assert '\n' not in v,(idx,sp)
        out.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":ty,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":v},ensure_ascii=False))
    with open(OUT,'w' if reset else 'a',encoding='utf-8',newline='\n') as f:
        f.write('\n'.join(out)+'\n')
    print(len(out))
def fix(rows):
    new=[]
    for r in rows:
        r=list(r); a=r[6].split('~~')[0]
        if a not in D[r[0]]['tika']:
            for d in (-1,1,-2,2):
                if 0<=r[0]+d<len(D) and a in D[r[0]+d]['tika']:
                    print('remap',r[0],'->',r[0]+d,r[2]); r[0]+=d; break
            else: print('FAIL',r)
        new.append(tuple(r))
    return new
