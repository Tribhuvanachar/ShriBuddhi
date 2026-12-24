import json,glob,re,openpyxl,collections,sys
from openpyxl.styles import Font,Alignment,PatternFill
sk=int(sys.argv[1]); out=sys.argv[2]
SRC=[('पदरत्नावली','work/bh_pr/out/sk%02d_part*.jsonl','work/bh_pr/in/sk%02d_part*.json'),
     ('प्रकाशिका','work/bh_pr/out/prakashika_sk%02d_part*.jsonl','work/bh_pr/in/prakashika_sk%02d_part*.json'),
     ('भागवतप्रकाशिका','work/bh_pr/out/bhagavataprakashika_sk%02d_part*.jsonl','work/bh_pr/in/bhagavataprakashika_sk%02d_part*.json')]
rows=[];bad=0;seen=set()
for name,o,i in SRC:
    tika=collections.defaultdict(str)
    for f in glob.glob(i%sk):
        for u in json.load(open(f,encoding='utf-8')): tika[(u['adhyaya'],u['shloka'])]+=u['tika']+'\n'
    for f in glob.glob(o%sk):
        for l in open(f,encoding='utf-8-sig'):
            if not l.strip(): continue
            try: r=json.loads(l)
            except: bad+=1; continue
            a,s=int(r['adhyaya']),int(str(r['shloka']).split('-')[0].split(',')[0] or 0)
            if r['vakya'] not in tika.get((a,s),''): bad+=1
            k=(name,a,s,r['shabda'],r['artha'],r.get('kosha_quote',''))
            if k in seen: continue
            seen.add(k); rows.append((a,s,name,r))
order={n:i for i,(n,_,_) in enumerate(SRC)}
rows.sort(key=lambda x:(x[0],x[1],order[x[2]]))
TY={'kosha':'ಕೋಶಸಹಿತ','artha':'ಅರ್ಥ','vyakarana':'ವ್ಯಾಕರಣ','nirukti':'ನಿರ್ವಚನ','samasa':'ಸಮಸ್ತಪದ'}
wb=openpyxl.Workbook()
def sheet(ws,sel,first):
    ws.append(['ಸ್ಕಂಧ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ',first,'ಅರ್ಥ / ವಿಗ್ರಹ','ಬಗೆ','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ವ್ಯಾಖ್ಯಾನ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ'])
    for a,s,n,r in sel:
        ws.append([f'{sk}-{a}-{s}',r['shabda'],r['artha'],TY.get(r['type'],r['type']),r.get('kosha_quote',''),r.get('kosha',''),n,r['vakya']])
    for c,w in zip('ABCDEFGH',[14,26,50,12,34,14,16,70]): ws.column_dimensions[c].width=w
    for c in ws[1]: c.font=Font(bold=True); c.fill=PatternFill('solid',fgColor='DDEBF7')
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='B2'; ws.auto_filter.ref=ws.dimensions
w1=wb.active; w1.title='ಶಬ್ದ ಕೋಶ'; sheet(w1,[x for x in rows if x[3]['type']!='samasa'],'ಶಬ್ದ')
sheet(wb.create_sheet('ಸಮಸ್ತಪದ ಕೋಶ'),[x for x in rows if x[3]['type']=='samasa'],'ಸಮಸ್ತಪದ')
wb.save(out)
c=collections.Counter(x[2] for x in rows); t=collections.Counter(x[3]['type'] for x in rows)
print(len(rows),dict(c),dict(t),'vakya failures',bad,'adhyayas',len({x[0] for x in rows}))
