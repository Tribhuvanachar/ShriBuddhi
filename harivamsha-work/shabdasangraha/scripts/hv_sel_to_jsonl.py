# bh_sel/partN.txt ("sloka: id,id") -> work/hv_ctx/out/bhx_partN.jsonl, validated against candidate parts
import json,glob,re,os
bad=0;tot=0;miss=[]
for n in range(1,50):
    units=json.load(open(f'work/hv_ctx/bh/part{n}.json',encoding='utf-8'))
    ids={u['sloka']:{c['id'] for c in u['cands']} for u in units}
    f=f'work/hv_ctx/bh_sel/part{n}.txt'
    if not os.path.exists(f): miss.append(n); continue
    seen=set()
    with open(f'work/hv_ctx/out/bhx_part{n}.jsonl','w',encoding='utf-8') as o:
        for l in open(f,encoding='utf-8-sig'):
            m=re.match(r'\s*(\d+-\d+-\d+)\s*:\s*([\d,\s]+)',l)
            if not m: continue
            s=m.group(1)
            for i in map(int,re.findall(r'\d+',m.group(2))):
                if i not in ids.get(s,()): bad+=1; continue
                if (s,i) in seen: continue
                seen.add((s,i)); tot+=1
                o.write(json.dumps({'sloka':s,'id':i,'reason':''},ensure_ascii=False)+'\n')
print('accepted',tot,'bad ids',bad,'missing parts',miss)
