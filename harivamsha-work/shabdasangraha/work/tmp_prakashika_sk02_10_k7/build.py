import json,re,io
B='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
d=json.load(open(B+'in/prakashika_sk02_part10.json',encoding='utf-8'))
T={'a':'artha','s':'samasa','n':'nirukti','k':'kosha','v':'vyakarana'}
rows=[]; bad=[]
def pat(s): return r'[-\s]*'.join(re.escape(c) for c in s if c not in ' -\n')
def R(i,t,w,m,v,q='',ko=''):
    # v: whole sentence, or "start~end" anchors
    tk=d[i]['tika']; p=v.split('~')
    a=re.search(pat(p[0]),tk)
    b=re.compile(pat(p[-1])).search(tk,a.start()) if a else None
    if not (a and b): bad.append((i,w,v)); return
    rows.append(dict(adhyaya=d[i]['adhyaya'],shloka=d[i]['shloka'],type=T[t],shabda=w,artha=m,kosha_quote=q,kosha=ko,vakya=tk[a.start():b.end()]))
exec(open(B+'../tmp_prakashika_sk02_10_k7/rows.py',encoding='utf-8').read())
print('unmatched',bad)
with io.open(B+'out/prakashika_sk02_part10.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
