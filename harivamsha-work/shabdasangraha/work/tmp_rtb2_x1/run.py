import json,sys
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rtb2_x1')
from rows import R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_bala/part2.json',encoding='utf-8'))
units={(x['adhyaya'],x['shloka']):x['tika'] for x in d}
print(sorted(set(k[1] for k in units if k[0]==3))[:50])
ok=[];bad=[]
for ad,sh,t,sb,ar,kq,ko,vk in R:
    tk=units.get((ad,sh))
    if tk is None: bad.append((ad,sh,'NOUNIT',vk));continue
    if vk in tk and '\n' not in vk: ok.append(dict(adhyaya=ad,shloka=sh,type=t,shabda=sb,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk))
    else: bad.append((ad,sh,sb,vk))
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakabala_part2.jsonl','w',encoding='utf-8') as f:
    for r in ok: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(ok),len(bad))
for b in bad: print(b)
