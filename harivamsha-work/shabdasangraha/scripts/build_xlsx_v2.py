import json,glob,sys,collections,subprocess,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
# usage: build_xlsx_v2.py <workdir> <Pname> <parva_dir> <parva_no>
p,Pname,pdir,pno=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
B='C:/GitHub/Vyakhyana_shabdasangraha/'
raw=subprocess.run(['git','-C','C:/GitHub/ShriBuddhi','show',f'pradeep/nilakantha-mahabharata:data/itihasa/mahabharata/{pdir}/nilakantha/data.json'],capture_output=True,env={**os.environ,'MSYS_NO_PATHCONV':'1'}).stdout
d=json.loads(raw.decode('utf8'))
src={};dup=0
for it in d['items']:
    a=int(it['id'].split('_')[1])
    for s in it['shlokas']:
        t=(s.get('artha') or '').strip()
        if t:
            k=(a,s['number'])
            if k in src: dup+=1
            src[k]=t
print('source units',len(src),'duplicate numbers',dup)
# part files must agree with source
n=len(glob.glob(B+f'work/{p}/part*.json'));mis=0;seen=0
for i in range(1,n+1):
    for u in json.load(open(B+f'work/{p}/part{i}.json',encoding='utf8')):
        seen+=1
        if src.get((u['adhyaya'],u['shloka']))!=u['tika']: mis+=1
print('part units',seen,'mismatch with source',mis)
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
rows=[];bad=0
for i in range(1,n+1):
    for l in open(B+f'work/out/{p}_part{i}.jsonl',encoding='utf8'):
        if not l.strip(): continue
        r=json.loads(l)
        if set(r)!=keys or r['vakya'] not in src.get((r['adhyaya'],r['shloka']),''): print('BAD',i,r.get('adhyaya'),r.get('shloka'));bad+=1;continue
        rows.append(r)
print(len(rows),'bad',bad,collections.Counter(r['type'] for r in rows))
kn={'kosha':'ಕೋಶಸಹಿತ','artha':'ಅರ್ಥ','vyakarana':'ವ್ಯಾಕರಣ','nirukti':'ನಿರ್ವಚನ'}
H=['ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಶಬ್ದ (ಅದೇ ವಿಭಕ್ತಿ)','ಅರ್ಥ (ಅದೇ ವಿಭಕ್ತಿ)','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ','ಬಗೆ','ಅಧ್ಯಾಯ','ಶ್ಲೋಕ']
wb=Workbook();wb.remove(wb.active)
def sheet(nm,rs):
    ws=wb.create_sheet(nm);ws.append(H)
    for r in rs: ws.append([f"{pno}-{r['adhyaya']}-{r['shloka']}",r['shabda'],r['artha'],r['kosha_quote'] or None,r['kosha'] or None,r['vakya'],kn.get(r['type'],r['type']),r['adhyaya'],r['shloka']])
    for c in ws[1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='00DDDDDD')
    for k,w in zip('ABCDEFGHI',[12,22,38,42,13,80,12,9,8]): ws.column_dimensions[k].width=w
    for row in ws.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
sheet('ಎಲ್ಲವೂ',rows)
for t,nm in kn.items(): sheet(nm,[r for r in rows if r['type']==t])
out=B+f'{Pname}_Nilakanthiya_shabdasangraha_v2.xlsx'
wb.save(out);print('saved',out)
