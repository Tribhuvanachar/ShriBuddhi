import re,json,glob,os,collections
D='C:/GitHub/Vyakhyana/HARIVAMSHA/KOSHA_ULLEKHA/'
d=json.load(open('parsed1.json',encoding='utf8')); c={int(k):v for k,v in d['cites'].items()}
F=json.load(open('final3.json',encoding='utf8'))
# links
t=open('C:/Users/Pradeep/AppData/Local/Temp/claude/s/367189710694/scratchpad/bib_backup_before_nonhv.md',encoding='utf8').read()
link={};book=None
for blk in re.split(r'(?m)^(?=## |\*\*\d+\.\*\* )',t):
    m=re.search(r'archive\.org/details/([^)\s\]/?]+)',blk)
    if blk.startswith('## '): book=m.group(1) if m else None; continue
    m=re.match(r'\*\*(\d+)\.\*\*',blk)
    if m:
        pg=re.search(r'/page/n(\d+)/',blk)
        link[int(m.group(1))]=(f'https://archive.org/details/{book}/page/n{pg.group(1)}/mode/1up' if pg and book else (f'https://archive.org/details/{book}' if book else ''))
oldp={}
for f in sorted(glob.glob('out[0-9]*.json')):
    for e in json.load(open(f,encoding='utf8')): oldp[e['id']]=e['para']
newp={}
for f in sorted(glob.glob('outc*.json')):
    for e in json.load(open(f,encoding='utf8')): newp[e['id']]=e['para']
paras={}
for g in F:
    if g['id'] in newp: paras[g['id']]=newp[g['id']]
    elif len(g['old_ids'])==1 and g['old_ids'][0] in oldp: paras[g['id']]=oldp[g['old_ids'][0]]
def srcnote(o):
    return 'ಪುಟಚಿತ್ರದಿಂದ ತಿದ್ದಿದ ಪಾಠ' if o['src']=='img' else ('ನಮ್ಮ ಪಠ್ಯದ ಆಧಾರದಿಂದ ತಿದ್ದಿದ ಪಾಠ' if o['src']=='txt' else 'ಪಾಠ')
def ocline(o,k=None):
    r=o['rep']; x=c[r]; b=o['books'][0]
    extra=f' (+{len(o["books"])-1} ಇತರ ಆವೃತ್ತಿ)' if len(o['books'])>1 else ''
    return f'- {x["page"]} — {b}{extra} — [ಮೂಲ ಪುಟ]({link.get(r,"")}) — {srcnote(o)}: {o["reading"]}'
cert=[g for g in F if any(o['certain'] for o in g['occs'])]
out=[]
n_occ=sum(1 for g in cert for o in g['occs'] if o['certain'])
miss=[g['id'] for g in cert if g['id'] not in paras]
out.append(f'''# ಹರಿವಂಶ ಶ್ಲೋಕಗಳ ಉಲ್ಲೇಖ — ನಿಶ್ಚಿತ ಉಲ್ಲೇಖಗಳ ಪ್ರಬಂಧ ರೂಪ

ಪ್ರತಿ ಶ್ಲೋಕಕ್ಕೆ ಒಂದು ಪ್ಯಾರಾ: ಆ ಶ್ಲೋಕವನ್ನು ಯಾವ ಯಾವ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ ಎಂದು ಹೇಳಿ, ಅದರ ಕೆಳಗೆ ಆ ಗ್ರಂಥದಲ್ಲಿ ಬಂದ ಶುದ್ಧ ಪಾಠವನ್ನು ಕೊಟ್ಟಿದೆ.

- ಇಲ್ಲಿ ಅಕ್ಷರಶಃ ಓದಲಾಗಿರುವ (ಯಾವ ಪದವೂ [?] ಉಳಿಯದ) ಉಲ್ಲೇಖಗಳು ಮಾತ್ರ ಇವೆ. [?] ಉಳಿದ ಉಲ್ಲೇಖಗಳು ಬೇರೆ ಕಡತದಲ್ಲಿವೆ.
- ಒಂದೇ ಗ್ರಂಥದ ಬೇರೆ ಬೇರೆ ಆವೃತ್ತಿಗಳಲ್ಲಿ ಬರುವ ಒಂದೇ ಉಲ್ಲೇಖವನ್ನು ಒಮ್ಮೆ ಮಾತ್ರ ಎಣಿಸಿದೆ. ಒಂದೇ ಗ್ರಂಥದಲ್ಲಿ ಬೇರೆ ಬೇರೆ ಸ್ಥಳಗಳಲ್ಲಿ ಬಂದರೆ ಬೇರೆ ಉಲ್ಲೇಖ.
- ಒಟ್ಟು {len(cert)} ಶ್ಲೋಕ/ಗುಂಪುಗಳು, {n_occ} ವಿಭಿನ್ನ ಉಲ್ಲೇಖಗಳು.
- ಪಾಠದ ವಿಧ: «ಪುಟಚಿತ್ರದಿಂದ ತಿದ್ದಿದ ಪಾಠ» = ಪುಟದ ಚಿತ್ರ ನೋಡಿ ಸರಿಪಡಿಸಿದ್ದು; «ನಮ್ಮ ಪಠ್ಯದ ಆಧಾರದಿಂದ ತಿದ್ದಿದ ಪಾಠ» = ಪುಟಚಿತ್ರವಿಲ್ಲದೆ ನಮ್ಮ ಹರಿವಂಶ ಪಠ್ಯದೊಂದಿಗೆ ಹೋಲಿಸಿ ಸರಿಪಡಿಸಿದ್ದು; «ಪಾಠ» = ಯಾವ ಪದವೂ ಅನಿಶ್ಚಿತವೆಂದು ಗುರುತಿಸಿರಲಿಲ್ಲ (ಪುಟಚಿತ್ರದೊಂದಿಗೆ ಹೋಲಿಸಿಲ್ಲ).
- ಗುಂಪುಗಳ ಕ್ರಮ: ನಮ್ಮ ಪಠ್ಯದ ಕ್ರಮ (ಅಧ್ಯಾಯ-ಶ್ಲೋಕ), ನಂತರ ಪರಿಶಿಷ್ಟ, ಕೊನೆಗೆ ಸ್ಥಳ ತಿಳಿಯದವು.
''')
for g in cert:
    oc=[o for o in g['occs'] if o['certain']]
    out.append(f'## {g["loc"] or "ಸ್ಥಳ ತಿಳಿಯಲಿಲ್ಲ"}\n')
    out.append(paras.get(g['id'],f'[ಪ್ಯಾರಾ ಇನ್ನೂ ಬರೆದಿಲ್ಲ] «{g["snip"]}»')+'\n')
    out.append('ಶುದ್ಧ ಪಾಠಗಳು:')
    for o in oc: out.append(ocline(o))
    out.append('')
open(D+'harivamsha_ullekha_nishchita_prabandha.md','w',encoding='utf8').write('\n'.join(out))
# uncertain file
unc=[(g,o) for g in F for o in g['occs'] if not o['certain']]
u=[f'''# ಹರಿವಂಶ ಶ್ಲೋಕ ಉಲ್ಲೇಖಗಳು — ಇನ್ನೂ ಅನಿಶ್ಚಿತವಾಗಿ ಉಳಿದವು ([?] ಇರುವವು)

ಪುಟಚಿತ್ರ ಅಥವಾ ನಮ್ಮ ಪಠ್ಯದೊಂದಿಗೆ ಹೋಲಿಸಿದ ಮೇಲೂ ಕೆಲವು ಪದ ಓದಲಾಗದೆ [?] ಉಳಿದ ಉಲ್ಲೇಖಗಳು ಇವು. ಒಟ್ಟು {len(unc)} ವಿಭಿನ್ನ ಉಲ್ಲೇಖಗಳು (ಒಂದೇ ಗ್ರಂಥದ ಬೇರೆ ಆವೃತ್ತಿಗಳನ್ನು ಒಂದಾಗಿ ಎಣಿಸಿದೆ). ಹೆಚ್ಚಿನ ಪರಿಶೀಲನೆ ಬೇಕು.
''']
for g,o in unc:
    x=c[o['rep']]
    u.append(f'## {g["loc"] or "ಸ್ಥಳ ತಿಳಿಯಲಿಲ್ಲ"} — «{g["snip"][:120]}»')
    u.append(ocline(o)); u.append(f'  - ಹಿಂದಿನ ವಾಕ್ಯ: {x["pre"][-200:]}'); u.append(f'  - ಮುಂದಿನ ವಾಕ್ಯ: {x["post"][:120]}'); u.append('')
open(D+'harivamsha_ullekha_anishchita_prthak.md','w',encoding='utf8').write('\n'.join(u))
print('paras',len(paras),'missing',len(miss),'cert groups',len(cert),'occ',n_occ,'unc',len(unc))
