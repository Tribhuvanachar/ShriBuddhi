import sys,json; sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_bhpr9_k7')
from lib import run,D,OUT
run('''
#20
a|अमर्त्यस्य|देवस्य|अमर्त्यस्य देवस्यापि
#22
a|युक्तं|उचितम्|युक्तं उचितमित्यन्वयः
#26
n|स्वभावः|स्वां स्वरूपभूतां भां प्रकाशं वाति गच्छति न परप्रकाशमिति|स्वां स्वरूपभूतां भां|मिति स्वभावः
a|प्रत्यचष्ट|अपरोक्षदर्शनेन तस्य निजरूपमद्राक्षीत्|प्रत्यचष्ट दृष्टवान् ।|मद्राक्षीदित्यर्थः
#63
a|तृप्येत्|अलंबुद्धिं प्राप्नुयात्|तृप्येत् अलंबुद्धिं प्राप्नुया
#65
a|अनन्तस्य|अपरिच्छिन्नस्य|देशतश्चानन्तस्यापरिच्छिन्नस्य
#70
s|अर्हणाम्भः|श्रीपादावनेजनोदकम्|अर्हणाम्भः अर्ध्यजलं|मिति यावत्
#75
a|अविक्रियं|निश्चेष्टं निवातस्थदीपोपमम्|अत एवाविक्रियं निश्चेष्टं निवातस्थदीपोपमम्
a|अविक्रियं|विरुद्धक्रियारहितं|अत एवाविक्रियं निश्चेष्टं|रहितं वा
#76
a|अयाचत|प्रार्थितवान्|उदकमयाचत प्रार्थितवानित्यन्वयः
#83
a|भोक्तुं|नाशयितुं|भोक्तुं नाशयितुं
''','a')
# order rows by unit and verify
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
idx={(u['adhyaya'],u['shloka']):(i,u['tika']) for i,u in enumerate(D)}
def key(r):
    i,t=idx[(r['adhyaya'],r['shloka'])]; return (i,t.find(r['vakya']))
rows.sort(key=key)
with open(OUT,'w',encoding='utf-8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
fail=[r for r in rows if r['vakya'] not in idx[(r['adhyaya'],r['shloka'])][1] or not r['vakya']]
dup=len(rows)-len({(r['adhyaya'],r['shloka'],r['type'],r['shabda'],r['artha']) for r in rows})
longv=[(r['shabda'],len(r['vakya'])) for r in rows if len(r['vakya'])>260]
print(len(rows),'rows; fail',len(fail),'dup',dup,'units with rows',len({(r['adhyaya'],r['shloka']) for r in rows}),'of',len(D)); print(longv)
