import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
d = json.load(open(r'C:\GitHub\ShriBuddhi\data\darshana\vedanta\dvaita\DvaitaVedantaIn\purana_prasthana\bhagavata_tatparya_nirnaya\tika_padaratnavali\data.json', encoding='utf8'))
T = d['items'][0]['sanskrit_text']
def span(a, b):
    i = T.find(a)
    if i < 0: raise SystemExit('start not found: ' + a)
    j = T.find(b, i)
    if j < 0: raise SystemExit('end not found: ' + b)
    return T[i:j + len(b)]
REF = '1.1.2'; C = 'पदरत्नावली'
SAM = [
 ('प्रोज्झितकैतवः','कितवस्य भावः कैतवं, प्रकर्षेण उज्झितं त्यक्तं कैतवं येन सः','',span('प्रोज्झितकैतवः ।।','येन सः तथोक्तः ।')),
 ('निर्मत्सराणाम्','निर्गतं मात्सर्यं येषां ते तथोक्ताः तेषाम्','',span('निर्गतं मात्सर्यं','तथोक्ताः तेषाम् ।')),
 ('शिवदम्','परमानन्दं ददातीति','',span('शिवदमिति ।।','ददातीति ।')),
 ('तापत्रयोन्मूलनम्','आध्यात्मिकादिसकलदुःखनिवर्तकञ्च','',span('तापत्रयो','निवर्तकञ्च ।')),
 ('महामुनिकृते','महामुनिर्व्यासः साक्षान्नारायणः … तेन कृते प्रणीते',"‘वेत्ता वेद्यस्य सर्वस्य मुनिः सद्भिरुदाहृत’ इत्यभिधानात्",span('‘वेत्ता वेद्यस्य','तेन कृते प्रणीते ।')),
 ('तत्क्षणात्','कालव्यवधानमन्तरेण','',span('तत्क्षणात् कालव्यवधान','मन्तरेण ।')),
]
SH = [
 ('धर्मः','ध्रियते अनेन अधः पतन् पुरुष इति','','ನಿರ್ವಚನ',span('ध्रियते अनेन','इति धर्मः ।')),
 ('परमः','परः परमात्मा मीयतेऽनेन',"‘परोऽरिपरमात्मनो’रित्यभिधानात्",'ಕೋಶಸಹಿತ',span('परः परमात्मा मीयते','रित्यभिधानात् ।')),
 ('परमः','परः शत्रुः ससारः मीयते प्रमीयते प्रलीयते',"‘मीङ् हिंसायाम्’ । ‘प्रमया हिंसा च संज्ञपनमि’त्यभिधानम्",'ವ್ಯಾಕರಣ, ಕೋಶಸಹಿತ',span('परः शत्रुः ससारः','संज्ञपनमि’त्यभिधानम् ।')),
 ('सताम्','प्रशस्तकर्मणां पुरुषाणाम्','','ಅರ್ಥ',span('सतां प्रशस्तकर्मणां','पुरुषाणाम् ।')),
 ('सताम्',"‘कृद्योगे षष्ठी’ति षष्ठी",'','ವ್ಯಾಕರಣ',span('‘कृद्योगे षष्ठी’ति','सतामिति षष्ठी ।')),
 ('वेद्यम्','ज्ञेयम्','','ಅರ್ಥ',span('वेद्यं ज्ञेयम्','ज्ञेयम् ।')),
 ('वास्तवम्','नित्यनिरस्तदोषं गुणपूर्णम्','','ಅರ್ಥ',span('वास्तवं नित्यनिरस्त','गुणपूर्णम् ।')),
 ('वस्तु','अप्रतिहतनित्यं, अप्रतिहतनित्यत्वेन वसनशीलत्वात्','','ಅರ್ಥ, ನಿರ್ವಚನ',span('वस्तु अप्रतिहतनित्यं','वसनशीलत्वादित्यर्थः ।')),
 ('ईश्वरः','लक्ष्मीशादिचेतनगणद्वार उत्तमः तत्प्रवर्तनशीलो वा परमात्मा','','ಅರ್ಥ, ನಿರ್ವಚನ',span('ईश्वरः लक्ष्मीशादि','वा परमात्मा ।')),
 ('हृदि','हृदयकमले','','ಅರ್ಥ',span('हृदि हृदयकमले','हृदयकमले ।')),
 ('अवरुध्यते','भक्तिशृङ्खलया बद्धो दृश्यते','','ಅರ್ಥ',span('अवरुध्यते भक्तिशृङ्खलया','दृश्यत इत्यर्थः ।')),
 ('कृतिभिः','शिक्षितबुद्धिभिः','','ಅರ್ಥ',span('कृतिभिः शिक्षितबुद्धिभिः','शिक्षितबुद्धिभिः ।')),
 ('शुश्रूषुभिः','मनोवाक्कायकर्मभिः गुर्वादिपरमपुरुष-परिचरणादिकुशलैः साधनसामग््रयुपेतैः अधिकारिभिः','','ಅರ್ಥ',span('शुश्रूषुभिः मनोवाक्काय','अधिकारिभिः ।')),
]
M = 'ಉಳಿಸಿದೆ'
SPLIT = [('धर्मः',M),('प्रोज्झितकैतवः','ಸಮಸ್ತಪದ'),('अत्र','ತೆಗೆದದ್ದು: ಅವ್ಯಯ'),('परमः',M),('निर्मत्सराणाम्','ಸಮಸ್ತಪದ'),('सताम्',M),('वेद्यम्',M),('वास्तवम्',M),('अत्र','ತೆಗೆದದ್ದು: ಅವ್ಯಯ'),('वस्तु',M),('शिवदम्','ಸಮಸ್ತಪದ'),('तापत्रयोन्मूलनम्','ಸಮಸ್ತಪದ'),('श्रीमद्भागवते','ತೆಗೆದದ್ದು: ಹೆಸರು'),('महामुनिकृते','ಸಮಸ್ತಪದ'),('किम्','ತೆಗೆದದ್ದು: ಸರ್ವನಾಮ'),('वा','ತೆಗೆದದ್ದು: ಅವ್ಯಯ'),('परैः','ತೆಗೆದದ್ದು: ಸರ್ವನಾಮ'),('ईश्वरः',M),('सद्यः','ತೆಗೆದದ್ದು: ಅವ್ಯಯ'),('हृदि',M),('अवरुध्यते',M),('अत्र','ತೆಗೆದದ್ದು: ಅವ್ಯಯ'),('कृतिभिः',M),('शुश्रूषुभिः',M),('तत्क्षणात्','ಸಮಸ್ತಪದ')]
MULA = "धर्मः प्रोज्झितकैतवोऽत्र परमो निर्मत्सराणां सतां वेद्यं वास्तवमत्र वस्तु शिवदं तापत्रयोन्मूलनम्।\nश्रीमद्भागवते महामुनिकृते किं वा परैरीश्वरः सद्यो हृद्यवरुध्यतेऽत्र कृतिभिः शुश्रूषुभिस्तत्क्षणात्॥"
S1 = ('ಸಂಧಿವಿಭಾಗ', ['ಕ್ರಮ','ಪದ','ಏನು ಮಾಡಿದೆ','ಸ್ಥಳ'], [[i+1,w,k,REF] for i,(w,k) in enumerate(SPLIT)])
S2 = ('ಸಮಸ್ತಪದ ಕೋಶ', ['ಸಮಸ್ತಪದ','ವಿಗ್ರಹ / ಅರ್ಥ','ಕೋಶ ಉದ್ಧರಣೆ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ','ವ್ಯಾಖ್ಯಾನ','ಸ್ಥಳ'], [[a,b,c,v,C,REF] for a,b,c,v in SAM])
S3 = ('ಶಬ್ದ ಕೋಶ', ['ಶಬ್ದ','ಅರ್ಥ','ಕೋಶ / ಆಧಾರ','ಬಗೆ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ','ವ್ಯಾಖ್ಯಾನ','ಸ್ಥಳ'], [[a,b,c,k,v,C,REF] for a,b,c,k,v in SH])
wb = Workbook(); wb.remove(wb.active)
for title, head, rows in (S1, S2, S3):
    ws = wb.create_sheet(title); ws.append(head)
    for c in ws[1]: c.font = Font(bold=True); c.fill = PatternFill('solid', fgColor='DDDDDD')
    for r in rows: ws.append(r)
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
    for i in range(len(head)): ws.column_dimensions[chr(65+i)].width = 28
    ws.freeze_panes = 'A2'
wb.save('Bhagavata_1-1-2_madari.xlsx')
doc = Document(); s = doc.sections[0]; s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = Cm(29.7), Cm(21)
s.left_margin = s.right_margin = Cm(1.5)
def run(p, t, size=10, b=False):
    x = p.add_run(t); f = x._element.get_or_add_rPr().get_or_add_rFonts()
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): f.set(qn(a), 'Adishila')
    x.font.size = Pt(size); x.font.bold = b
run(doc.add_paragraph(), 'ಭಾಗವತ 1.1.2 — ಸಂಧಿವಿಭಾಗ ಮತ್ತು ಪದರತ್ನಾವಲಿಯಿಂದ ಶಬ್ದಸಂಗ್ರಹ (ಮಾದರಿ)', 15, True)
run(doc.add_paragraph(), MULA, 12)
for title, head, rows in (S2, S3, S1):
    run(doc.add_paragraph(), f'{title} ({len(rows)})', 13, True)
    drop = {'ವ್ಯಾಖ್ಯಾನ', 'ಸ್ಥಳ'} if title != 'ಸಂಧಿವಿಭಾಗ' else {'ಸ್ಥಳ'}
    keep = [i for i, h in enumerate(head) if h not in drop]
    t = doc.add_table(rows=1, cols=len(keep)); t.style = 'Table Grid'
    for j, i in enumerate(keep): run(t.rows[0].cells[j].paragraphs[0], head[i], 10, True)
    for r in rows:
        cs = t.add_row().cells
        for j, i in enumerate(keep): run(cs[j].paragraphs[0], str(r[i]), 9)
doc.save('Bhagavata_1-1-2_madari.docx')
print('ok', len(SAM), len(SH), len(SPLIT))
