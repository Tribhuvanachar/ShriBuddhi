import docx,openpyxl,collections,sys
src_doc,src_x,out=sys.argv[1:4]
src=docx.Document(src_doc).paragraphs
items=[];i=0
ps=[p.text for p in src]
# shloka blocks: shloka, heading, entries, blank
blocks=[];j=1
while j<len(ps):
    if ps[j].strip()=='' : j+=1; continue
    blocks.append((ps[j],ps[j+2])); j+=4
rows=collections.OrderedDict()
for r in openpyxl.load_workbook(src_x).active.iter_rows(min_row=2,values_only=True):
    if r[9]!='ಬಳಸಿದೆ': continue
    sh=r[0]; key=(r[1],r[2],r[6])
    rows.setdefault(sh,collections.OrderedDict()).setdefault(key,{'typ':r[3],'kq':r[4],'k':r[5],'locs':[]})['locs'].append(r[7])
shl=list(rows.keys())
assert len(shl)==len(blocks),(len(shl),len(blocks))
d=docx.Document()
d.add_heading('हरिवंशः — भविष्यपर्व — अध्यायौ १३४, १३५ — आकरसहितं प्रारूपम् (परीक्षार्थम्)',1)
TY={'ಅರ್ಥ':'अर्थः','ಕೋಶಸಹಿತ':'कोशः','ವ್ಯಾಕರಣ':'व्याकरणम्','ನಿರ್ವಚನ':'निर्वचनम्'}
for s,(mula,para) in zip(shl,blocks):
    d.add_paragraph().add_run(f'[{s}]  '+mula).bold=True
    d.add_paragraph().add_run('व्याख्यान्तरोदाहृतकठिनशब्दार्थः').bold=True
    d.add_paragraph(para.replace('व्याख्यान्तरोदाहृतकठिनशब्दार्थः',''))
    d.add_paragraph().add_run('आकराः — कुतः कुतः गृहीतम् (परीक्षार्थम्)').bold=True
    for (w,a,v),x in rows[s].items():
        d.add_paragraph(f'• {w} — {a}  [{TY.get(x["typ"],x["typ"])}]')
        d.add_paragraph('   व्याख्यानवाक्यम्: “'+v+'”')
        d.add_paragraph('   स्थानानि: '+' ; '.join(dict.fromkeys(x['locs'])))
    d.add_paragraph('')
d.save(out); print('saved',len(shl))
