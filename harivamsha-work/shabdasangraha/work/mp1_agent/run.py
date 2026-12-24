import json
rows=[
(1,4,"vyakarana","कालः","नित्यार्थे द्वित्वम्","कालः काल इति नित्यार्थे द्वित्वम्"),
(1,18,"artha","अनुमान्य","अनुमतिप्रदं कृत्वा","अनुमान्याऽनुमतिप्रदं कृत्वा"),
(1,21,"artha","नैष्ठिकीम्","पार्यतिकीम्","नैष्ठिकीं पार्यतिकीम्"),
(1,39,"artha","अर्थः","प्रयोजनम्","अर्थः प्रयोजनम्"),
(2,1,"artha","योगयुक्ताः","समाहितमनसः","योगयुक्ताः समाहितमनसः"),
(2,3,"artha","भ्रष्टयोगा","ध्यानात् स्खलितमानसा","भ्रष्टयोगा ध्यानात् स्खलितमानसा"),
(3,10,"artha","धिष्ण्यम्","स्थानम्","धिष्ण्यं स्थानं"),
(3,18,"artha","अभिजातः","अतिकुलीनः","अभिजातोऽतिकुलीनोऽसि"),
(3,26,"artha","निकाय्यस्थः","निवासस्थः","निकाय्यस्थो निवासस्थः"),
]
d=json.load(open('../mahaprasthanika/part1.json',encoding='utf8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
out=[];drop=0
for a,s,t,sh,ar,v in rows:
    if v in T[(a,s)]:
        out.append(dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote="",kosha="",vakya=v))
    else: drop+=1;print("FAIL",a,s)
open('../out/mahaprasthanika_part1.jsonl','w',encoding='utf8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
print(len(out),drop)
