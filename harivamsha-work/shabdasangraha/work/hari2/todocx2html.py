import docx,html
from docx.shared import Pt
d=docx.Document('C:/GitHub/Vyakhyana_shabdasangraha/Harivamsha_Bhavishya_1-2_purvavyakhyata_bhavadipa_TEMP.docx')
o=['<html><head><meta charset="utf-8"><style>body{font-family:"Noto Serif Devanagari","Nirmala UI",Mangal;font-size:12pt;margin:2cm}p{margin:0}</style></head><body>']
for p in d.paragraphs:
    ind=(p.paragraph_format.left_indent.cm if p.paragraph_format.left_indent else 0)
    fi=(p.paragraph_format.first_line_indent.cm if p.paragraph_format.first_line_indent else 0)
    sa=(p.paragraph_format.space_after.pt if p.paragraph_format.space_after is not None else 4)
    h=f'<p style="margin-left:{ind}cm;text-indent:{fi}cm;margin-bottom:{sa}pt">'
    for r in p.runs:
        st=''
        if r.font.size: st+=f'font-size:{r.font.size.pt}pt;'
        if r.font.color and r.font.color.rgb: st+=f'color:#{r.font.color.rgb};'
        t=html.escape(r.text)
        if r.bold:t=f'<b>{t}</b>'
        if r.italic:t=f'<i>{t}</i>'
        h+=f'<span style="{st}">{t}</span>'
    o.append(h+'&nbsp;</p>' if not p.runs else h+'</p>')
o.append('</body></html>')
open('preview.html','w',encoding='utf8').write('\n'.join(o))
