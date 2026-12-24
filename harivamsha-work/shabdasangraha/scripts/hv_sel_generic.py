# usage: hv_sel_generic.py <p>  : work/hv_ctx/p<p>_sel/partN.txt -> out/p<p>x_partN.jsonl, validated
import json,glob,re,os,sys
p=sys.argv[1];bad=0;tot=0;miss=[];lines=0;empty=0
n_parts=len(glob.glob(f'work/hv_ctx/p{p}/part*.json'))
for n in range(1,n_parts+1):
    units=json.load(open(f'work/hv_ctx/p{p}/part{n}.json',encoding='utf-8'))
    ids={u['sloka']:{c['id'] for c in u['cands']} for u in units}
    f=f'work/hv_ctx/p{p}_sel/part{n}.txt'
    if not os.path.exists(f): miss.append(n); continue
    seen=set()
    with open(f'work/hv_ctx/out/p{p}x_part{n}.jsonl','w',encoding='utf-8') as o:
        for l in open(f,encoding='utf-8-sig'):
            m=re.match(r'\s*(\d+-\d+-\d+[a-zA-Z]?)\s*:\s*([\d,\s]*)',l)
            if not m: continue
            s=m.group(1); lines+=1
            for i in map(int,re.findall(r'\d+',m.group(2))):
                if i not in ids.get(s,()): bad+=1; continue
                if (s,i) in seen: continue
                seen.add((s,i)); tot+=1
                o.write(json.dumps({'sloka':s,'id':i,'reason':''},ensure_ascii=False)+'\n')
    empty+=len([s for s in ids if s not in {x[0] for x in seen}])
print('parva',p,'parts',n_parts,'accepted',tot,'bad ids',bad,'missing parts',miss,'shlokas with cands but none chosen',empty)
