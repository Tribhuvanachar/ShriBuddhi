import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part7.json',encoding='utf-8'))
A='artha';K='kosha';V='vyakarana';N='nirukti'
R=[]
def r(i,t,s,a,v=None,kq='',k=''):
    R.append((i,t,s,a,kq,k,v if v else s+' '+a))

r(133,A,'सरुद्ध्य','कृत्वा','भ्रुकुटीं सरुद्ध्य कृत्व')
r(144,A,'आयम्य','आकृष्य','धनुरायम्य आकृष्य')
r(169,N,'परासुना','परा गताः असवः प्राणाः यस्य तेन','परा गताः असवः प्राणाः यस्य तेन परासुने')
bad=0
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part7.jsonl','a',encoding='utf-8') as f:
  for i,t,s,a,kq,k,v in R:
    u=d[i]
    import re
    if v not in u['tika']:
        v2=re.sub('म् ','ं ',v)
        if v2 in u['tika']: v=v2
    if v not in u['tika'] or '\n' in v:
        print('BAD',i,v);bad+=1;continue
    f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
print(len(R),bad)
