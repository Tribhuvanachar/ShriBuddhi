import json,glob,re,collections
from split import S
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
B='C:/GitHub/Vyakhyana_shabdasangraha/'
P=[('adi',1,'ಆದಿ'),('sabha',2,'ಸಭಾ'),('vana',3,'ವನ'),('virata',4,'ವಿರಾಟ'),('udyoga',5,'ಉದ್ಯೋಗ'),('bhishma',6,'ಭೀಷ್ಮ'),('drona',7,'ದ್ರೋಣ'),('karna',8,'ಕರ್ಣ'),('shalya',9,'ಶಲ್ಯ'),('sauptika',10,'ಸೌಪ್ತಿಕ'),('stri',11,'ಸ್ತ್ರೀ'),('shanti',12,'ಶಾಂತಿ'),('anushasana',13,'ಅನುಶಾಸನ'),('ashvamedhika',14,'ಅಶ್ವಮೇಧಿಕ'),('ashramavasika',15,'ಆಶ್ರಮವಾಸಿಕ'),('mausala',16,'ಮೌಸಲ'),('mahaprasthanika',17,'ಮಹಾಪ್ರಸ್ಥಾನಿಕ'),('svargarohana',18,'ಸ್ವರ್ಗಾರೋಹಣ')]
def norm(w):
    w=w.replace('ऽ','').replace('॥','').strip()
    w=re.sub('ं$','म्',w)
    return w
tika={};idx=collections.defaultdict(list)
kn={'kosha':'ಕೋಶಸಹಿತ','artha':'ಅರ್ಥ','vyakarana':'ವ್ಯಾಕರಣ','nirukti':'ನಿರ್ವಚನ'}
for p,n,nm in P:
    for f in glob.glob(B+f'work/{p}/part*.json'):
        for u in json.load(open(f,encoding='utf8')): tika[(n,u['adhyaya'],u['shloka'])]=u['tika']
    for f in glob.glob(B+f'work/out/{p}_part*.jsonl'):
        for l in open(f,encoding='utf8'):
            if l.strip():
                r=json.loads(l)
                if r['vakya'] in tika.get((n,r['adhyaya'],r['shloka']),''): r['n']=n;r['pname']=nm;idx[norm(r['shabda'])].append(r)
print('index keys',len(idx))
mula={(o['adhyaya'],o['shloka']):o['mula'] for o in json.load(open('mula_134_135.json',encoding='utf8'))}
seen=set();match=[];nomatch=[];split_rows=[]
for k,s in S.items():
    ws=[w for w in s.split() if w!='।']
    split_rows.append((k,mula[k],' | '.join(ws)))
    for w in ws:
        r=idx.get(norm(w))
        if r: 
            seen.add(norm(w)); match.append((k,w,r))
        else: nomatch.append((k,w))
print('words',sum(len(s.split())-s.split().count('।') for s in S.values()),'matched occurrences',len(match),'distinct matched',len(seen),'unmatched occ',len(nomatch))
H=['ಹರಿವಂಶ ಸ್ಥಳ (ಭವಿಷ್ಯಪರ್ವ ಅ-ಶ್ಲೋ)','ಹರಿವಂಶದ ಪದ','ನೀಲಕಂಠೀಯದಲ್ಲಿ ಶಬ್ದ','ಅರ್ಥ','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ಬಗೆ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ','ಪೂರ್ವವ್ಯಾಕೃತಭಾವದೀಪ ಉಲ್ಲೇಖ (ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ)','ಆ ಶ್ಲೋಕದ ಪೂರ್ಣ ವ್ಯಾಖ್ಯಾನ','ಒಟ್ಟು ಹೊಂದಾಣಿಕೆ']
wb=Workbook();wb.remove(wb.active)
ws=wb.create_sheet('ಹೊಂದಾಣಿಕೆ');ws.append(H)
CAP=5
for k,w,rs in match:
    for r in rs[:CAP]:
        ws.append([f'3-{k[0]}-{k[1]}'.replace('3-','ಭ.',1) if False else f'ಭವಿಷ್ಯ {k[0]}.{k[1]}',w,r['shabda'],r['artha'],r['kosha_quote'] or None,r['kosha'] or None,kn.get(r['type'],r['type']),r['vakya'],f"ಪೂರ್ವವ್ಯಾಕೃತಭಾವದೀಪ {r['n']}-{r['adhyaya']}-{r['shloka']} ({r['pname']}ಪರ್ವ)",tika[(r['n'],r['adhyaya'],r['shloka'])],len(rs)])
w2=wb.create_sheet('ಪದವಿಭಾಗ');w2.append(['ಸ್ಥಳ','ಮೂಲ','ಸಂಧಿವಿಚ್ಛೇದ (ಸಮಾಸ ಪೂರ್ಣ)'])
for k,m,s in split_rows: w2.append([f'ಭವಿಷ್ಯ {k[0]}.{k[1]}',m,s])
w3=wb.create_sheet('ಹೊಂದದ ಪದಗಳು');w3.append(['ಸ್ಥಳ','ಪದ'])
for k,w in nomatch: w3.append([f'ಭವಿಷ್ಯ {k[0]}.{k[1]}',w])
for s in wb:
    for c in s[1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='00DDDDDD')
    for row in s.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    s.freeze_panes='A2'
for k,wd in zip('ABCDEFGHIJK',[14,18,18,30,30,12,10,50,26,70,10]): wb['ಹೊಂದಾಣಿಕೆ'].column_dimensions[k].width=wd
wb['ಪದವಿಭಾಗ'].column_dimensions['A'].width=14;wb['ಪದವಿಭಾಗ'].column_dimensions['B'].width=60;wb['ಪದವಿಭಾಗ'].column_dimensions['C'].width=70
wb.save(B+'Harivamsha_antya2_adhyaya_nilakanthiya_match_TEMP.xlsx')
print([ (k,w) for k,w,r in match][:40])
