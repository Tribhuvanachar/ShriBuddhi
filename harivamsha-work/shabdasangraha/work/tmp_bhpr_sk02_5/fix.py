import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('../bh_pr/in/sk02_part5.json',encoding='utf-8'))
p='../bh_pr/out/sk02_part5.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
for x in rows:
    if x['shabda']=='अजः' and x['shloka']==49: x['vakya']='स्वतोऽजः जननविधुरोऽपि'
    if x['shabda']=='उपामन्त्रितः': x['vakya']='कथायामित्युपामन्त्रितः सत्कृत्य व्याख्यातुं व्यापारितोऽत एव'
    u=next(u for u in d if str(u['adhyaya'])==str(x['adhyaya']) and str(u['shloka'])==str(x['shloka']))
    x['adhyaya'],x['shloka']=u['adhyaya'],u['shloka']
open(p,'w',encoding='utf-8',newline='\n').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
print(repr(d[0]['adhyaya']),repr(d[0]['shloka']))
