import json
S='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
inp=json.load(open(S+'mv010.json',encoding='utf-8'))
L={o['rid']:o['link'] for g in inp for o in g['occ']}
vk_full=("'रसाद्वै शोणितं भवति शोणितान्मांसमुच्यते । मांसात्तु जायते मेदः मेदसोऽस्थीह जायते ॥ "
 "अस्थ्नो मज्जा समभवन्मज्जायाश्शुक्रसंभवः । शुक्राद्गर्भस्समभवत् रसमूलेन कर्मणा ॥ "
 "शुक्रो हि प्रथमो भागस्स सौम्यो राशिरुच्यते । गर्भोष्णसंभवो ज्ञेयो द्वितीयो राशिरुच्यते ॥ "
 "शुक्रं सोमात्मकं विद्यात् आर्तवं पावकात्मकम् । भावौ रसानुगावेतौ वीर्यञ्च शशिपावकौ ॥ "
 "कफवर्गे भवेच्छुक्रं पित्तवर्गे च शोणितम् । कफस्य हृदयं स्थानं नाभ्यां पित्तं प्रतिष्ठितम् । "
 "देहस्य मध्ये हृदयं स्थानं नु मनसः स्मृतम्' ॥ इति")
out=[
{"id":51,
 "para":"ಈ ಶ್ಲೋಕ «प्रसाद्य तु ततो रामो वृष्ण्यन्धकमहारथैः । आनीतो द्वारकामेव कृष्णेन च महात्मना ॥» (ಹರಿವಂಶಪರ್ವ, ಅಧ್ಯಾಯ 29 (ಕ್ರಮಸಂಖ್ಯೆ 29), ಶ್ಲೋಕ 29) ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: (1) ಭಾಗವತ ದಶಮಸ್ಕಂಧದ ವ್ಯಾಖ್ಯಾನಗಳ ಸಹಿತ ಪ್ರತಿ (ಉತ್ತರಾರ್ಧ, ಅಧ್ಯಾಯ 57, ಶ್ಲೋಕ 38-39), ಶ್ರೀಜೀವಗೋಸ್ವಾಮಿಗಳ ವೈಷ್ಣವತೋಷಿಣೀ – ಶ್ರೀಬಲದೇವನು ಮೊದಲೇ ಮಿಥಿಲೆಯಿಂದ ಕರೆತರಲ್ಪಟ್ಟನು ಎಂದು ತೋರಿಸುವಲ್ಲಿ “ತಥಾ ಚ ಶ್ರೀಹರಿವಂಶೇ” ಎಂದು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಪಾಠ: “ಪ್ರತ್ಯಾಯ್ಯ ತು”. (2) ಭಾಗವತ ದಶಮಸ್ಕಂಧದ ಅನೇಕ ವ್ಯಾಖ್ಯಾಸಹಿತ ಪ್ರತಿ (ಉತ್ತರಾರ್ಧ, ಅಧ್ಯಾಯ 57, ಶ್ಲೋಕ 38) – ಅದೇ ಉದ್ದೇಶದಿಂದ, ಬಲದೇವನು ಆಗ ಮಿಥಿಲೆಯಿಂದ ದ್ವಾರಕೆಗೆ ಬಂದಿದ್ದನೆಂದು ತಿಳಿಸಲು “ತಥಾ ಚ ಶ್ರೀಹರಿವಂಶೇ (ವಿಷ್ಣು. ಪ. 40-29)” ಎಂದು ಹೇಳಿ ಉದ್ಧರಿಸಲಾಗಿದೆ; ಪಾಠ: “ಪ್ರಸ್ಥಾಪ್ಯ ತು”. ಎರಡೂ ಕಡೆ ಬಲರಾಮನು ಮಿಥಿಲೆಯಿಂದ ದ್ವಾರಕೆಗೆ ಬಂದಿದ್ದನೆಂಬುದಕ್ಕೆ ಈ ಶ್ಲೋಕವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಿದ್ದಾರೆ.",
 "occ":[
  {"rid":1004,"status":"fixed","reading":"श्रीहरिवंशे— \"प्रत्याय्य तु ततो रामो वृष्ण्यन्धकमहारथैः । आनीतो द्वारकामेव कृष्णेन च महात्मना ॥\" इति ॥ ३८-३९ ॥","link":L[1004],"link_changed":False,"printed_page":"474","hv_named":True,
   "note":"Print has only \"प्रत्याय्य\"; the bracketed \"[प्रसाद्य]\" was not in the print (removed). Section: श्रीमज्जीवगोस्वामिकृता वैष्णवतोषिणी. Printed page is 474 (recorded 475). The same verse is quoted once more on this page, in the commentary printed above it (heading not on this page), also after \"तथा च श्रीहरिवंशे—\", there printed \"प्रत्याय्य तु ततो रामो वृष्ण्यधकमहारथैः\" (sic) ... \" इति ॥ ३९ ॥."},
  {"rid":1207,"status":"ok","reading":"‘प्रस्थाप्य तु ततो रामो वृष्ण्यन्धकमहारथैः । आनीतो द्वारकामेव कृष्णेन च महात्मना ॥’ इति ॥ ३८ ॥","link":L[1207],"link_changed":False,"printed_page":"475","hv_named":True,
   "note":"Attribution is just before the reading: \"तथा च श्रीहरिवंशे ( विष्णु. प. ४०-२९ )—\". Running header: अनेकव्याख्यासमलङ्कृतम्, स्कं. १०. उ. अ. ५७ श्लो. ३७-४०. The commentary's name is not on this page (it continues from the previous page)."}]},
{"id":52,
 "para":"ಈ ಶ್ಲೋಕ «योऽन्तकाले जगत्पीत्वा कृत्वा तोयमयं वपुः । लोकमेकार्णवं चक्रे दृश्यादृश्येन वर्त्मना॥» (ವಿಷ್ಣುಪರ್ವ, ಅಧ್ಯಾಯ 1 (ಕ್ರಮಸಂಖ್ಯೆ 30), ಶ್ಲೋಕ 10) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಧಾತ್ವರ್ಥವಿಜ್ಞಾನಂ – ‘ಪಾ’ ಧಾತುವಿನ ಅರ್ಥಗಳನ್ನು ವಿವರಿಸುವ ಭಾಗದಲ್ಲಿ, ಹಿಂದಿನ ವಾಕ್ಯದಲ್ಲಿ ಹೇಳಿದ ಹರಿವಂಶವನ್ನೇ “ತತ್ರೈವ (1, 40, 15)” ಎಂದು ಸೂಚಿಸಿ ಉದ್ಧರಿಸಲಾಗಿದೆ; “ಜಗತ್ = ಪಂಚಭೂತಾತ್ಮಕಂ ಸಕಾರಣಂ ಪೀತ್ವಾ = ಸಂಹೃತ್ಯ” ಎಂಬ ನೀಲಕಂಠರ ವ್ಯಾಖ್ಯಾನವನ್ನೂ ಕೊಟ್ಟು, ಇಲ್ಲಿ ‘ಪಾ’ ಧಾತುವಿಗೆ ಸಂಹಾರ ಎಂಬ ಅರ್ಥ ಎಂದು ತೋರಿಸಲಾಗಿದೆ. ಪಾಠ: “ತೋಯಮಯಂ ವಿಭುಃ”.",
 "occ":[
  {"rid":2402,"status":"fixed","reading":"तत्रैव (१, ४०, १५)— योऽन्तकाले जगत् पीत्वा कृत्वा तोयमयं विभुः । लोकमेकार्णवं चक्रे दृश्यादृश्येन वर्त्मना ॥ इत्यत्र ‘जगत् = पञ्चभूतात्मकं सकारणं पीत्वा = संहृत्य । तोयमयं निर्विशेषं चिन्मात्ररूपं तत्रैव सलिल एको द्रष्टेति सलिलपदप्रयोगात् तादृशं कृत्वा’ इति नीलकण्ठः ।","link":L[2402],"link_changed":False,"printed_page":"132","hv_named":True,
   "note":"Verse itself matched; the Nilakantha gloss had been abridged with \"...\" and is now given as printed. Item number printed before it: ४७-६. \"तत्रैव\" refers to \"हरिवंशे (३, ९, ३)\" named in the preceding item ४७-५ on the same page. Printed page is 132 (recorded 133)."}]},
{"id":53,
 "para":"ಈ ಶ್ಲೋಕ «रसाद्वै शोणितं भवति शोणितान्मांसमुच्यते । मांसात्तु मेदसो जन्म मेदसोऽस्थि निरुच्यते ॥» (ವಿಷ್ಣುಪರ್ವ, ಅಧ್ಯಾಯ 1 (ಕ್ರಮಸಂಖ್ಯೆ 30), ಶ್ಲೋಕ 39) ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: (1) ಶ್ರೀವೈಖಾನಸಗೃಹ್ಯಸೂತ್ರ, ಸಂಪುಟ 1 (ಶ್ರೀನಿವಾಸಮಖಿಗಳ ತಾತ್ಪರ್ಯಚಿಂತಾಮಣಿ ವ್ಯಾಖ್ಯಾನಸಹಿತ, ತೃತೀಯ ಪ್ರಶ್ನ) – “ಯಸ್ಮಾದಾಹಾರಮೂಲಾ ಧಾತವೋ ಭವಂತಿ” ಎಂಬ ಸೂತ್ರದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ದೇಹದ ಧಾತುಗಳ ಉತ್ಪತ್ತಿಯನ್ನು ಹೇಳಲು “ಹರಿವಂಶೇ” ಎಂದು ಹೆಸರಿಸಿ ಈ ಶ್ಲೋಕವನ್ನು ಮುಂದಿನ ಶ್ಲೋಕಗಳೊಂದಿಗೆ (ಮಜ್ಜಾ, ಶುಕ್ರ ಇತ್ಯಾದಿ) ಸೇರಿಸಿ ಉದ್ಧರಿಸಲಾಗಿದೆ; ಪಾಠ: “ಮಾಂಸಾತ್ತು ಜಾಯತೇ ಮೇದಃ ಮೇದಸೋಽಸ್ಥೀಹ ಜಾಯತೇ”. (2) ಶ್ರೀವೈಖಾನಸಗೃಹ್ಯಸೂತ್ರ, ಭಾಗ 1 (ತಿರುಮಲ ತಿರುಪತಿ ದೇವಸ್ಥಾನ ಪ್ರಕಟಣೆ; ಅದೇ ತಾತ್ಪರ್ಯಚಿಂತಾಮಣಿ ವ್ಯಾಖ್ಯಾನ) – ಅದೇ ಸೂತ್ರದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ “ಹರಿವಂಶೇ” ಎಂದು ಹೆಸರಿಸಿ ಅದೇ ಶ್ಲೋಕಗಳನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಪಾಠ: “ಮಾಂಸಾತ್ತು ಜಾಯತೇ ಮೇದಃ ಮೇದಸೋಽಸ್ಥೀಹ ಜಾಯತೇ”. ಎರಡೂ ಕಡೆ ರಸದಿಂದ ರಕ್ತ, ಮಾಂಸ, ಮೇದಸ್ಸು, ಅಸ್ಥಿ ಎಂಬ ಧಾತುಗಳ ಕ್ರಮವನ್ನು ತೋರಿಸಲು ಈ ಶ್ಲೋಕವನ್ನು ಬಳಸಿದ್ದಾರೆ.",
 "occ":[
  {"rid":376,"status":"fixed","reading":"हरिवंशे — "+vk_full,"link":L[376],"link_changed":False,"printed_page":"414","hv_named":True,
   "note":"Fixed: मज्जायाश्शुक्रसंभवः (was मज्जायाः शुक्र…), वीर्यञ्च (was वीर्यं च), मनसः (was मनः), closing quote and ॥ इति; marginal \"हरिवंशे —\" added (it was outside the recorded reading). In this copy the impression is worn: the स of \"मनसः\" is only a faint trace and \"वीर्यञ्च\" is blotted; both read from the clear copy of the same printed page (rid 2231). Printed page is 414 (recorded 2). Header: श्री श्रीनिवासमखिकृत-तात्पर्यचिन्तामणिसहितम् [तृतीय प्रश्ने; sutra: यस्मादाहारमूला धातवो भवन्ति ॥ १४ ॥."},
  {"rid":2231,"status":"fixed","reading":"हरिवंशे — "+vk_full,"link":L[2231],"link_changed":False,"printed_page":"414","hv_named":True,
   "note":"Fixed: \"मेदः मेदसो\" (was मेदो मेदसो), danda after जायते is ॥. The recorded reading stopped at \"अस्थ्नो\" with a Kannada remark; the whole passage up to \"॥ इति\" is now given as printed. Same printed page and typesetting as rid 376 (clear impression here). Printed page is 414 (recorded 54)."}]},
{"id":54,
 "para":"ಈ ಶ್ಲೋಕ «देहस्य मध्ये हृदयं स्थानं तु मनसः स्मृतम् । नाभिकण्ठान्तरस्थस्तु तत्र देवो हुताशनः ॥» (ವಿಷ್ಣುಪರ್ವ, ಅಧ್ಯಾಯ 1 (ಕ್ರಮಸಂಖ್ಯೆ 30), ಶ್ಲೋಕ 44) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಗೀತಾಭಾಷ್ಯ (ಎರಡನೇ ಅಧ್ಯಾಯ, ಶ್ಲೋಕ 14ರ ವ್ಯಾಖ್ಯಾನಭಾಗ) – ಮನಸ್ಸು ಹೃದಯದೇಶದಲ್ಲಿರುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುವಲ್ಲಿ “ಚಂದ್ರಮಾ ಮನೋ ಭೂತ್ವಾ ಹೃದಯಂ ಪ್ರಾವಿಶತ್” ಎಂಬ ಶ್ರುತಿ ಮತ್ತು ಋಗ್ಭಾಷ್ಯಟೀಕೆಯ ವಚನದ ಬಳಿಕ “ತಥಾ ಚ ಹರಿವಂಶೇಷು” ಎಂದು ಈ ಶ್ಲೋಕಾರ್ಧವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಲಾಗಿದೆ.",
 "occ":[
  {"rid":2108,"status":"fixed","reading":"तथा च हरिवंशेषु ‘देहस्य मध्ये हृदयं स्थानं तु मनसः स्मृतम्’ इति ॥","link":"https://archive.org/details/geeta-bhashya/GEETA%20BHASHYA%20VOL-1/page/n277/mode/1up","link_changed":True,"printed_page":"225","hv_named":True,
   "note":"The archive item holds several PDFs; the recorded link opens leaf n277 of the first file (printed p. 86, Gita 2.13, quotation absent). The quotation is on leaf n277 of the file \"GEETA BHASHYA VOL-1\" (top of printed p. 225, header द्वितीयाध्यायः, marginal श्लोकः १४); the link now points to that file. Image fetched from archive.org as GEETA BHASHYA VOL-1_jp2.zip / ..._0277.jp2. Word order corrected: print has \"तथा च हरिवंशेषु ‘…’ इति ॥\", not \"… ॥ इति हरिवंशेषु ।\". Printed page 225 (recorded 226). The name of the commentary is not on this page; the preceding line cites ऋग्भाष्यटीका. The shruti mentioned in the paragraph is on the previous page (known only from the recorded context, not viewed)."}]},
{"id":55,
 "para":"ಈ ಶ್ಲೋಕ «स पञ्चधा शरीरस्थो भिद्यते वर्धते पुनः । प्राणापानौ समानश्च उदानो व्यान एव च॥» (ವಿಷ್ಣುಪರ್ವ, ಅಧ್ಯಾಯ 1 (ಕ್ರಮಸಂಖ್ಯೆ 30), ಶ್ಲೋಕ 47) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ವೈಖಾನಸಗೃಹ್ಯಸೂತ್ರ, ಭಾಗ 1 (ತಿರುಮಲ ತಿರುಪತಿ ದೇವಸ್ಥಾನ ಪ್ರಕಟಣೆ; ಶ್ರೀನಿವಾಸಮಖಿಗಳ ತಾತ್ಪರ್ಯಚಿಂತಾಮಣಿ ವ್ಯಾಖ್ಯಾನಸಹಿತ, ತೃತೀಯ ಪ್ರಶ್ನ) – ಜೀವ, ದೇಹ, ಪರಮಾತ್ಮ ಇವುಗಳ ವಿವರಣೆಯ ಪ್ರಸಂಗದಲ್ಲಿ “ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ “ನಾಭಿಕಂಠಾಂತರಂ ಯತ್ತು ತತ್ರ ದೇವೋ ಹುತಾಶನಃ…” ಎಂಬ ಹಿಂದಿನ ಶ್ಲೋಕಗಳೊಂದಿಗೆ ಇದನ್ನೂ ಉದ್ಧರಿಸಿ, ಪ್ರಾಣ, ಅಪಾನ, ಸಮಾನ, ಉದಾನ, ವ್ಯಾನಗಳ ವಿವರಣೆಯವರೆಗೆ ಮುಂದುವರಿಸಲಾಗಿದೆ. ಪಾಠ: “ಭಿದ್ಯತೇ ವರ್ಧಯನ್ ಪುನಃ”, “ಪ್ರಾಣೋಽಪಾನಸ್ಸಮಾನಶ್ಚ ಉದಾನೋ ವ್ಯಾನ ಉಚ್ಯತೇ”.",
 "occ":[
  {"rid":2258,"status":"fixed","reading":"हरिवंशे — 'नाभिकंठान्तरं यत्तु तत्र देवो हुताशनः । मनः प्रजापतिर्ज्ञेयस्तत्र देवो विभाव्यते ॥ पित्तमग्निः स्मृतेश्चेति अग्नीषोममयं जगत् । एवं प्रवर्तिते .... .... गर्भे बुद्बुदसन्निभे ॥ वायुः प्रवेशनं चक्रे संगतः परमात्मना । स पञ्चधा शरीरस्थो भिद्यते वर्धयन् पुनः ॥ प्राणोऽपानस्समानश्च उदानो व्यान उच्यते ।","link":L[2258],"link_changed":False,"printed_page":"426","hv_named":True,
   "note":"The recorded \"…\" stood for a full verse (पित्तमग्निः … बुद्बुदसन्निभे ॥), now supplied; the dots \".... ....\" after प्रवर्तिते are in the print itself (a gap left by the editor). \"स्मृतेश्चेति\" is printed so. The other words matched. \"हरिवंशे —\" is printed in the margin. The quotation continues on the page (प्राणोऽस्य परमात्मानं वर्धयन् परिवर्धते ॥ …). Header: श्री श्रीनिवासमखिकृत-तात्पर्यचिन्तामणिसहितम् [तृतीय प्रश्ने."}]},
]
assert [g['id'] for g in out]==[g['id'] for g in inp]
for a,b in zip(out,inp): assert [o['rid'] for o in a['occ']]==[o['rid'] for o in b['occ']]
json.dump(out,open(S+'mout010.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
d=json.load(open(S+'mout010.json',encoding='utf-8'))
from collections import Counter
print(len(d),Counter(o['status'] for g in d for o in g['occ']),sum(o['link_changed'] for g in d for o in g['occ']))
