import json,glob,re,collections
from split12 import S
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml.ns import qn
B='C:/GitHub/Vyakhyana_shabdasangraha/'
P=[('adi',1,'आदि'),('sabha',2,'सभा'),('vana',3,'वन'),('virata',4,'विराट'),('udyoga',5,'उद्योग'),('bhishma',6,'भीष्म'),('drona',7,'द्रोण'),('karna',8,'कर्ण'),('shalya',9,'शल्य'),('sauptika',10,'सौप्तिक'),('stri',11,'स्त्री'),('shanti',12,'शान्ति'),('anushasana',13,'अनुशासन'),('ashvamedhika',14,'आश्वमेधिक'),('ashramavasika',15,'आश्रमवासिक'),('mausala',16,'मौसल'),('mahaprasthanika',17,'महाप्रस्थानिक'),('svargarohana',18,'स्वर्गारोहण')]
AVY=set('च तु वै हि एव अपि न ह इति इव वा अथ तत्र अत्र ततः तदा यथा तथा यदा यदि मा कथम् किम् अतः पुनः सर्वथा पश्चात् अभितः समन्ततः सहसा पुरा पूर्वम् कदाचन कथञ्चन यावत् इह अनन्तरम् नूनम् सह तावत् अद्य सदा नु अहो उत'.split())
def norm(w): return re.sub('ं$','म्',w.replace('ऽ','').strip())
idx=collections.defaultdict(list)
for p,n,nm in P:
    tk={}
    for f in glob.glob(B+f'work/{p}/part*.json'):
        for u in json.load(open(f,encoding='utf8')): tk[(u['adhyaya'],u['shloka'])]=u['tika']
    for f in glob.glob(B+f'work/out/{p}_part*.jsonl'):
        for l in open(f,encoding='utf8'):
            if l.strip():
                r=json.loads(l)
                if r['vakya'] in tk.get((r['adhyaya'],r['shloka']),''): r['n']=n;r['pname']=nm;idx[norm(r['shabda'])].append(r)
mula={(o['adhyaya'],o['shloka']):o['mula'] for o in json.load(open('mula_1_2.json',encoding='utf8'))}
ENDS=[('ः',''),('म्',''),('स्य',''),('ेन',''),('ाय',''),('ात्',''),('े',''),('ाः',''),('ान्',''),('ैः',''),('ेभ्यः',''),('ाणाम्',''),('ेषु',''),('ौ',''),('ेषाम्',''),('ानाम्',''),('ाणि',''),('स्य','' ),('ाम्',''),('ेः','ि'),('ेः','ु'),('ये','ि'),('वे','ु'),('ीनाम्','ी'),('ीम्','ी'),('याः','ा'),('यै','ा'),('या','ा'),('ायाः','ा'),('ायै','ा'),('ायाम्','ा'),('ाभिः','ा'),('ासु','ा'),('ाम्','ा'),('ं','')]
def stems(w):
    w=norm(w);out={w}
    for e,rep in ENDS:
        if w.endswith(e) and len(w)>len(e): out.add(w[:-len(e)]+rep)
    return {x for x in out if len([c for c in x if not ('\u093e'<=c<='\u094d' or c in 'ंः')])>=2}
sidx=collections.defaultdict(list)
for k_,rs_ in idx.items():
    if ' ' in k_ or k_ in AVY: continue
    for st_ in stems(k_): sidx[st_].append(k_)
KEEPK={tuple(t) for t in json.load(open('keepkeys.json',encoding='utf8'))}
CURK=[None,None]
def pick(rs2):
    return [r for r in rs2 if (CURK[0][0],CURK[0][1],CURK[1],r['shabda'],r['artha'],r['vakya']) in KEEPK]
RANK={'kosha':0,'nirukti':1,'vyakarana':2,'artha':3}
CAP=3
PRON=set('अहम् अयम् इमाम् इमम् एनम् एषः एतत् अस्मान् अस्मात् भवान् त्वम् त्वया त्वत्तः तव मम नः मे माम् ते तम् तान् तौ सः सा तेषाम् तेन तस्य तस्मिन् तस्मात् येन यस्य यः या यत् कः के कस्मिन् असौ अस्य अनेन अत्र'.split())
def res_seen(res): return {w for w,_,_,_ in res}
def entries(k):
    out=[];seen=set()
    for w in S[k].split():
        if w=='।' or w in AVY or w in seen: continue
        seen.add(w)
        rs=idx.get(norm(w))
        if not rs: continue
        uniq={};
        for r in rs: uniq.setdefault((r['artha'],r['vakya']),r)
        rs2=sorted(uniq.values(),key=lambda r:(RANK[r['type']],len(r['vakya'])))
        CURK[0]=k;CURK[1]=w;pk=pick(rs2)
        if pk: out.append((w,pk,len(rs2),[]))
    for ei,(w,rs2,tn,_) in enumerate(out): pass
    # tier2
    exact={w for w,_,_,_ in out}
    res=[]
    for w in S[k].split():
        if w=='।' or w in AVY or w in res_seen(res): continue
        if norm(w) in idx or w in PRON: continue
        forms=set()
        for st_ in stems(w): forms.update(sidx.get(st_,[]))
        forms.discard(norm(w))
        forms={f for f in forms if f not in AVY}
        if not forms: continue
        cand=[r for f in forms for r in idx[f]]
        uniq={}
        for r in cand: uniq.setdefault((r['shabda'],r['artha'],r['vakya']),r)
        rs2=sorted(uniq.values(),key=lambda r:(RANK[r['type']],len(r['vakya'])))
        CURK[0]=k;CURK[1]=w;pk=pick(rs2)
        if pk: res.append((w,pk,len(rs2),True))
    return out+[(w,rs,tn,True) for w,rs,tn,_ in res]
FONT='Noto Serif Devanagari'
d=Document()
sec=d.sections[0];sec.left_margin=sec.right_margin=Cm(2.2);sec.top_margin=sec.bottom_margin=Cm(2)
st=d.styles['Normal'];st.font.name=FONT;st.font.size=Pt(12)
st.element.rPr.rFonts.set(qn('w:cs'),FONT);st.element.rPr.rFonts.set(qn('w:eastAsia'),FONT)
def para(text='',bold=False,size=None,italic=False,indent=0,color=None,after=4,align=None):
    p=d.add_paragraph();pf=p.paragraph_format;pf.left_indent=Cm(indent);pf.space_after=Pt(after);pf.space_before=Pt(0)
    if text:
        r=p.add_run(text);r.bold=bold;r.italic=italic
        if size: r.font.size=Pt(size)
        if color: r.font.color.rgb=RGBColor(*color)
        rpr=r._r.get_or_add_rPr();rf=rpr.find(qn('w:rFonts'))
        if rf is None:
            from docx.oxml import OxmlElement
            rf=OxmlElement('w:rFonts');rpr.append(rf)
        for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),FONT)
    return p
def run(p,text,bold=False,italic=False,size=None,color=None):
    r=p.add_run(text);r.bold=bold;r.italic=italic
    if size: r.font.size=Pt(size)
    if color: r.font.color.rgb=RGBColor(*color)
    from docx.oxml import OxmlElement
    rpr=r._r.get_or_add_rPr();rf=OxmlElement('w:rFonts')
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),FONT)
    rpr.append(rf);return r
para('हरिवंशः — भविष्यपर्व — अध्यायौ १, २',bold=True,size=16,after=2)
para('(पूर्वव्याकृतभावदीपप्रदर्शनम् — प्रारूपम्; अव्ययानि न गृहीतानि; प्रकृतप्रसङ्गसङ्गतान्येव गृहीतानि)',italic=True,size=11,color=(90,90,90),after=12)
tot=0;shl_with=0;lines_html=[]
cur=None
for k in S:
    if k[0]!=cur:
        cur=k[0];para(f'अध्यायः {"१" if cur==1 else "२"}',bold=True,size=14,after=6)
    para(mula[k],bold=True,size=13,after=4)
    es=entries(k)
    if es:
        shl_with+=1
        para('(पूर्वव्याकृतभावदीपः)',bold=True,size=11,indent=0.6,color=(120,40,20),after=2)
        for w,rs,tn,t2 in es:
            for i,r in enumerate(rs):
                tot+=1
                p=para('',indent=0.9,after=1);p.paragraph_format.first_line_indent=Cm(-0.4)
                run(p,'• ',size=11);run(p,w,bold=True,size=11)
                if t2: run(p,' ≈ '+r['shabda'],italic=True,size=10,color=(120,40,20))
                TAG={'vyakarana':'[व्याकरणम्]','nirukti':'[निरुक्तिः]','kosha':'[कोशः]'}
                if r['type'] in TAG: run(p,' '+TAG[r['type']],bold=True,size=9,color=(40,90,40))
                if r['artha'] and r['artha']!=r['shabda']: run(p,' — '+r['artha'],size=11)
                else: run(p,' — ',size=11)
                if r['kosha_quote']: run(p,f"  [कोशः: {r['kosha_quote']}"+(f" — {r['kosha']}" if r['kosha'] else '')+']',italic=True,size=10,color=(60,60,60))
                pass
                q=para('',indent=1.3,after=3)
                run(q,'“'+r['vakya']+'”',italic=True,size=10,color=(70,70,70))
                run(q,f"  (भावदीपे {r['pname']}पर्वणि {r['n']}-{r['adhyaya']}-{r['shloka']})",size=9,color=(130,130,130))
    para('',after=6)
d.save(B+'Harivamsha_Bhavishya_1-2_purvavyakhyata_bhavadipa_TEMP.docx')
print('tier2 entries',sum(1 for k in S for e in entries(k) if e[3]));print('shlokas',len(S),'with match',shl_with,'entries',tot)
import sys;sys.exit()
print('--- tier2 pairs')
pp=collections.Counter()
for k in S:
    for w,rs,tn,t2 in entries(k):
        if t2: pp[(w,tuple(sorted({r['shabda'] for r in rs})))]+=1
for (w,f),c in sorted(pp.items()): print(w,'≈',' / '.join(f))
