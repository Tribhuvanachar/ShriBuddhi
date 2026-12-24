# split Padaratnavali (one skandha) into units per shloka-number for word-collection agents
import json,re,collections,sys
sk=int(sys.argv[1]); name=sys.argv[2]
B='C:/GitHub/ShriBuddhi/data/darshana/vedanta/dvaita/DvaitaVedantaIn/purana_prasthana/bhagavata_tatparya_nirnaya/tika_%s/data.json'%(sys.argv[3] if len(sys.argv)>3 else 'padaratnavali')

M=json.load(open(f'C:/GitHub/ShriBuddhi/data/purana/maha_purana/bhagavata_purana_madhva/skandha_{sk:02d}/data.json',encoding='utf-8'))['items']
mula={(int(x['id'].split('_')[1]),s['number']):s['sanskrit_text'] for x in M for s in x['shlokas']}
items=[x for x in json.load(open(B,encoding='utf-8'))['items'] if x['reference'].split(' > ')[2]==name]
ORD=['प्रथमोऽध्यायः','द्वितीयोऽध्यायः','तृतीयोऽध्यायः','चतुर्थोऽध्यायः','पञ्चमोऽध्यायः','षष्ठोऽध्यायः','सप्तमोऽध्यायः','अष्टमोऽध्यायः','नवमोऽध्यायः','दशमोऽध्यायः','एकादशोऽध्यायः','द्वादशोऽध्यायः','त्रयोदशोऽध्यायः','चतुर्दशोऽध्यायः','पञ्चदशोऽध्यायः','षोडशोऽध्यायः','सप्तदशोऽध्यायः','अष्टादशोऽध्यायः','एकोनविंशोऽध्यायः','विंशोऽध्यायः','एकविंशोऽध्यायः','द्वाविंशोऽध्यायः','त्रयोविंशोऽध्यायः','चतुर्विंशोऽध्यायः','पञ्चविंशोऽध्यायः','षड्विंशोऽध्यायः','सप्तविंशोऽध्यायः','अष्टाविंशोऽध्यायः','एकोनत्रिंशोऽध्यायः','त्रिंशोऽध्यायः','एकत्रिंशोऽध्यायः','द्वात्रिंशोऽध्यायः','त्रयस्त्रिंशोऽध्यायः','चतुस्त्रिंशोऽध्यायः','पञ्चत्रिंशोऽध्यायः']
dg=str.maketrans('०१२३४५६७८९','0123456789'); units=[]
for a,it in enumerate(items,1):
    a=ORD.index(it['section'])+1 if it.get('section') in ORD else a
    t=it['sanskrit_text']; last=0
    for m in re.finditer(r'(?:।।|॥)\s*([०-९]+(?:\s*[,\-–]\s*[०-९]+)*)\s*(?:।।|॥)',t):
        body=t[last:m.start()].replace('पदरत्नावली','').replace('भागवतप्रकाशिका','').replace('प्रकाशिका','').strip(); last=m.end()
        nums=[int(n.translate(dg)) for n in re.findall(r'[०-९]+',m.group(1))]
        if body: units.append({'adhyaya':a,'shloka':nums[0],'shlokas':m.group(1),'mula':' '.join(mula.get((a,n),'') for n in nums),'tika':body})
    tail=t[last:].strip()
    if len(tail)>40: units.append({'adhyaya':a,'shloka':0,'shlokas':'अन्त्य','mula':'','tika':tail})
parts=[];cur=[];sz=0
for u in units:
    s=len(u['tika'])+len(u['mula'])
    if cur and sz+s>36000: parts.append(cur);cur=[];sz=0
    cur.append(u);sz+=s
parts.append(cur)
for i,p in enumerate(parts,1):
    json.dump(p,open(f'work/bh_pr/in/{(sys.argv[3]+"_") if len(sys.argv)>3 else ""}sk{sk:02d}_part{i}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('adhyayas',len(items),'mula adhyayas',len(M),'units',len(units),'parts',len(parts),'chars',sum(len(u['tika']) for u in units))
print('adh units',collections.Counter(u['adhyaya'] for u in units))
