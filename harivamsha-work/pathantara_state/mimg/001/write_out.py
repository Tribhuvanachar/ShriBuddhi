import json
B='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
src=json.load(open(B+'mv001.json',encoding='utf-8'))
G={g['id']:g for g in src}
def link(rid):
    for g in src:
        for o in g['occ']:
            if o['rid']==rid: return o['link']
def rd(rid):
    for g in src:
        for o in g['occ']:
            if o['rid']==rid: return o['reading']
out=[]
loc5=G[5]['loc']
out.append({"id":5,
"para":"ಈ ಶ್ಲೋಕ «सर्व एते दनोः पुत्राः कश्यपादभिजज्ञिरे । विप्रचित्तिप्रधानास्ते दानवाः सुमहाबलाः ॥» ("+loc5+") ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: (1) ದುರ್ಗಾರ್ಚನಸೃತಿ – ಸಪ್ತಶತಿಯ ಹನ್ನೊಂದನೇ ಅಧ್ಯಾಯದ ಶ್ಲೋಕಗಳ ಕೆಳಗಿನ ಸಂಸ್ಕೃತ ಟಿಪ್ಪಣಿಯಲ್ಲಿ, “विप्रचित्ति” ಎಂಬ ಹೆಸರಿನ ವಿವರಣೆಯಲ್ಲಿ (ಕಶ್ಯಪರ ಮೂರನೇ ಪತ್ನಿಯ ಮಗನಾದ ದಾನವ) “विप्रचित्ति प्रधानास्ते दानवाः” ಎಂದು ಈ ಶ್ಲೋಕದ ಎರಡನೇ ಅರ್ಧದ ಭಾಗವನ್ನು “इति हरिवंशे” ಎಂದು ಹೇಳಿ ಉದ್ಧರಿಸಲಾಗಿದೆ; ಮುಂದೆ “विप्रचित्तेः पुत्राः हरिवंशे प्रसिद्धाः” ಎಂಬ ವಾಕ್ಯವೂ ಇದೆ. (2) ಸರಯೂಪ್ರಸಾದ ಶರ್ಮರ ಸಪ್ತಶತೀಸರ್ವಸ್ವಮ್ (ಸಪ್ತಶತೀ ರಹಸ್ಯ ಸಂಗ್ರಹ) – ಹನ್ನೊಂದನೇ ಅಧ್ಯಾಯದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ “विप्रचित्ति” ಪದದ ವಿವರಣೆಯಲ್ಲಿ ಈ ಶ್ಲೋಕದ ಎರಡನೇ ಅರ್ಧವನ್ನು “विप्रचित्तिप्रधानास्ते दानवाः सुमहाबला इति हरिवंशे” ಎಂದು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಮುಂದೆ “विप्रचित्तेः पुत्राः हरिवंशे प्रसिद्धाः” ಎಂಬ ವಾಕ್ಯವೂ ಇದೆ. ಎರಡೂ ಗ್ರಂಥಗಳಲ್ಲಿ ವಿಪ್ರಚಿತ್ತಿ ಎಂಬ ದಾನವನ ಹೆಸರಿನ ವಿವರಣೆಗೆ ಹರಿವಂಶವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಲಾಗಿದೆ.",
"occ":[
{"rid":2496,"status":"fixed","reading":"विरुद्धाप्रचित्तिः प्रकृष्टं ज्ञानं यस्या सौ विप्रचित्तिर्नाम क[…] कश्यप तृतीय पत्न्याः पुत्रः । विप्रचित्ति प्रधानास्ते दानवाः […] इति हरिवंशे ॥","link":link(2496),"link_changed":False,"printed_page":"367","hv_named":True,
 "note":"The scan clips both side margins of this page. Printed as spaced here (विरुद्धाप्रचित्तिः, यस्या सौ, कश्यप तृतीय पत्न्याः, विप्रचित्ति प्रधानास्ते). After 'विप्रचित्तिर्नाम क' the rest of the line is cut off (shown as […]; the parallel text in Saptashati Sarvasvam has 'कश्चिद्दानवः'), and after 'दानवाः' only a stray mark is visible at the clipped line end, so whether 'सुमहाबलाः' was printed cannot be said. The Harivamsha words 'विप्रचित्ति प्रधानास्ते दानवाः … इति हरिवंशे' are fully legible. Printed page is ३६७ (not 368). No running title on the page; work name taken from the archive title ('Sariti' rendered as ಸೃತಿ, not verified on a title page)."},
{"rid":2626,"status":"ok","reading":"विप्रचित्तिप्रधानास्ते दानवाः सुमहाबला इति हरिवंशे ।","link":link(2626),"link_changed":False,"printed_page":"405","hv_named":True,
 "note":"Printed page is ४०५ (not 406); running header एकादशाध्यायः. Preceded by 'यस्यासौ विप्रचित्तिर्नाम कश्चिद्दानवः । कश्यपतृतीयपत्न्याः पुत्रः ।'"}]})
loc6=G[6]['loc']
out.append({"id":6,
"para":"ಈ ಶ್ಲೋಕ «श्रीमाञ्जैत्रः क्षमाशीलो विक्रान्तो दुष्टशासनः ॥» ("+loc6+") ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಧರ್ಮಕೋಶ, ರಾಜನೀತಿಕಾಂಡ, ಭಾಗ 3 – ರಾಜನ ಗುಣಗಳನ್ನು ಹೇಳುವ ವಚನಗಳ ಸಂಗ್ರಹದಲ್ಲಿ “हरिवंशः” ಎಂಬ ಶೀರ್ಷಿಕೆಯಡಿ, “सूतमागधकृतं पृथुराजगुणवर्णनम्” (ಸೂತ–ಮಾಗಧರು ಮಾಡಿದ ಪೃಥುರಾಜನ ಗುಣವರ್ಣನೆ) ಎಂಬ ಉಪಶೀರ್ಷಿಕೆಯೊಂದಿಗೆ “सत्यवाग्दानशीलोऽयं सत्यसंधो नरेश्वरः । श्रीमान् जैत्रः क्षमाशीलो विक्रान्तो दुष्टशासनः ॥” ಎಂದು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಪಾದಟಿಪ್ಪಣಿಯಲ್ಲಿ “हरि. १।५।३९-४१” ಎಂಬ ಸೂಚನೆ ಇದೆ.",
"occ":[
{"rid":2485,"status":"fixed","reading":"हरिवंशः — सूतमागधकृतं पृथुराजगुणवर्णनम् — सत्यवाग्दानशीलोऽयं सत्यसंधो नरेश्वरः । श्रीमान् जैत्रः क्षमाशीलो विक्रान्तो दुष्टशासनः ॥ (ಪಾದಟಿಪ್ಪಣಿ: (६) हरि. १।५।३९-४१.)","link":"https://archive.org/details/dhramkoshrajnitikandbhag03_202003_823_o/page/n73/mode/1up","link_changed":True,"printed_page":"1181","hv_named":True,
 "note":"Page located through the book's search text; leaf n73. The earlier reading had mixed in lines of other sources printed on the same page: 'नित्यमुत्साहयुक्तश्च … सदैव प्रियभाषकः' belongs to बृहत्पराशरः, 'स्वामी जितेन्द्रियः / आत्मवान् राजा' to बार्हस्पत्यसूत्रम् (left column). Under हरिवंशः only the two lines given are printed on this page (the quotation continues on the next page with 'धर्मज्ञश्च कृतज्ञश्च …'). Footnote reads ३९-४१, not ३९-४९. 'हरिवंशः' and the subheading are separate centred heading lines (the dashes in the reading only separate them). Printed page number 1181 is inferred (the top of the page was not viewed; the next page is headed ११८२ and leaf n166 is 1274)."}]})
loc7=G[7]['loc']
out.append({"id":7,
"para":"ಈ ಶ್ಲೋಕ «आत्मयोगबलेनेमा धारयिष्याम्यहं प्रजाः ॥» ("+loc7+") ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: (1) ಸನಾತನಶಾಸ್ತ್ರಮ್ (ಶ್ರೀಧರಸ್ವಾಮಿಗಳ ಟೀಕೆ ಸಹಿತ ವಿಷ್ಣುಪುರಾಣ) – ವಿಷ್ಣುಪುರಾಣದ ಮೊದಲ ಅಂಶದ ಪೃಥುಚರಿತ್ರೆಯಲ್ಲಿ, ಪೃಥುವು ಭೂಮಿಗೆ ಹೇಳುವ “आत्मयोगबलेनेमा धारयिष्याम्यहं प्रजाः” ಎಂಬ ಮಾತಿನ ಟೀಕೆಯಲ್ಲಿ “आत्मनो योगबलेन पृथ्वीभावं प्राप्य धारयिष्यामि” ಎಂದು ಅರ್ಥ ಹೇಳಿ, “तथा च हरिवंशे” ಎಂದು ಈ ಶ್ಲೋಕಾರ್ಧವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ. ಪಾಠ: “आत्मानं प्रथयित्वेमा धारयिष्याम्यहं प्रजाः”. (2) ದಿಲ್ಲಿಯ ನಾಗ ಪ್ರಕಾಶನದ ವಿಷ್ಣುಮಹಾಪುರಾಣ, ಭಾಗ 1 (ರಾಜೇಂದ್ರನಾಥ ಶರ್ಮಾ ಸಂಪಾದಿತ) – ಅದೇ ವಿಷ್ಣುಪುರಾಣ ಶ್ಲೋಕದ ವಿಷ್ಣುಚಿತ್ತೀಯ ಟೀಕೆಯಲ್ಲಿ “योगः सामर्थ्यं तदेव बलं” ಎಂಬ ವಿವರಣೆಯ ನಂತರ ಇದನ್ನು “इति हरिवंशे” ಎಂದು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಅದೇ ಪುಟದ ಶ್ರೀಧರೀಯ ಟೀಕೆಯಲ್ಲೂ “तथा च हरिवंशे” ಎಂದು ಇದೇ ಉದ್ಧರಣವಿದೆ. ಎರಡರಲ್ಲೂ ಅದೇ ಪಾಠ. (3) ವಿಷ್ಣುಪುರಾಣ (ಸಂಸ್ಕೃತ ಟೀಕೆ ಸಹಿತ), ಭಾಗ 1 – “आत्मनो योगबलेन पृथ्वीभावं प्राप्य धारयिष्यामि” ಎಂಬ ವಿವರಣೆಯ ಮುಂದೆ “तथा च हरिवंशे” ಎಂದು ಹೇಳಿ ಇದೇ ಪಾಠವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ. ಮೂರು ಗ್ರಂಥಗಳಲ್ಲೂ ಪೃಥುವು ಪ್ರಜೆಗಳನ್ನು ತಾನೇ ಧರಿಸುವೆನೆಂಬ ಮಾತಿನ ವಿವರಣೆಗೆ ಹರಿವಂಶವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಕೊಡಲಾಗಿದೆ.",
"occ":[
{"rid":1617,"status":"ok","reading":rd(1617),"link":link(1617),"link_changed":False,"printed_page":"75","hv_named":True,
 "note":"Printed page is ७५ (not 76); header सनातनशास्त्रम्. Attribution is outside the reading: 'आत्मनो योगबलेन पृथ्वीभावं प्राप्य धारयिष्यामि । तथा च हरिवंशे “आत्मानं प्रथयित्वेमा धारयिष्याम्यहं प्रजाः” इति ॥७७।७८।' (commentary below the Vishnu Purana text, whose verse 75 reads आत्मयोगबलेनेमा धारयिष्याम्यहं प्रजाः)."},
{"rid":1812,"status":"ok","reading":rd(1812),"link":link(1812),"link_changed":False,"printed_page":"45","hv_named":True,
 "note":"Leaf ४५; margin marks वि॰पु॰ वि.चि.टी. (Vishnuchittiya) and श्री॰ टी॰ (Shridhari). The recorded reading is the Vishnuchittiya one; it begins at the end of leaf n115 ('त्वामिति ॥ योगः सामर्थ्यं तदेव बलं “आत्मानं प्रथ') and ends on n116 ('यित्वेमा धारयिष्याम्यहं प्रजाः” इति हरिवंशे ॥ ७६ ॥'). The Shridhari commentary at the foot of n115 has the same quotation: 'आत्मयोगबलेन पृथिवीभावं प्राप्य धारयिष्यामि । तथा च हरिवंशे—“आत्मानं प्रथयित्वेमा धारयिष्याम्यहं प्रजाः” इति ॥ ७६ ॥'."},
{"rid":2046,"status":"ok","reading":rd(2046),"link":link(2046),"link_changed":False,"printed_page":"117","hv_named":True,
 "note":"Printed page is ११७ (not 118); header अंश-१, अध्याय-१३. Text matches (print has no space before the dandas and a hyphen in ७७-७८). The commentary is not named on this page."}]})
out.append({"id":8,"para":G[8]['para'],
"occ":[
{"rid":1654,"status":"fixed","reading":"“मरीचिरत्रिर्भगवानङ्गिराः पुलहः क्रतुः ॥ पुलस्त्यश्च वसिष्ठश्च सप्तैते ब्रह्मणः सुताः” ॥ इति हरिवंशोक्ताः सप्तर्षयः ।","link":link(1654),"link_changed":False,"printed_page":"864","hv_named":True,
 "note":"Printed page is ८६४ (not 865); header: अष्टमस्कन्ध – श्रीमद्भागवत अन्वितार्थप्रकाशिका टीका – अध्यायः १ (on verse 18). Corrected: भगवानङ्गिराः (joined), ॥ after क्रतुः; the Kannada remark inside the old reading removed. Earlier on the same page the Bhagavata verse 'मन्वन्तरं मनुर्देवा मनुपुत्राः सुरेश्वराः ॥ ऋषयोंशावतारश्च हरेः षड्विधमुच्यते' is quoted. The same page (commentary on verse 20) also quotes Harivamsha 7.11: “ऊर्जो वसिष्ठपुत्रश्च स्तम्बः काश्यप एव च ॥ प्राणो बृहस्पतिश्चैव दत्तोऽत्रिश्च्यवनस्तथेति” ॥ हरिवंशोक्ता अन्ये ज्ञेयाः – not recorded as an occurrence (small print, not checked letter by letter)."}]})
loc9=G[9]['loc']
out.append({"id":9,
"para":"ಈ ಶ್ಲೋಕ «और्वो वसिष्ठपुत्रश्च स्तम्बः काश्यप एव च । प्राणो बृहस्पतिश्चैव दत्तोऽत्रिश्च्यवनस्तथा । …» ("+loc9+") ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಕ್ಷೇಮೇಂದ್ರನ ಭಾರತಮಂಜರೀ (ಕಾವ್ಯಮಾಲಾ ಮುದ್ರಣ) – ಸಂಪಾದಕರ ಪಾದಟಿಪ್ಪಣಿಯಲ್ಲಿ, ಸ್ವಾರೋಚಿಷ ಮನ್ವಂತರದ ಋಷಿ–ದೇವತೆಗಳನ್ನು ಹೇಳುವ ಮೂಲಪಠ್ಯದಲ್ಲಿ ಭಾಗ ಬಿಟ್ಟುಹೋಗಿದೆ ಎಂಬುದು ಎರಡೂ ಹಸ್ತಪ್ರತಿಗಳಲ್ಲಿ ಗುರುತು ಇಲ್ಲದಿದ್ದರೂ “इति हरिवंशदर्शनात्त्रुटिरवगम्यते” (ಹರಿವಂಶವನ್ನು ನೋಡಿದರೆ ತಿಳಿಯುತ್ತದೆ) ಎಂದು ತೋರಿಸಲು ಈ ಶ್ಲೋಕವನ್ನು (ಮುಂದಿನ “देवाश्च तुषिता नाम स्मृताः स्वारोचिषेऽन्तरे” ಸಹಿತ) ಉದ್ಧರಿಸಲಾಗಿದೆ. ಪಾಠ: “दत्तो निश्च्यवनस्तथा”. ಅದೇ ಪುಟದ ಮುಂದಿನ ಟಿಪ್ಪಣಿಗಳಲ್ಲಿ ಹರಿವಂಶದ ಇತರ ಪಾಠಗಳನ್ನೂ ಸೂಚಿಸಲಾಗಿದೆ.",
"occ":[
{"rid":678,"status":"fixed","reading":"१. आदर्शद्वये त्रुटिचिह्नाभावेऽपि ‘यामा नाम तथा देवा आसन्स्वायंभुवेऽन्तरे’ इत्यादि ‘और्वो वसिष्ठपुत्रश्च स्तम्बः काश्यप एव च । प्राणो बृहस्पतिश्चैव दत्तो निश्च्यवनस्तथा ॥ एते महर्षयस्तात वायुप्रोक्ता महाव्रताः । देवाश्च तुषिता नाम स्मृताः स्वारोचिषेऽन्तरे ॥’ इति हरिवंशदर्शनात्त्रुटिरवगम्यते. २. ‘न्भानव’ इति हरिवंशे. ३. ‘सत्या’ इति हरिवंशे.","link":link(678),"link_changed":False,"printed_page":"724","hv_named":True,
 "note":"Printed page ७२४, header काव्यमाला. Added the opening words 'आदर्शद्वये त्रुटिचिह्नाभावेऽपि' that were missing; the footnotes end with full stops, not dandas. 'दत्तो निश्च्यवनस्तथा' is really printed so (our text: दत्तोऽत्रिश्च्यवनस्तथा)."}]})
json.dump(out,open(B+'mout001.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
chk=json.load(open(B+'mout001.json',encoding='utf-8'))
assert [g['id'] for g in chk]==[g['id'] for g in src]
for a,b in zip(chk,src): assert [o['rid'] for o in a['occ']]==[o['rid'] for o in b['occ']]
from collections import Counter
print(len(chk),Counter(o['status'] for g in chk for o in g['occ']),sum(o['link_changed'] for g in chk for o in g['occ']))
