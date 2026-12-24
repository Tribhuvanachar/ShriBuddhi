import json
P='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(P+'ram_t_ara/part7.json',encoding='utf-8'))
R=[ # idx, type, shabda, artha, vakya
(0,'artha','उपवासश्रमालसैः','कृच्छ्रादिशास्त्रीयोपवासैर्जनितेन श्रमेणालसैः','उपवासश्रमालसैः कृच्छ्रादिशास्त्रीयोपवासैर्जनितेन श्रमेणालसैः'),
(6,'artha','संशितव्रताम्','तीक्ष्णव्रताम्','संशितव्रतां तीक्ष्णव्रताम्'),
(12,'artha','उपस्पृष्टम्','स्नातम्','उपस्पृष्टं स्नातम्'),
(15,'artha','अंशुमतः','सूर्यस्य','अंशुमतः सूर्यस्य'),
(16,'artha','त्वरे','त्वरामि','त्वरे त्वरामि'),
(18,'artha','पानीयवाहिनीम्','पानार्हातिमधुरसुशीतनिर्मलजलवाहिनीम्','पानीयवाहिनीं पानार्हातिमधुरसुशीतनिर्मलजलवाहिनीम्'),
(18,'artha','वाहिनीम्','धारिणीम्','वाहिनीमित्यस्य धारिणीमित्यर्थो वा'),
(19,'artha','श्लक्ष्णा','मृदुस्पर्शा','श्लक्ष्णा मृदुस्पर्शा'),
(20,'artha','कुवलयोद्घाटैः','कुवलयसमूहैः','कुवलयोद्घाटैः कुवलयसमूहैः'),
(20,'artha','कुथाः','गजास्तरणचित्रकम्बलः','कुथा गजास्तरणचित्रकम्बलः'),
(23,'artha','शुक्रदुमः','लोध्रः','शुक्रदुमो लोध्रः'),
(24,'artha','भण्डीरः','वटः','भण्डीरो वटः'),
(24,'artha','निचुलः','वञ्जुलः','निचुलो वञ्जुलः'),
(24,'artha','अतिमुक्तः','माधवीलता','अतिमुक्तो माधवीलता'),
(28,'nirukti','अनन्यचेतनः','नास्त्यन्यत्र सीतायाः चेतनं चित्तं यस्य सः','अनन्यचेतनो नास्त्यन्यत्र सीतायाः चेतनं चित्तं यस्य सः'),
(29,'artha','शुभदर्शम्','शुभदर्शनं काननं यस्यां ताम्','शुभदर्शं शुभदर्शनं काननं यस्यां तां'),
]
with open(P+'out/rtara_part7.jsonl','w',encoding='utf-8') as f:
    for i,t,s,a,v in R:
        u=d[i]
        f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote='',kosha='',vakya=v),ensure_ascii=False)+'\n')
# verify
tk={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
bad=0;n=0
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
for l in open(P+'out/rtara_part7.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if set(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in tk[(r['adhyaya'],r['shloka'])]: bad+=1;print('BAD',r)
print(len(d),n,bad)
