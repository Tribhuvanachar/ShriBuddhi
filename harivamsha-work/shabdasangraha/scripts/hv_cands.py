import openpyxl,pickle,json,sys,collections
# usage: hv_cands.py <outdir> <parva> <adh_from> <adh_to> [chars_per_part]
STOP=set("""च तु एव न वै वा अपि इव यथा तथा अथ तत्र अत्र ततः यतः कुतः इति नाम पुरा तदा यदा एवम् इह इदम् अयम् सः सा तत् ते मे मम तव त्वम् अहम् वयम् यूयम् माम् त्वाम् नः वः तम् ताम् तान् तेन तस्य तस्मै तस्मात् तस्मिन् तेषाम् तासाम् एतत् एषः एषा एतम् एतानि एते यः या यत् यम् यान् येन यस्य यस्मिन् के कः का किम् कम् कान् केन कस्य कस्मिन् सर्वः सर्वे सर्वम् सर्वाणि सर्वान् सर्वेषाम् सर्वत्र किल हि खलु ननु अपिच तथैव यदि चेत् अन्यत् अन्यः सदा सह अपि अहो हा धिक् वत् भोः पुनः पुनः अथवा किन्तु परन्तु तावत् यावत् एकदा अद्य श्वः ह उत स्म मा नु नो किंचित् किञ्चित् कश्चित् कश्चन कञ्चित् कथम् कुत्र कदा कियत् इतः अतः ततः अत्रैव तत्रैव इत्थम् तद्वत् यद्वत्""".split())
db=pickle.load(open('work/hv_db.pkl','rb'))
out,parva,a0,a1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
cap=int(sys.argv[5]) if len(sys.argv)>5 else 30000
wb=openpyxl.load_workbook('Harivamsha_padavibhaga.xlsx',read_only=True); ws=wb['ಶ್ಲೋಕವಾರು']
units=[];n=0
for i,r in enumerate(ws.iter_rows(values_only=True)):
    if i==0 or r[1]!=parva or not(a0<=r[2]<=a1): continue
    words=[w for w in r[5].replace('।',' ').replace('॥',' ').split()]
    cands=[];seen=set()
    for w in words:
        if w in STOP or w in seen or w not in db: continue
        seen.add(w)
        g=collections.OrderedDict()
        for src,ref,artha,kq,k,vak,typ in db[w]:
            key=(artha,typ,kq or '')
            g.setdefault(key,{'artha':artha,'typ':typ,'kosha_quote':kq or '','kosha':k or '','vakya':vak,'refs':[]})
            if len(g[key]['refs'])<4: g[key]['refs'].append(src+' '+str(ref))
        for v in list(g.values())[:25]:
            n+=1; v['id']=n; v['word']=w; cands.append(v)
    if cands: units.append({'sloka':r[0],'mula':r[4],'pada':r[5],'cands':cands})
parts=[];cur=[];sz=0
for u in units:
    s=len(json.dumps(u,ensure_ascii=False))
    if cur and sz+s>cap: parts.append(cur);cur=[];sz=0
    cur.append(u);sz+=s
if cur: parts.append(cur)
for i,p in enumerate(parts,1):
    json.dump(p,open(f'{out}/part{i}.json','w',encoding='utf-8'),ensure_ascii=False)
print('shlokas with cands',len(units),'cands',n,'parts',len(parts))
