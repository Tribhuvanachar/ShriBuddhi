import json,sys,io
sys.stdout.reconfigure(encoding='utf8')
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part8.json',encoding='utf8'))
out='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part8.jsonl'
def load(mod):
    ns={}
    exec(open(mod,encoding='utf8').read(),ns)
    return ns['R']
R=load(sys.argv[1]); bad=0; lines=[]
for t in R:
    idx,ty,sh,ar,vk=t[:5]; kq=t[5] if len(t)>5 else ''; k=t[6] if len(t)>6 else ''
    u=U[idx]
    if vk not in u['tika'] or '\n' in vk:
        bad+=1; print('BAD',idx,vk); continue
    lines.append(json.dumps(dict(adhyaya=u['adhyaya'],shloka=str(u['shloka']),type=ty,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=vk),ensure_ascii=False))
if bad: print('fix first; nothing written')
else:
    open(out,'a',encoding='utf8').write('\n'.join(lines)+'\n'); print('wrote',len(lines))
