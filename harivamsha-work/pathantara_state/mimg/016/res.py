import json,glob
B='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
inp=json.load(open(B+'mv016.json',encoding='utf-8'))
R={}
for f in sorted(glob.glob(B+'mimg/016/g*.json')):
    g=json.load(open(f,encoding='utf-8')); R[g['id']]=g
out=[]
for g in inp:
    if g['id'] in R: out.append(R[g['id']])
    else: out.append({"id":g['id'],"para":"","occ":[{"rid":o['rid'],"status":"unverified","reading":o['reading'],"link":o['link'],"link_changed":False,"printed_page":"","hv_named":False,"note":"not yet checked"} for o in g['occ']]})
json.dump(out,open(B+'mout016.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
d=json.load(open(B+'mout016.json',encoding='utf-8'))
from collections import Counter
print(len(d),Counter(o['status'] for g in d for o in g['occ']),sum(o['link_changed'] for g in d for o in g['occ']))
for g,i in zip(d,inp): assert [o['rid'] for o in g['occ']]==[o['rid'] for o in i['occ']]
