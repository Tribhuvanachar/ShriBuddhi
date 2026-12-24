import openpyxl,docx,sys,re,collections
src,outd,outx=sys.argv[1:4]; keep=sys.argv[4].split(',')
P={1:'आदि',2:'सभा',3:'वन',4:'विराट',5:'उद्योग',6:'भीष्म',7:'द्रोण',8:'कर्ण',9:'शल्य',10:'सौप्तिक',11:'स्त्री',12:'शान्ति',13:'अनुशासन',14:'आश्वमेधिक',15:'आश्रमवासिक',16:'मौसल',17:'महाप्रस्थानिक',18:'स्वर्गारोहण'}
K={1:'बालकाण्डम्',2:'अयोध्याकाण्डम्',3:'अरण्यकाण्डम्',4:'किष्किन्धाकाण्डम्',5:'सुन्दरकाण्डम्'}
NUM='①②③④⑤⑥⑦⑧⑨⑩'
def loc(ref):
    m=re.match(r'(MBh-नीलकण्ठ|रामायण-तिलक|रामायण-भूषण) (\d+)-(\d+)-(.+)',ref); s,a,b,c=m.groups(); a=int(a)
    if s.startswith('MBh'): return 'महाभारतम् — '+P[a]+f'पर्व — नीलकण्ठीयम् {a}-{b}-{c}'
    return 'रामायणम् — '+K[a]+(' — तिलकम् ' if 'तिलक' in s else ' — भूषणम् ')+f'{a}-{b}-{c}'
rows=collections.OrderedDict(); mula={}
for r in openpyxl.load_workbook(src).active.iter_rows(min_row=2,values_only=True):
    if r[0] in keep: rows.setdefault(r[0],[]).append(r); mula[r[0]]=r[1]
d=docx.Document()
d.add_heading('हरिवंशः — भविष्यपर्व — अध्यायौ १३४, १३५ (प्रारूपम्)',1)
for s in keep:
    p=d.add_paragraph(); p.add_run(mula[s]).bold=True
    d.add_paragraph('व्याख्यान्तरोदाहृतकठिनशब्दार्थः').runs[0].bold=True
    byw=collections.OrderedDict()
    for r in rows[s]: byw.setdefault(r[2],[]).append(r)
    for w,rs in byw.items():
        ms=collections.OrderedDict()   # (kind, artha) -> set of kosha cites
        for r in rs:
            _,_,_,art,kq,k,typ,vak,refs,why=r
            kind={'ವ್ಯಾಕರಣ':'व्याकरणम्','ನಿರ್ವಚನ':'निरुक्तिः'}.get(typ,'')
            ms.setdefault((kind,art),set())
            if kq: ms[(kind,art)].add(f'{kq} इति {k}')
        def nz(a): return re.sub(r'म्(?=\s|$)','ं',a).replace(' ','')
        items=list(ms.items()); drop=set()
        for i,((k1,a1),c1) in enumerate(items):
            for j,((k2,a2),c2) in enumerate(items):
                if i!=j and k1==k2 and i not in drop and j not in drop and not c1 and nz(a2).startswith(nz(a1).rstrip('ं')) and len(nz(a1))<len(nz(a2)):
                    c2|=c1; drop.add(i)
        ms=collections.OrderedDict(it for n,it in enumerate(items) if n not in drop)
        parts=[]
        for (kind,art),cites in ms.items():
            t=(kind+' — ' if kind else '')+art
            if cites: t+=' ('+'; '.join(sorted(cites))+')'
            parts.append(t)
        txt=parts[0] if len(parts)==1 else '  '.join(f'{NUM[i]} {t}' for i,t in enumerate(parts))
        d.add_paragraph(f'• {w} — {txt}')
    d.add_paragraph('')
d.save(outd)
wb=openpyxl.Workbook(); ws=wb.active; ws.title='ಉಲ್ಲೇಖ'
ws.append(['ಹರಿವಂಶ ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಹರಿವಂಶದ ಪದ','ನೀಡಿದ ಅರ್ಥ / ವ್ಯಾಕರಣ / ನಿರುಕ್ತಿ','ಬಗೆ','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ (ಮೂಲ)','ವ್ಯಾಖ್ಯಾನ ಮತ್ತು ಸ್ಥಳ','ಹರಿವಂಶ ಪ್ರಸಂಗಕ್ಕೆ ಹೊಂದುವ ಕಾರಣ'])
for s in keep:
    for r in rows[s]:
        for ref in r[8].split('; '):
            ws.append([r[0],r[2],r[3],r[6],r[4],r[5],r[7],loc(ref),r[9]])
wb.save(outx); print('ok',sum(len(v) for v in rows.values()))
