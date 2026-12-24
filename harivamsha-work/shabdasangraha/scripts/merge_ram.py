import json,glob,re,sys,collections
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/scripts')
from ram_labels import fix_map
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
# usage: merge_ram.py <kanda_no> <sargas comma list> <out name>
kno=int(sys.argv[1]);SG={int(x) for x in sys.argv[2].split(',')};outname=sys.argv[3]
B='C:/GitHub/Vyakhyana_shabdasangraha/'
def norm(w):
    w=re.sub(r'[\s\u200c\u200d]','',w).replace('ऽ','')
    return re.sub('ं$','म्',w)
ENDS=['ः','म्','स्य','ेन','ाय','ात्','े','ाः','ान्','ैः','ेभ्यः','ाणाम्','ेषु','ौ','ेषाम्','ानाम्','ाम्','ेः','ीम्','ाया','ायाः','ाभिः','ासु','ं']
def stems(w):
    w=norm(w);o={w}
    for e in ENDS:
        if w.endswith(e) and len(w)>len(e): o.add(w[:-len(e)])
    return {x for x in o if len([c for c in x if not('\u093e'<=c<='\u094d' or c in 'ंः')])>=2}
def load(pat,tikaglob):
    tk={}
    for f in glob.glob(tikaglob):
        for u in json.load(open(f,encoding='utf8')): tk[(u['adhyaya'],u['shloka'])]=u['tika']
    rows=[]
    for f in sorted(glob.glob(pat)):
        for l in open(f,encoding='utf8'):
            if l.strip():
                r=json.loads(l)
                if r['adhyaya'] in SG and r['vakya'] in tk.get((r['adhyaya'],r['shloka']),'') and '\n' not in r['vakya']: rows.append(r)
    return rows
tfiles=sorted(glob.glob(B+'work/ram_tilaka_bala/part*.json'),key=lambda f:int(re.search(r'part(\d+)',f).group(1)))
LM=fix_map(tfiles)
def nums(l): 
    if '-' in l:
        a,b=l.split('-');return list(range(int(a),int(b)+1))
    return [int(x) for x in re.findall(r'\d+',l)]
NMAP={}
for (a,raw),disp in LM.items():
    for n in nums(disp): NMAP[(a,n)]=disp
T=load(B+'work/out/ramtilakabala_part*.jsonl',B+'work/ram_tilaka_bala/part*.json')
for r in T: r['shloka']=LM.get((r['adhyaya'],r['shloka']),r['shloka'])
H=load(B+'work/out/rambhushana_part*.jsonl',B+'work/ram_bhushana_pilot/part*.json')
for r in H:
    n=int(re.match(r'\d+',r['shloka']).group()) if re.match(r'\d+',r['shloka']) else 0
    r['shloka']=NMAP.get((r['adhyaya'],n),r['shloka'])
print('tilaka rows',len(T),'bhushana rows',len(H))
kn={'kosha':'ಕೋಶ','artha':'ಅರ್ಥ','vyakarana':'ವ್ಯಾಕರಣ','nirukti':'ನಿರ್ವಚನ'}
def grp(rows):
    g=collections.OrderedDict()
    for r in rows: g.setdefault((r['adhyaya'],r['shloka'],norm(r['shabda'])),[]).append(r)
    return g
gT,gH=grp(T),grp(H)
def snum(s):
    m=re.match(r'\d+',s);return int(m.group()) if m else 0
keys=sorted(set(gT)|set(gH),key=lambda k:(k[0],snum(k[1]),k[1],k[2]))
# stem pairing for leftovers within the same shloka
onlyT=[k for k in keys if k in gT and k not in gH];onlyH=[k for k in keys if k in gH and k not in gT]
pair={};usedH=set()
for kt in onlyT:
    st=stems(kt[2])
    for kh in onlyH:
        if kh in usedH or kh[:2]!=kt[:2]: continue
        if st & stems(kh[2]): pair[kt]=kh;usedH.add(kh);break
def cell(rs,f): 
    v=[f(r) for r in rs if f(r)]
    return '\n'.join((f'{i+1}) {x}' if len(v)>1 else x) for i,x in enumerate(v)) or None
def bhag(rs): return ', '.join(sorted({kn[r['type']] for r in rs})) or None
def kq(rs): return cell(rs,lambda r:r['kosha_quote'] or '')
def kb(rs): return cell(rs,lambda r:r['kosha'] or '')
out=[]
for k in keys:
    if k in usedH: continue
    t=gT.get(k,[]);h=gH.get(k,[]);rup=''
    if k in pair: h=gH[pair[k]];rup=pair[k][2]
    shab=next(iter(t or h))['shabda']
    out.append((k,shab,t,h,rup))
H_=['ಕಾಂಡ-ಸರ್ಗ-ಶ್ಲೋಕ','ಶಬ್ದ','ತಿಲಕದ ಅರ್ಥ','ಭೂಷಣದ ಅರ್ಥ','ತಿಲಕ: ಬಗೆ','ಭೂಷಣ: ಬಗೆ','ತಿಲಕ: ಕೋಶ ಉದ್ಧರಣೆ','ತಿಲಕ: ಕೋಶ','ಭೂಷಣ: ಕೋಶ ಉದ್ಧರಣೆ','ಭೂಷಣ: ಕೋಶ','ತಿಲಕದ ವ್ಯಾಖ್ಯಾನ ವಾಕ್ಯ','ಭೂಷಣದ ವ್ಯಾಖ್ಯಾನ ವಾಕ್ಯ','ಭೂಷಣದ ರೂಪ (ವಿಭಕ್ತಿ ಬೇರೆ)']
wb=Workbook();wb.remove(wb.active)
def sheet(nm,items):
    ws=wb.create_sheet(nm);ws.append(H_)
    for k,shab,t,h,rup in items:
        ws.append([f'{kno}-{k[0]}-{k[1]}',shab,cell(t,lambda r:r['artha']),cell(h,lambda r:r['artha']),bhag(t),bhag(h),kq(t),kb(t),kq(h),kb(h),cell(t,lambda r:r['vakya']),cell(h,lambda r:r['vakya']),rup or None])
    for c in ws[1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='00DDDDDD')
    for kk,w in zip('ABCDEFGHIJKLM',[13,20,38,38,11,11,28,10,28,10,60,60,16]): ws.column_dimensions[kk].width=w
    for row in ws.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
sheet('ಎಲ್ಲವೂ',out)
both=[x for x in out if x[2] and x[3]]
sheet('ಎರಡರಲ್ಲೂ ಇರುವವು',both)
sheet('ಕೇವಲ ತಿಲಕ',[x for x in out if x[2] and not x[3]])
sheet('ಕೇವಲ ಭೂಷಣ',[x for x in out if x[3] and not x[2]])
f=B+f'ramayana/{outname}.xlsx';wb.save(f)
print('rows',len(out),'both',len(both),'stem-paired',len(pair),'only T',sum(1 for x in out if x[2] and not x[3]),'only H',sum(1 for x in out if x[3] and not x[2]));print(f)
