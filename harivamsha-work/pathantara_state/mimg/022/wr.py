import json,importlib,sys
sys.path.insert(0,'C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mimg/022')
out=[]
for m in sys.argv[1:]:
    out.append(importlib.import_module(m).G)
p='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mout022.json'
json.dump(out,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
d=json.load(open(p,encoding='utf-8'));print(len(d),[len(g['occ']) for g in d])
