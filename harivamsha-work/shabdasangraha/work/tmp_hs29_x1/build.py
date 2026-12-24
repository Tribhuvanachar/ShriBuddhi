import json
fix={8458:[("हंसा वरयिष्यति","हंसाः वरयिष्यति")],8467:[("प्रद्युम्नाद्या गमिष्यन्ति","प्रद्युम्नाद्याः गमिष्यन्ति")],
8474:[("धार्तराष्ट्रा जनेश्वर","धार्तराष्ट्राः जनेश्वर")],8487:[("व्रीडिता यान्ति","व्रीडिताः यान्ति")],
8494:[("सम्प्राप्ता न","सम्प्राप्ताः न")],8529:[("वारमुख्या नटीः","वारमुख्याः नटीः")],
8540:[("रामलक्ष्मणशत्रुघ्ना भरतः","रामलक्ष्मणशत्रुघ्नाः भरतः")],8543:[("ते रक्ता विस्मयम्","ते रक्ताः विस्मयम्")],
8548:[("नीता वज्रपुरम्","नीताः वज्रपुरम्")],8553:[("भैमा अपि बद्धनेपथ्या","भैमाः अपि बद्धनेपथ्याः")],
8563:[("वीरा ननृतुः","वीराः ननृतुः")],8699:[("सन्दिष्टा न","सन्दिष्टाः न")]}
rows={}
for f in ('c1','c2','c3'):
    for l in open(f+'.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1); i=int(i)
        for a,b in fix.get(i,[]):
            assert a in s,(i,a); s=s.replace(a,b)
        rows[i]=s
src=json.load(open('../hari_split/part29.json',encoding='utf8'))
import os
os.makedirs('../hari_split/out',exist_ok=True)
with open('../hari_split/out/part29.jsonl','w',encoding='utf8') as o:
    for x in src:
        o.write(json.dumps({"id":x['id'],"split":rows[x['id']]},ensure_ascii=False)+"\n")
print(len(src),len(rows))
