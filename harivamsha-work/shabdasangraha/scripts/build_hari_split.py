import json,glob,re,sys,collections
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
B='C:/GitHub/Vyakhyana_shabdasangraha/'
units=json.load(open(B+'work/hari_split/all_units.json',encoding='utf8'))
split={};bad=0
for f in glob.glob(B+'work/hari_split/out/part*.jsonl'):
    for l in open(f,encoding='utf8'):
        if l.strip():
            r=json.loads(l)
            if set(r)=={'id','split'}: split[r['id']]=r['split']
            else: bad+=1
missing=[u['id'] for u in units if u['id'] not in split]
print('units',len(units),'split',len(split),'missing',len(missing),'bad',bad)
pname={1:'ಹರಿವಂಶ',2:'ವಿಷ್ಣು',3:'ಭವಿಷ್ಯ'}
seen=collections.Counter();refs={}
for u in units:
    k=(u['parva'],u['adhyaya'],u['shloka']);seen[k]+=1
    refs[u['id']]=f"{k[0]}-{k[1]}-{k[2]}"+(f"/{seen[k]}" if k in {(1,0,0)} else '')
def words(s): 
    return [w for w in re.split(r'\s+',re.sub(r'[॥।]+',' ',s)) if w and re.search('[\u0900-\u097f]',w) and not re.fullmatch(r'[०-९0-9]+',w)]
H1=['ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಪರ್ವ','ಅಧ್ಯಾಯ','ಶ್ಲೋಕ','ಮೂಲ','ಪದವಿಭಾಗ']
H2=['ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಪದ ಸಂಖ್ಯೆ','ಪದ','ಪರ್ವ','ಅಧ್ಯಾಯ','ಶ್ಲೋಕ']
H3=['ಪದ','ಒಟ್ಟು ಬಳಕೆ','ಸ್ಥಳಗಳು (ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ)']
wb=Workbook();wb.remove(wb.active)
w1=wb.create_sheet('ಶ್ಲೋಕವಾರು');w1.append(H1)
w2=wb.create_sheet('ಪದವಾರು');w2.append(H2)
occ=collections.defaultdict(list);npos=0
for u in units:
    if u['id'] not in split: continue
    ref=refs[u['id']]
    w1.append([ref,u['parva'],u['adhyaya'],u['shloka'],u['mula'],split[u['id']]])
    for i,w in enumerate(words(split[u['id']]),1):
        w2.append([ref,i,w,u['parva'],u['adhyaya'],u['shloka']]);occ[w].append(ref);npos+=1
w3=wb.create_sheet('ಪದಸೂಚಿ');w3.append(H3)
for w,rs in sorted(occ.items(),key=lambda x:(-len(x[1]),x[0])):
    shown=', '.join(rs[:200])+(f' … (+{len(rs)-200})' if len(rs)>200 else '')
    w3.append([w,len(rs),shown])
for ws in wb:
    for c in ws[1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='00DDDDDD')
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
for k,w in zip('ABCDEF',[16,8,9,8,70,80]): w1.column_dimensions[k].width=w
for k,w in zip('ABCDEF',[16,9,24,8,9,8]): w2.column_dimensions[k].width=w
for k,w in zip('ABC',[26,10,100]): w3.column_dimensions[k].width=w
out=B+'Harivamsha_padavibhaga'+('' if not missing else '_PARTIAL')+'.xlsx'
wb.save(out)
print('word tokens',npos,'distinct',len(occ),out)
