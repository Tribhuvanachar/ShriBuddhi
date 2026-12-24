import json,sys
S='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
inp=json.load(open(S+'mv007.json',encoding='utf-8'))
G={g['id']:g for g in inp}
def occ_in(gid,rid): return [o for o in G[gid]['occ'] if o['rid']==rid][0]
def O(gid,rid,status,reading=None,link=None,pp='',hv=True,note=''):
    o=occ_in(gid,rid)
    return {"rid":rid,"status":status,"reading":reading if reading is not None else o['reading'],"link":link or o['link'],"link_changed":bool(link and link!=o['link']),"printed_page":pp,"hv_named":hv,"note":note}
def head(gid,verse): return "ಈ ಶ್ಲೋಕ «"+verse+"» ("+G[gid]['loc']+") ವನ್ನು "
out=[]
# 36 filled from g36.json if present
try: g36=json.load(open(S+'mimg/007/g36.json',encoding='utf-8'))
except Exception: g36={"id":36,"para":"","occ":[O(36,2613,"unverified",hv=True,note="link has no page number; page not yet located")]}
out.append(g36)
out.append({"id":37,"para":G[37]['para'],"occ":[O(37,621,"ok",pp="739",hv=True,note="Footnote 2 on printed p. 739 (recorded printed page 744 is wrong); header: हरिवंशः-यदुवंशः । भारतमञ्जरी ।")]})
p38=head(38,"चित्रकस्याभवन्पुत्राः पृथुर्विपृथुरेव च । अश्वग्रीवोऽश्वबाहुश्च सुपार्श्वकगवेषणौ ॥")+"ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಶ್ರೀವಿಜಯಧ್ವಜತೀರ್ಥರ ಟೀಕೆಯೊಡನೆ ಮುದ್ರಿತವಾದ ಭಾಗವತ (ರಾಘವೇಂದ್ರ ಸಮಿತಿ, ಹೈದರಾಬಾದ್) – ನವಮಸ್ಕಂಧದ ಇಪ್ಪತ್ತೊಂದನೆಯ ಅಧ್ಯಾಯದಲ್ಲಿ (ಈ ಮುದ್ರಣದ ಅಧ್ಯಾಯಕ್ರಮ) “ಪೃಥುರ್ವಿಪೃಥುನಾಮಾದ್ಯಾ ಬಹವೋ ವೃಷ್ಣಿನಂದನಾಃ” ಎಂಬ ಮೂಲಶ್ಲೋಕದ ಪಾದಟಿಪ್ಪಣಿಯಲ್ಲಿ, ಚಿತ್ರಕನ ಪುತ್ರರ ಹೆಸರುಗಳನ್ನು ತೋರಿಸಲು ಈ ಶ್ಲೋಕವನ್ನೂ ಮುಂದಿನ “ಅರಿಷ್ಟನೇಮಿರಶ್ವಶ್ಚ ಸುಧರ್ಮಾ ಧರ್ಮಭೃತ್ ತಥಾ । ಸುಬಾಹುರ್ಬಹುಬಾಹುಶ್ಚ” ಎಂಬ ಭಾಗವನ್ನೂ ಕೊಟ್ಟು “ಇತಿ ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಲಾಗಿದೆ. ಇದು ಟೀಕೆಯ ಭಾಗವಲ್ಲ, ಪಾದಟಿಪ್ಪಣಿ."
out.append({"id":38,"para":p38,"occ":[O(38,1263,"ok",reading="चित्रकस्याभवन् पुत्राः पृथुर्विपृथुरेव च । अश्वग्रीवोऽश्वबाहुश्च सुपार्श्वकगवेषणौ । अरिष्टनेमिरश्वश्च सुधर्मा धर्मभृत् तथा । सुबाहुर्बहुबाहुश्च—इति हरिवंशे ।",pp="521",hv=True,note="Editorial footnote 2 (on mula 'पृथुर्विपृथुनामाद्या', v.18), not in Vijayadhvaja's tika itself. Header: नवमस्कन्धस्य एकविंशोऽध्यायः. The 'क' of सुपार्श्वक° is smudged in the print but readable.")]})
p39=head(39,"मनुष्यलोके कृत्स्नेऽपि रूपे नास्ति समो भुवि । यस्यासीत्पुरुषाग्र्यस्य कान्तिश्चन्द्रमसो यथा ॥")+"ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಶ್ರೀಮದ್ಭಾಗವತ ದಶಮಸ್ಕಂಧಕ್ಕೆ ಶ್ರೀಜೀವಗೋಸ್ವಾಮಿಗಳ ವೈಷ್ಣವತೋಷಿಣೀ ವ್ಯಾಖ್ಯಾನ (ಹಲವು ವ್ಯಾಖ್ಯಾನಗಳ ಸಹಿತ ಮುದ್ರಣ) – ಉತ್ತರಾರ್ಧದ 84ನೆಯ ಅಧ್ಯಾಯದ 47ನೆಯ ಶ್ಲೋಕದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ವಸುದೇವನನ್ನು ಚಂದ್ರನಿಗೆ ಹೋಲಿಸುವ ಸಂದರ್ಭದಲ್ಲಿ, “ಶ್ರೀಹರಿವಂಶೇ ತು ತಜ್ಜನ್ಮಪ್ರಸಂಗೇ ಯದಿದಂ ತಸ್ಯ ವರ್ಣನಮ್” ಎಂದು ವಸುದೇವನ ಜನ್ಮಪ್ರಸಂಗದ ಈ ಶ್ಲೋಕವನ್ನು ಉದ್ಧರಿಸಿ, “ಅತ್ರ ತು ತದಪಿ ನ ಸೋಢಮ್” ಎಂದು ಹೇಳಲಾಗಿದೆ. ಪಾಠ: “कृत्स्नेऽस्मिन् रूपेणाप्रतिमो भुवि”."
out.append({"id":39,"para":p39,"occ":[O(39,1475,"ok",pp="744",hv=True,note="In Jiva Gosvami's Vaishnavatoshini on Bhag. 10 (uttarardha) 84.47; the verse describes Vasudeva, not Krishna. On the same page Sanatana Gosvami's Brihad-vaishnavatoshini quotes the same verse with the same reading (with ref. हरि.-प.३४/२०).")]})
p40=head(40,"शूरः पूज्याय वृद्धाय कुन्तिभोजाय तां ददौ ।")+"ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: (1) ಶ್ರೀಮದ್ಭಾಗವತಂ (ಭಾಗ 7, ಶ್ರೀ ನಿತ್ಯಸ್ವರೂಪ ಬ್ರಹ್ಮಚಾರಿ ಸಂಪಾದಿತ) – ನವಮಸ್ಕಂಧದ 24ನೆಯ ಅಧ್ಯಾಯದ 31ನೆಯ ಶ್ಲೋಕಕ್ಕೆ ಶ್ರೀಶುಕದೇವರ ಸಿದ್ಧಾಂತಪ್ರದೀಪ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, “ಕುಂತೇಃ” ಎಂಬಲ್ಲಿ ಚತುರ್ಥಿಯ ಅರ್ಥದಲ್ಲಿ ಷಷ್ಠಿ ಬಂದಿದೆ, ಶೂರನು ತನ್ನ ಗೆಳೆಯನಾದ ಕುಂತಿಭೋಜನಿಗೆ ಪೃಥೆಯನ್ನು ಕೊಟ್ಟದ್ದರಿಂದ ಅವಳು “ಕುಂತೀ” ಎಂದು ಪ್ರಸಿದ್ಧಳಾದಳು ಎಂದು ವಿವರಿಸಿ, “ತಥೋಕ್ತಂ ಹರಿವಂಶೇ” ಎಂದು ಈ ಶ್ಲೋಕಾರ್ಧವನ್ನೂ ಮುಂದಿನ “ತಸ್ಮಾತ್ಕುಂತೀತಿ ವಿಖ್ಯಾತಾ…” ಎಂಬ ಅರ್ಧವನ್ನೂ ಉದ್ಧರಿಸಲಾಗಿದೆ. ಇಲ್ಲಿ ಮುಂದಿನ ಅರ್ಧದಲ್ಲಿ “कुन्तीभोजात्मजा” ಎಂದು ಮುದ್ರಿತವಾಗಿದೆ. (2) ಗೂಢಾರ್ಥದೀಪಿನೀ ವ್ಯಾಖ್ಯಾನ ಸಹಿತ ಶ್ರೀಮದ್ಭಾಗವತಂ (ಸಂಪುಟ 1) – ನವಮಸ್ಕಂಧದ 24ನೆಯ ಅಧ್ಯಾಯದ ಇದೇ ಪ್ರಸಂಗದಲ್ಲಿ, ಪೃಥೆಗೆ “ಕುಂತೀ” ಎಂಬ ಇನ್ನೊಂದು ಹೆಸರು ಬಂದಿತು ಎಂಬ ವ್ಯಾಖ್ಯಾನದ ಮಾತಿಗೆ ಪಾದಟಿಪ್ಪಣಿಯಲ್ಲಿ “ಯಥೋಕ್ತಂ ಹರಿವಂಶೇ” ಎಂದು ಇವೇ ಎರಡು ಅರ್ಧಗಳನ್ನು ಕೊಡಲಾಗಿದೆ; ಇಲ್ಲಿ “कुन्तिभोजात्मजा” ಎಂದೇ ಇದೆ. ಎರಡೂ ಕಡೆ ಪೃಥೆಗೆ “ಕುಂತೀ” ಎಂಬ ಹೆಸರು ಬಂದ ಕಾರಣಕ್ಕೆ ಈ ಶ್ಲೋಕವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಿದ್ದಾರೆ."
out.append({"id":40,"para":p40,"occ":[
 O(40,314,"fixed",reading="तथोक्तं हरिवंशे “शूरः पूज्याय वृद्धाय कुन्तिभोजाय तां ददौ । तस्मात्कुन्तीति विख्याता कुन्तीभोजात्मजा पृथा” इति ॥ ३१ ॥",pp="292",hv=True,note="In Shukadeva's Siddhantapradipa (right column continues it from the left column), Bhag. 9.24.31. Print has 'कुन्ती-' at line end + 'भोजात्मजा' (long ī), unlike कुन्तिभोजाय earlier in the same passage."),
 O(40,1789,"fixed",reading="१. यथोक्तं हरिवंशे—शूरः पूज्याय वृद्धाय कुन्तिभोजाय तां ददौ । तस्मात्कुन्तीति विख्याता कुन्तिभोजात्मजा पृथा ॥",pp="75",hv=True,note="Footnote 1 to the Gudharthadipini's words 'अतोऽस्याः कुन्तीति नामान्तरम्' (Bhag. 9.24.30); no quotation marks in print. Printed page is 75, not 76.")]})
out.append({"id":41,"para":G[41]['para'],"occ":[O(41,557,"fixed",reading="पृथुकीर्तिः पृथाख्या च श्रुतदेवी श्रुतश्रवाः ॥ २३८ ॥ १. ‘नृप’ क. २. ‘सागर’ क. परंतु ‘वृषणाद्वृष्णयः सर्वे मधोस्तु माधवाः स्मृताः’ इति हरिवंशसंवादात् ‘माधववृष्णयः’ इति पाठो भवेत्. ३. वत्सवानथ गृञ्जिमः । श्यामः शमीको गण्डूषः पञ्च चास्य वराङ्गनाः ॥’ इति हरिवंशे.",pp="739",hv=True,note="Footnote 3 (on 'वत्सः' in v.238). Print has single quotes; no opening quote before वत्सवानथ; ends with full stop.")]})
assert [g['id'] for g in out]==[g['id'] for g in inp]
for a,b in zip(out,inp): assert [o['rid'] for o in a['occ']]==[o['rid'] for o in b['occ']]
json.dump(out,open(S+'mout007.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
d=json.load(open(S+'mout007.json',encoding='utf-8'))
from collections import Counter
c=Counter(o['status'] for g in d for o in g['occ']);print(len(d),c,sum(o['link_changed'] for g in d for o in g['occ']))
