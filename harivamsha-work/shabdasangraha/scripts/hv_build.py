import json,glob,sys,openpyxl
# usage: hv_build.py <partsdir> <outprefix> <out.xlsx>
d,pre,outx=sys.argv[1:4]
rows=[];rej=0;tot=0;bad=0;noshl=0
import re
for pf in sorted(glob.glob(f'{d}/part*.json'),key=lambda p:int(re.findall(r'part(\d+)',p)[0])):
    n=re.findall(r'part(\d+)',pf)[0]
    part=json.load(open(pf,encoding='utf-8'))
    idx={}
    for u in part:
        for c in u['cands']: idx[c['id']]=(u,c); tot+=1
    try: lines=open(f'work/hv_ctx/out/{pre}_part{n}.jsonl',encoding='utf-8').read().splitlines()
    except FileNotFoundError: print('missing',pf); continue
    seen=set()
    for l in lines:
        if not l.strip(): continue
        r=json.loads(l)
        if r['id'] not in idx or idx[r['id']][0]['sloka']!=r['sloka'] or r['id'] in seen: bad+=1; continue
        seen.add(r['id']); u,c=idx[r['id']]
        rows.append((u['sloka'],u['mula'],c['word'],c['artha'],c['kosha_quote'],c['kosha'],c['typ'],c['vakya'],'; '.join(c['refs']),r['reason']))
wb=openpyxl.Workbook(); ws=wb.active; ws.title='ಹೊಂದಾಣಿಕೆ'
ws.append(['ಹರಿವಂಶ ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಹರಿವಂಶದ ಶ್ಲೋಕ','ಹರಿವಂಶದ ಪದ','ಅರ್ಥ (ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ಅದೇ ವಿಭಕ್ತಿ)','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ಬಗೆ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ','ವ್ಯಾಖ್ಯಾನ ಮತ್ತು ಸ್ಥಳ','ಈ ಶ್ಲೋಕದ ಪ್രಸಂಗಕ್ಕೆ ಹೊಂದುವ ಕಾರಣ'.replace('പ','ಪ').replace('ര','ರ').replace('സ','ಸ')])
for r in rows: ws.append(list(r))
wb.save(outx)
print('candidates',tot,'accepted',len(rows),'bad',bad,'saved',outx)
