import openpyxl,docx,sys,re,collections
src,out=sys.argv[1],sys.argv[2]; keep=sys.argv[3].split(',')
P={1:'आदि',2:'सभा',3:'वन',4:'विराट',5:'उद्योग',6:'भीष्म',7:'द्रोण',8:'कर्ण',9:'शल्य',10:'सौप्तिक',11:'स्त्री',12:'शान्ति',13:'अनुशासन',14:'आश्वमेधिक',15:'आश्रमवासिक',16:'मौसल',17:'महाप्रस्थानिक',18:'स्वर्गारोहण'}
K={1:'बालकाण्डे',2:'अयोध्याकाण्डे',3:'अरण्यकाण्डे',4:'किष्किन्धाकाण्डे',5:'सुन्दरकाण्डे'}
TY={'ಅರ್ಥ':None,'ಕೋಶಸಹಿತ':'कोशः','ವ್ಯಾಕರಣ':'व्याकरणम्','ನಿರ್ವಚನ':'निरुक्तिः'}
def loc(ref):
    m=re.match(r'(MBh-नीलकण्ठ|रामायण-तिलक|रामायण-भूषण) (\d+)-([\d]+)-(.+)',ref)
    s,a,b,c=m.groups(); a=int(a)
    if s.startswith('MBh'): return f'नीलकण्ठीये {P[a]}पर्वणि {a}-{b}-{c}'
    return ('तिलके ' if 'तिलक' in s else 'भूषणे ')+K[a]+f' {a}-{b}-{c}'
rows=collections.defaultdict(list); mula={}
for r in openpyxl.load_workbook(src).active.iter_rows(min_row=2,values_only=True):
    rows[r[0]].append(r); mula[r[0]]=r[1]
d=docx.Document()
d.add_heading('हरिवंशः — भविष्यपर्व — अध्यायौ १३४, १३५',1)
d.add_paragraph('(पूर्वव्याख्यातशब्दार्थप्रदर्शनम् — प्रारूपम् — नीलकण्ठः, रामायणतिलकः, रामायणभूषणम्; अव्ययानि न गृहीतानि; प्रकृतप्रसङ्गसङ्गतान्येव गृहीतानि)')
for s in keep:
    d.add_paragraph(f'[{s}]  '+mula[s]).runs[0].bold=True
    d.add_paragraph('(पूर्वव्याख्यातशब्दार्थाः)')
    for r in rows[s]:
        _,_,w,art,kq,k,typ,vak,refs,why=r
        t=TY.get(typ); line=f'• {w}'+(f' [{t}]' if t else '')+f' — {art}'
        if kq: line+=f"  [कोशः: {kq} — {k}]"
        d.add_paragraph(line)
        d.add_paragraph('“'+vak+'”  ('+'; '.join(loc(x) for x in refs.split('; '))+')')
        d.add_paragraph('   प्रकृते सङ्गतिः: '+why)
    d.add_paragraph('')
d.save(out); print('saved',out)
