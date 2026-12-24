import openpyxl,docx,sys,re,collections
src,outd,outx=sys.argv[1:4]; keep=sys.argv[4].split(',')
P={1:'आदि',2:'सभा',3:'वन',4:'विराट',5:'उद्योग',6:'भीष्म',7:'द्रोण',8:'कर्ण',9:'शल्य',10:'सौप्तिक',11:'स्त्री',12:'शान्ति',13:'अनुशासन',14:'आश्वमेधिक',15:'आश्रमवासिक',16:'मौसल',17:'महाप्रस्थानिक',18:'स्वर्गारोहण'}
K={1:'बालकाण्डम्',2:'अयोध्याकाण्डम्',3:'अरण्यकाण्डम्',4:'किष्किन्धाकाण्डम्',5:'सुन्दरकाण्डम्'}
# manual synonym consolidation for the pilot: word -> ordered list of (kind, artha) to show (others are synonyms of these)
SPEC={'आख्यानम्':[('','पुरावृत्तकथनरूपम्'),('','प्रबन्धविशेषः')],
 'पदम्':[('','पदनीयं प्राप्यस्थानम्'),('निरुक्तिः','पद्यत इति पदं परमप्राप्यम्'),('निरुक्तिः','पदनीयं मोक्षम्'),('','स्थानम्')],
 'यशः':[('','परचित्तचमत्कृतिजनको गुणौघः कीर्तिः साधुतयाऽन्यैः कथनम्'),('','धर्मनिमित्ता कीर्तिः'),('','ख्यातिः')],
 'अद्भुतम्':[('','चेतसो विस्मयकरम्'),('','आश्चर्यम्')],
 'सत्यम्':[('','यथार्थम्')]}
def loc(ref):
    m=re.match(r'(MBh-नीलकण्ठ|रामायण-तिलक|रामायण-भूषण) (\d+)-(\d+)-(.+)',ref); s,a,b,c=m.groups(); a=int(a)
    if s.startswith('MBh'): return 'महाभारतम् — '+P[a]+f'पर्व — नीलकण्ठीयम् {a}-{b}-{c}'
    return 'रामायणम् — '+K[a]+(' — तिलकम् ' if 'तिलक' in s else ' — भूषणम् ')+f'{a}-{b}-{c}'
rows=collections.OrderedDict(); mula={}
for r in openpyxl.load_workbook(src).active.iter_rows(min_row=2,values_only=True):
    if r[0] in keep: rows.setdefault(r[0],[]).append(r); mula[r[0]]=r[1]
used=set()
d=docx.Document()
d.add_heading('हरिवंशः — भविष्यपर्व — अध्यायौ १३४, १३५ (प्रारूपम्)',1)
for s in keep:
    d.add_paragraph().add_run(mula[s]).bold=True
    d.add_paragraph().add_run('व्याख्यान्तरोदाहृतकठिनशब्दार्थः').bold=True
    byw=collections.OrderedDict(); 
    for r in rows[s]: byw.setdefault(r[2],[]).append(r)
    chunks=[]
    for w,rs in byw.items():
        ms=collections.OrderedDict()
        for r in rs:
            kind={'ವ್ಯಾಕರಣ':'व्याकरणम्','ನಿರ್ವಚನ':'निरुक्तिः'}.get(r[6],'')
            ms.setdefault((kind,r[3]),set())
            if r[4]: ms[(kind,r[3])].add(f'{r[4]} इति {r[5]}')
        # kosha-bearing sense of same artha text across kinds: merge cites by artha
        if w in SPEC:
            cites=collections.defaultdict(set)
            for (k,a),c in ms.items(): cites[a]|=c
            order=[]
            for k,a in SPEC[w]:
                kk=[x for x in ms if x[1]==a and (x[0]==k)] or [x for x in ms if x[1]==a]
                assert kk,(w,k,a); order.append((kk[0],cites[a]))
        else:
            order=[(x,c) for x,c in ms.items()]
        grp=lambda it:(2 if (it[1] and not it[0][0]) else (1 if it[0][0]=='निरुक्तिः' else (1.5 if it[0][0] else 0)))
        order=sorted(order,key=grp)
        shown={x[1] for x,c in order}
        for r in rs:
            r_used = (r[3] in shown)
            used.add((r[0],r[2],r[3],r[4],r[7]) if r_used else None)
        def nt(a): return re.sub(r'म्(?=\s|$)','ं',a).replace(' ','')
        first_tok=order[0][0][1].split()[0]
        def strip(a):
            toks=a.split()
            return ' '.join(toks[1:]) if len(toks)>1 and re.sub(r'म्$','ं',toks[0])==re.sub(r'म्$','ं',first_tok) else a
        first=order[0]; rest=order[1:]
        mid=[(k,a) for (k,a),c in rest if not c]
        kos=[((k,a),c) for (k,a),c in rest if c]
        txt=first[0][1]+((' ('+'; '.join(sorted(first[1]))+')') if first[1] else '')
        seg=[txt]
        prev=nt(first[0][1])+''.join(nt(a) for k,a in mid)
        alts=[strip(a) for k,a in mid]; quotes=[]
        for (k,a),c in kos:
            if not nt(a).rstrip('ं') in prev: alts.append(a)
            quotes.append('; '.join(sorted(c))); prev+=nt(a)
        if alts: seg.append(', '.join(alts)+' इति वा')
        seg+=quotes
        parts=seg
        chunks.append(f'{w} — '+'; '.join(parts))
    d.add_paragraph(' | '.join(chunks))
    d.add_paragraph('')
d.save(outd)
wb=openpyxl.Workbook(); ws=wb.active; ws.title='ಉಲ್ಲೇಖ'
ws.append(['ಹರಿವಂಶ ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಹರಿವಂಶದ ಪದ','ನೀಡಿದ ಅರ್ಥ / ವ್ಯಾಕರಣ / ನಿರುಕ್ತಿ','ಬಗೆ','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ (ಮೂಲ)','ವ್ಯಾಖ್ಯಾನ ಮತ್ತು ಸ್ಥಳ','ಹರಿವಂಶ ಪ್ರಸಂಗಕ್ಕೆ ಹೊಂದುವ ಕಾರಣ','ಓದುವ ಕಡತದಲ್ಲಿ ಬಳಕೆ'])
for s in keep:
    for r in rows[s]:
        u=(r[0],r[2],r[3],r[4],r[7]) in used
        for ref in r[8].split('; '):
            ws.append([r[0],r[2],r[3],r[6],r[4],r[5],r[7],loc(ref),r[9],'ಬಳಸಿದೆ' if u else 'ಸಮಾನಾರ್ಥವಾದ್ದರಿಂದ ಬಿಟ್ಟಿದೆ'])
wb.save(outx); print('ok')
