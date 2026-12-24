from lib import *
emit([
(91,A,'दक्षिणानाम्','अनङ्गतन्त्रे कुशलानाम्','','','दक्षिणानाम् अनङ्गतन्त्रे कुशलानां'),
(108,A,'गुणदोषकृतम्','ज्ञानाज्ञानाभ्यां कृतम्','','','गुणदोषकृतं ज्ञानाज्ञानाभ्यां कृतं'),
(116,A,'कृत्यम्','कर्तुं योग्यम्','','','कृत्यं कर्तुं योग्यं'),
(120,A,'अङ्गदप्रतिरूपाणाम्','अङ्गदतुल्यानाम्','','','अङ्गदप्रतिरूपाणाम् अङ्गदतुल्यानां'),
(126,A,'गन्तुम्','ज्ञातुम्','','','गन्तुं दोषसहितं ज्ञातुं'),
(127,A,'भ्रातृयुक्तम्','भ्रातृत्वप्रयुक्तम्','','','भातृयुक्तं भ्रातृत्वप्रयुक्तं'),
(131,A,'अबालिशम्','बालबुद्धिरहितम्','','','बालमप्यबालिशं बालबुद्धिरहितम्'),
(148,A,'दशनैः','दन्तैः','','','दशनैः दन्तैरुपलक्षितः'),
])
# final: stable re-sort by unit order (unit index), verify
import collections
idx={}
for i,u in enumerate(D): idx.setdefault((u['adhyaya'],u['shloka']),[]).append(i)
rows=[json.loads(l) for l in open(OUT,encoding='utf8')]
keys={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
def ui(r):
    c=idx[(r['adhyaya'],r['shloka'])]
    for i in c:
        if r['vakya'] in D[i]['tika']: return i
    return -1
fail=0
for r in rows:
    if set(r)!=keys or ui(r)<0 or '\n' in r['vakya']: fail+=1
print('rows',len(rows),'units',len(D),'fail',fail,'dupkeys',[k for k,v in idx.items() if len(v)>1])
rows=sorted(rows,key=ui)
with open(OUT,'w',encoding='utf8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
