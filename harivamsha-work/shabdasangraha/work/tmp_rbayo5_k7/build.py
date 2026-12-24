import json,sys
sys.path.insert(0,'.')
from rows import R
d=json.load(open('../ram_b_ayo/part5.json',encoding='utf-8'))
out=[];bad=0
for i,t,sh,ar,kq,ko,vk in R:
    u=d[i]
    if '\n' in vk or vk not in u['tika']:
        print('BAD',i,vk); bad+=1; continue
    out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk))
print(len(d),len(out),bad)
if not bad:
    open('../out/rbayo_part5.jsonl','w',encoding='utf-8').write(''.join(json.dumps(o,ensure_ascii=False)+'\n' for o in out))
