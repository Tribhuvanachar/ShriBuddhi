from lib import *
import json
rows=[l for l in open(OUT,encoding='utf-8')]
keep=[l for l in rows if json.loads(l)['shabda']!='अवाच्यवचनजातम्']
print(len(rows)-len(keep))
open(OUT,'w',encoding='utf-8').write(''.join(keep))
A='artha'
add([
(9,'16,17',A,'संभ्रमः','क्षोभः','','','स्नेहादागतसंभ्रम आगतक्षोभो जातः'),
(9,'19',A,'अवगतः','ज्ञातवान्','','','हतमवगतो ज्ञातवान्'),
(10,'21',A,'स्तनतः','शब्दं कुर्वतः','','','स्तनतः शब्दं कुर्वतस्तस्यास्यात्'),
])
# full verify
n=0;bad=0;seen=set()
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r.keys())!=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'] or '\n' in r['vakya'] or r['vakya'] not in U[(r['adhyaya'],r['shloka'])] or not isinstance(r['adhyaya'],int) or not isinstance(r['shloka'],str): bad+=1;print(r)
print(len(D),n,bad)
