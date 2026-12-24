import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part7.json',encoding='utf-8'))
A='artha';K='kosha';V='vyakarana';N='nirukti'
R=[]
def r(i,t,s,a,v=None,kq='',k=''):
    R.append((i,t,s,a,kq,k,v if v else s+' '+a))

r(29,A,'प्रसादितः','निवर्तितः','प्रसादितः निवर्तित')
r(34,A,'संरब्धम्','सकोपम्','संरब्धं सकोपम')
r(37,A,'विक्रमः','पराभिभवनम्','विक्रमः पराभिभवनं')
r(50,A,'बलम्','सैन्यम्','बलं सैन्यं'); r(50,A,'हतभूयिष्ठम्','हतप्रवरराक्षसम्','हतभूयिष्ठं हतप्रवरराक्षसं')
r(51,A,'बलवत्','अत्यन्तम्','बलवदत्यन्तं')
r(55,A,'अनाकाशम्','अनवकाशम्','अनाकाशम् अनवकाशं')
r(63,A,'लाघवम्','शैघ्य्रम्','लाघवं शैघ्य्रं')
r(69,A,'गम्भीरनिर्ह्रादम्','गम्भीरध्वनिकम्','गम्भीरनिर्ह्रादं गम्भीरध्वनिकं')
r(77,A,'चन्द्रार्धवक्त्रैः','अर्धचन्द्राकारमुखैः','चन्द्रार्धवक्त्रैः अर्धचन्द्राकारमुखैर')
r(87,A,'नृशंसः','घातुकः','नृशंसो घातुकः')
r(93,A,'पापानाम्','अत्युत्कटानाम्','पापानाम् अत्युत्कटानाम')
r(94,A,'आसादितः','प्राप्तः','आसादितः प्राप्तो')
r(103,A,'निरर्थकम्','निष्प्रयोजनम्','निरर्थकं निष्प्रयोजनं')
r(107,A,'पर्याप्तः','समर्थः','पर्याप्तः समर्थ')
r(110,A,'परमाङ्गदः','गदाप्रहारसामर्थ्यबिरुदयुक्तः','परमाङ्गदः गदाप्रहारसामर्थ्यबिरुदयुक्त')
r(117,A,'संरब्धम्','भ्रान्तम्','संरब्धं भ्रान्तम')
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
