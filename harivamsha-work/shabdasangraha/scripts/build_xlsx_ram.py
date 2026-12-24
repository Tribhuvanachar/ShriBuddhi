import json,glob,sys,collections,re
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/scripts')
from ram_labels import fix_map
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
# usage: build_xlsx_ram.py <workdir> <outprefix> <out jsonl prefix> <nparts> <kanda_no> <kanda_name> <commentary_name> <source_dir_for_check or ->
wd,outname,jp,n,kno,kname,cname,srcdir=sys.argv[1:9];n=int(n);kno=int(kno)
B='C:/GitHub/Vyakhyana_shabdasangraha/'
tika={}
for i in range(1,n+1):
    for u in json.load(open(B+f'work/{wd}/part{i}.json',encoding='utf8')): tika[(u['adhyaya'],u['shloka'])]=(tika[(u['adhyaya'],u['shloka'])]+'\n'+u['tika']) if (u['adhyaya'],u['shloka']) in tika else u['tika']
# source check: every paragraph of every unit exists in the source sarga file, and label marker exists
src={};bad_src=0
if srcdir!='-':
    for sg in {a for a,_ in tika}:
        src[sg]=open(f'{srcdir}/sarga_{sg:03d}.txt',encoding='utf8').read()
    for (a,s),t in tika.items():
        for p in t.split('\n'):
            if p not in src[a]: bad_src+=1;print('SRC MISSING',a,s,p[:40])
        if f'{kno}.{a}.{s} ।।' not in src[a] and s!='0': bad_src+=1;print('LABEL MISSING',a,s)
print('units',len(tika),'source check failures',bad_src)
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
rows=[];bad=0
for i in range(1,n+1):
    for l in open(B+f'work/out/{jp}_part{i}.jsonl',encoding='utf8'):
        if not l.strip(): continue
        r=json.loads(l)
        if set(r)!=keys or r['vakya'] not in tika.get((r['adhyaya'],r['shloka']),'') or '\n' in r['vakya']: print('BAD',i,r.get('adhyaya'),r.get('shloka'));bad+=1;continue
        rows.append(r)
print(len(rows),'bad',bad,collections.Counter(r['type'] for r in rows))
LM=fix_map(sorted(glob.glob(B+f'work/{wd}/part*.json'),key=lambda f:int(re.search(r'part(\d+)',f).group(1))))
import os
SRCN=os.environ.get('SRCNAME','ಗೀತಾ ಸೂಪರ್‌ಸೈಟ್')
kn={'kosha':'ಕೋಶಸಹಿತ','artha':'ಅರ್ಥ','vyakarana':'ವ್ಯಾಕರಣ','nirukti':'ನಿರ್ವಚನ'}
H=['ಕಾಂಡ-ಸರ್ಗ-ಶ್ಲೋಕ','ಶಬ್ದ (ಅದೇ ವಿಭಕ್ತಿ)','ಅರ್ಥ (ಅದೇ ವಿಭಕ್ತಿ)','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ','ಬಗೆ','ಕಾಂಡ','ಸರ್ಗ','ಶ್ಲೋಕ','ಮೂಲ','ವ್ಯಾಖ್ಯಾನ']
wb=Workbook();wb.remove(wb.active)
def sheet(nm,rs):
    ws=wb.create_sheet(nm);ws.append(H)
    for r in rs: ws.append([f"{kno}-{r['adhyaya']}-{LM.get((r['adhyaya'],r['shloka']),r['shloka'])}",r['shabda'],r['artha'],r['kosha_quote'] or None,r['kosha'] or None,r['vakya'],kn.get(r['type'],r['type']),kno,r['adhyaya'],LM.get((r['adhyaya'],r['shloka']),r['shloka']),SRCN,cname])
    for c in ws[1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='00DDDDDD')
    for k,w in zip('ABCDEFGHIJKL',[13,22,38,42,13,80,12,7,7,9,22,12]): ws.column_dimensions[k].width=w
    for row in ws.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
sheet('ಎಲ್ಲವೂ',rows)
for t,nm in kn.items(): sheet(nm,[r for r in rows if r['type']==t])
out=B+f'ramayana/{outname}.xlsx';wb.save(out);print('saved',out)
