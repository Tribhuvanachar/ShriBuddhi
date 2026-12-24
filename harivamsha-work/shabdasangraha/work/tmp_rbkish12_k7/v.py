from lib import *
n=0
for l in open(OUT,encoding='utf-8'):
    r=json.loads(l);n+=1
    assert list(r)==["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
    us=[u for u in D if u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka']]
    assert any(r['vakya'] in u['tika'] for u in us) and '\n' not in r['vakya']
print(len(D),n,'ok')
