import json
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part8.jsonl'
m={'वामनत्वं वामनरूपत्वम्':'वामनत्वं वामनरूपत्वं','तपोमूर्तिं ज्ञानस्वरूपम्':'तपोमूर्तिं ज्ञानस्वरूपं','अनादिः उत्पत्तिरहितः':'त्वमनादिः उत्पत्तिरहितः','उपास्महे प्रतीक्षामहे':'स्वयमुपास्महे प्रतीक्षामहे'}
L=[json.loads(l) for l in open(p,encoding='utf-8')]
for r in L: r['vakya']=m.get(r['vakya'],r['vakya'])
open(p,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in L))
