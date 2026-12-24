import json
S='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
d=json.load(open(S+'mv004.json',encoding='utf-8'))
G={g['id']:g for g in d}
def oldpara(i): return G[i]['para']
def link(i,rid):
    return [o['link'] for o in G[i]['occ'] if o['rid']==rid][0]
L19=G[19]['loc']; L24=G[24]['loc']; L25=G[25]['loc']; L20=G[20]['loc']
out=[]
out.append({"id":19,
 "para":"ಈ ಶ್ಲೋಕ «यथा चतुर्थं धर्मस्य रक्षिता लभते फलम् ।» ("+L19+") ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ವಿಷ್ಣುಚಿತ್ತೀಯ ಮತ್ತು ಶ್ರೀಧರೀಯ ವ್ಯಾಖ್ಯಾನಗಳ ಸಹಿತ ವಿಷ್ಣುಪುರಾಣ – ತೃತೀಯಾಂಶದ ಎಂಟನೆಯ ಅಧ್ಯಾಯದಲ್ಲಿ ರಾಜನಿಗೆ ಪ್ರಜೆಗಳ ಧರ್ಮದಲ್ಲಿ ಸಿಗುವ ಅಂಶವನ್ನು ವಿವರಿಸುವ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ಭಾರತದ ವಚನದ ನಂತರ ಈ ಪಾದವನ್ನು “पापस्यापि तथा मूढो भागं प्राप्नोत्यरक्षिता ॥ रक्षिष्यामीति चोक्तं ते न च शक्नोषि रक्षितुम्” ಎಂಬ ಮುಂದಿನ ಪಾದಗಳ ಸಹಿತ ಉದ್ಧರಿಸಿ, “इति हरिवंशे अर्जुनंप्रति ब्राह्मणवचनम्” ಎಂದು ಹರಿವಂಶದ ಹೆಸರನ್ನು ಹೇಳಲಾಗಿದೆ.",
 "occ":[{"rid":2061,"status":"fixed",
  "reading":"“यथा चतुर्थं धर्मस्य रक्षिता लभते फलम् । पापस्यापि तथा मूढो भागं प्राप्नोत्यरक्षिता ॥ रक्षिष्यामीति चोक्तं ते न च शक्नोषि रक्षितुम्” इति हरिवंशे अर्जुनंप्रति ब्राह्मणवचनम्",
  "link":link(19,2061),"link_changed":False,"printed_page":"139","hv_named":True,
  "note":"Harivamsha IS named right after the quotation (इति हरिवंशे अर्जुनंप्रति ब्राह्मणवचनम्) - added to reading; old para wrongly said it was not named. Printed folio is 139 (not 175). Vishnupurana amsha 3 adhyaya 8, commentary on verse 28 (धरित्रीति); margins show वि.चि.टी. / श्री.टी.; the quotation is in the upper (larger type) commentary. 'प्राप्नोत्य रक्षिता' was only a line-break split."}]})
out.append({"id":20,
 "para":"ಈ ಶ್ಲೋಕ «न ते प्रभविता मृत्युर्यावज्जीवितुमिच्छसि । त्वत्तो भ्यनुज्ञां संप्राप्य मृत्युः प्रभविता तव ॥» ("+L20+") ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಸಾರಸ್ವತೀ ಸುಷಮಾ ಪತ್ರಿಕೆ (ವರ್ಷ 60, ಸಂಚಿಕೆ 1–2, ಸಂಪೂರ್ಣಾನಂದ ಸಂಸ್ಕೃತ ವಿಶ್ವವಿದ್ಯಾಲಯ, ವಾರಾಣಸಿ) – “श्राद्धे मांसप्रयोगस्तदीयवेदशास्त्रप्रामाण्यविचारश्च” ಎಂಬ ಲೇಖನದಲ್ಲಿ, ವರ ನೀಡುವ ಸಂಭಾಷಣೆಯ ಉದ್ಧರಣೆಯ ಕೊನೆಯಲ್ಲಿ ಈ ಶ್ಲೋಕ ಬಂದಿದ್ದು, “इति हरिवंशे-१.१६.१९-२९, शिवपुराणे च-५.४०.१९-२७” ಎಂದು ಹರಿವಂಶ ಮತ್ತು ಶಿವಪುರಾಣ ಎರಡರಲ್ಲೂ ಇದೆ ಎಂದು ಸೂಚಿಸಲಾಗಿದೆ.",
 "occ":[{"rid":2642,"status":"fixed",
  "reading":"न ते प्रभविता मृत्युर्यावज्जीवितुमिच्छसि। त्वत्तोऽभ्यनुज्ञां सम्प्राप्य मृत्युः प्रभविता तव॥ (इति हरिवंशे-१.१६.१९-२९, शिवपुराणे च-५.४०.१९-२७)",
  "link":link(20,2642),"link_changed":False,"printed_page":"179","hv_named":True,
  "note":"Verse letters matched; only the reference line corrected to the print (हरिवंशे-१.१६.१९-२९ … च-५.४०.१९-२७). Running header: श्राद्धे मांसप्रयोगस्तदीयवेदशास्त्रप्रामाण्यविचारश्च. The same passage on this page also has the verse of HV 11.21* (group 19) as: यथा चतुर्थं धर्मस्य रक्षिता लभते फलम्। पापस्य हि तथा मूढः फलं प्राप्नोत्यरक्षिता॥"}]})
out.append({"id":21,"para":oldpara(21),
 "occ":[{"rid":2410,"status":"ok","reading":G[21]['occ'][0]['reading'],
  "link":link(21,2410),"link_changed":False,"printed_page":"","hv_named":True,
  "note":"Print: एवमेव हरिवंश० (१, १७, १०)— . Section heading on the page: भूयो भूयः प्रयुज्यमानानामप्यपरिवर्तितार्थानां धातूनां सूची. Printed page number not seen in the parts of the page viewed."}]})
out.append({"id":22,"para":oldpara(22),
 "occ":[{"rid":2682,"status":"fixed",
  "reading":"तथा चोक्तं हरिवंशे ‘यथोत्पन्नस्तथैवाहं कुमारइति विद्धि माम् । तस्मात् सनत्कुमारेति नामैतन्मेप्रतिष्ठितमि’ति ।",
  "link":link(22,2682),"link_changed":False,"printed_page":"369","hv_named":True,
  "note":"Printed with sandhi मि’ति (प्रतिष्ठितमिति), 'तस्मात् सनत्कुमारेति' written apart, no dash after हरिवंशे; no real variant from our text. Printed page is 369 (not 366); header तृतीयोऽध्यायः; the quotation is in the lower (sub-)commentary, followed by a Brahmavaivarta quotation."}]})
out.append({"id":23,"para":oldpara(23),
 "occ":[{"rid":2477,"status":"fixed",
  "reading":"हरिवंशे तु पितॄणामुत्पत्तिरियं विलक्षणैवाख्यायते–( अ० १७ ) देवानसृजत ब्रह्मा मां यक्ष्यन्तीति भार्गव । तमुत्सृज्य तथात्मानमयजंस्ते फलार्थिनः ॥ २२ ॥ ते शप्ता ब्रह्मणा मूढा नष्टसंज्ञा दिवौकसः । न स्म किंचिद्विजानन्ति ततो लोकोऽप्यमुह्यत ॥ २३ ॥ ते भूयः प्रणताः शप्ताः प्रायाचन्त पितामहम् । अनुग्रहाय लोकानां ततस्तानब्रवीदिदम् ॥ २४ ॥ प्रायश्चित्तं चरध्वं वै व्यभिचारो हि वः कृतः । पुत्रांश्च परिपृच्छध्वं ततो ज्ञानमवाप्स्यथ ॥ २५ ॥ प्रायश्चित्तक्रियार्थं ते पुत्रान् पप्रच्छुरार्त्तवत् । तेभ्यस्ते प्रयतात्मानः शशंसुस्तनयास्तदा ॥ २६ ॥ प्रायश्चित्तानि धर्मज्ञा वाङ्मनः कर्मजानि वै । [...]",
  "link":"https://archive.org/details/AWmr_chaturvedi-sanskrit-rachanavali-of-giridhara-sharma-chaturvedi-part-1-ed.-by-sri/page/n319/mode/1up",
  "link_changed":True,"printed_page":"284","hv_named":True,
  "note":"Page located through the book's search text (leaf n319, printed p. 284, header चतुर्वेदि-संस्कृतरचनावलिः). Corrected: किंचिद्विजानन्ति (not किञ्चिद्), पप्रच्छुरार्त्तवत् (not ०रार्तवत्), वाङ्मनः कर्मजानि printed apart. Variant तथात्मानम् (ours तदात्मानम्) is really printed. The quotation continues on the page up to verse २९."}]})
out.append({"id":24,
 "para":"ಈ ಶ್ಲೋಕ «एते स्म पितरस्तात योगिनां योगवर्धनाः । आप्याययन्ति ये पूर्वं सोमं योगबलेन वै ॥» ("+L24+") ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: (1) ವಿಷ್ಣುಚಿತ್ತೀಯ ಮತ್ತು ಶ್ರೀಧರೀಯ ವ್ಯಾಖ್ಯಾನಗಳ ಸಹಿತ ವಿಷ್ಣುಪುರಾಣ – ತೃತೀಯಾಂಶದ ಹದಿನೈದನೆಯ ಅಧ್ಯಾಯದ ಕೊನೆಯಲ್ಲಿ “सोमाधारः पितृगणः” ಎಂಬಲ್ಲಿ, ಪಿತೃಗಣವು ಸೋಮನನ್ನು ಆಧರಿಸಿದ್ದು ಯೋಗಬಲದಿಂದ ಚಂದ್ರನನ್ನು ಪುಷ್ಟಿಗೊಳಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಶ್ರಾದ್ಧದಲ್ಲಿ ಯೋಗಿಗಳಿಗೆ ಆಮಂತ್ರಣ ಪ್ರಸಿದ್ಧ ಎಂದು ಹೇಳುವ ಶ್ರೀಧರಸ್ವಾಮಿಗಳ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ “तथा च हरिवंशे” ಎಂದು ಹೇಳಿ ಈ ಶ್ಲೋಕವನ್ನು “तस्माच्छ्राद्धानि देयानि योगिनां द्विजसत्तम” ಎಂಬ ಮುಂದಿನ ಅರ್ಧದ ಸಹಿತ ಉದ್ಧರಿಸಿ, ನಂತರ ವಾಯುಪುರಾಣದ ವಚನವನ್ನು ಕೊಡಲಾಗಿದೆ. ಪಾಠ: “एतेस्मत्पितरस्तात”. ಅದೇ ಪುಟದಲ್ಲಿ ವಿಷ್ಣುಚಿತ್ತೀಯ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿಯೂ ಹರಿವಂಶದ ಇತರ ಶ್ಲೋಕಗಳ ನಂತರ “तत्रैव” ಎಂದು ಈ ಶ್ಲೋಕವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಅಲ್ಲಿ ಪಾಠ: “एते हि पितरस्तात”. (2) ವಿಷ್ಣುಪುರಾಣದ ಸಂಸ್ಕೃತ ವ್ಯಾಖ್ಯಾನ (ಶ್ರೀಧರಸ್ವಾಮಿಗಳ ಆತ್ಮಪ್ರಕಾಶ), ಭಾಗ 1 – ಅದೇ ವಿಷಯದಲ್ಲಿ “तथा च हरिवंशे” ಎಂದು ಉದ್ಧರಿಸಿ, ಅದರ ಮುಂದೆ “तथा वायुः” ಎಂದು ವಾಯುಪುರಾಣದ ವಚನವನ್ನು ಕೊಟ್ಟು “ಆದ್ದರಿಂದ ಶ್ರಾದ್ಧದಲ್ಲಿ ಯೋಗಿಗಳನ್ನು ಆಮಂತ್ರಿಸುವುದು ಪ್ರಶಸ್ತ” ಎಂದು ಹೇಳಲಾಗಿದೆ. ಪಾಠ: “एतेऽस्मत्पितरस्तात”. ಎರಡೂ ಕಡೆ ಶ್ರಾದ್ಧದಲ್ಲಿ ಯೋಗಿಗಳ ಆಮಂತ್ರಣಕ್ಕೆ ಕಾರಣವನ್ನು ತೋರಿಸಲು ಈ ಶ್ಲೋಕವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಿದ್ದಾರೆ.",
 "occ":[
  {"rid":2038,"status":"fixed",
   "reading":"तथा च हरिवंशे “एतेस्मत्पितरस्तात योगिनां योगवर्धनाः । आप्याययंति ये पूर्वं सोमं योगबलेन वै ॥ तस्माच्छ्राद्धानि देयानि योगिनां द्विजसत्तम” इति वायूक्तौ च “श्राद्धैः प्रीताः पुनस्सोमं पितरो योगमास्थिताः । आप्याययति योगेन त्रैलोक्यं तेन जीवितम्” इति",
   "link":link(24,2038),"link_changed":False,"printed_page":"155","hv_named":True,
   "note":"This is the lower (small type) commentary, Shridhara's (colophon on the page: श्री[ध]रस्वामिविरचितात्मप्रकाशाख्य…). Corrected to print: एतेस्मत् (no avagraha), anusvara spellings, द्विजसत्तम (not ०सत्तमाः), श्राद्धैः, पुनस्सोमं, योगमास्थिताः; the Vayu quotation is completed (आप्याययति योगेन त्रैलोक्यं तेन जीवितम् - second आप्याययति printed without anusvara) and the Kannada label replaced by the printed 'इति वायूक्तौ च'. The upper commentary (Vishnuchittiya) on the same page also quotes it, after other Harivamsha verses introduced by 'तथा हरिवंशे भीष्मं प्रति शंतनूक्तिः': तत्रैव “एते हि पितरस्तात योगिनां योगवर्द्धनाः।आप्याययंति ये पूर्वं सोमं योगबलेन वै॥ तस्माच्छ्राद्धानि देयानि योगिनां द्विजसत्तम” इति । वायुप्रोक्ते च “श्राद्धे प्रीताः पुनस्सोमं पितरो योगमास्थिताः । आप्याययंति योगेन त्रैलोक्यं तेन जीवति” इति."},
  {"rid":2048,"status":"fixed",
   "reading":"तथा च हरिवंशे—“एतेऽस्मत्पितरस्तात! योगिनां योगवर्द्धनाः। आप्याययन्ति ये पूर्वं सोमं योगबलेन वै।” तथा वायुः “श्राद्धे प्रीताः पुनः सोमं पितरो योगमाश्रिताः। आप्याययन्ति योगेन त्रैलोक्यं येन जीवति।” तस्मात् श्राद्धे योगिनिमन्त्रणं शस्तमिति॥५४॥",
   "link":link(24,2048),"link_changed":False,"printed_page":"415","hv_named":True,
   "note":"Corrected: योगवर्द्धनाः (not ०वर्धनाः), single danda after वै, printed 'तथा वायुः' in place of the Kannada label, शस्तमिति॥५४॥. Printed page 415 (header अंश-३, अध्याय-१५), not 416."}]})
out.append({"id":25,
 "para":"ಈ ಶ್ಲೋಕ «तस्यैव राज्ञस्त्वं कन्या अद्रिकायां भविष्यसि । अष्टाविंशे भवित्री त्वं द्वापरे मत्स्ययोनिजा ॥» ("+L25+") ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಅನೇಕ ವ್ಯಾಖ್ಯಾನಗಳ ಸಹಿತ ಶ್ರೀಮದ್ಭಾಗವತ, ಭಾಗ 1 (ಶ್ರೀಶುಕದೇವರ ಸಿದ್ಧಾಂತಪ್ರದೀಪ ವ್ಯಾಖ್ಯಾನ) – ಪ್ರಥಮ ಸ್ಕಂಧದ ನಾಲ್ಕನೆಯ ಅಧ್ಯಾಯದಲ್ಲಿ ವ್ಯಾಸರ ಜನ್ಮವನ್ನು ಹೇಳುವ “द्वापरे” ಎಂಬ ಪದದ ವಿವರಣೆಯಲ್ಲಿ, ಸತ್ಯವತಿಯ ಜನ್ಮವನ್ನು ಹರಿವಂಶದಲ್ಲಿ ಹೇಳಿರುವುದನ್ನು ಸ್ಮರಿಸಿ ಈ ಶ್ಲೋಕದ ಉತ್ತರಾರ್ಧವನ್ನು ಉದ್ಧರಿಸಿ “इति हरिवंशे” ಎಂದು ಹೇಳಲಾಗಿದೆ. ಪಾಠ: “अष्टाविंशे भवित्री त्वं द्वापरे मत्स्ययोनिषु”.",
 "occ":[{"rid":875,"status":"fixed",
  "reading":"कस्मिन् युगे प्रवृत्तेयमित्यादिप्रश्नानामुत्तरं वक्तुं तावद्व्यासजन्मादिकमाह द्वापरे इति । द्वापरे “अष्टाविंशे भवित्री त्वं द्वापरे मत्स्ययोनिषु” इति हरिवंशे सत्यवतीजन्मस्मरणात्",
  "link":"https://archive.org/details/wg018/page/n236/mode/1up","link_changed":True,"printed_page":"235","hv_named":True,
  "note":"Recorded link (n180 = printed p. 179, skandha 1 adhyaya 3) was wrong; the passage is on leaf n236, printed p. 235 (स्कं. १ अ. ४ श्लो. १३-१६). The commentary is श्रीमच्छुकदेवकृतः सिद्धान्तप्रदीपः, not Vamshidhara's - para corrected. Reading trimmed of the unrelated end of the comment on verse 13 and the editorial brackets; variant मत्स्ययोनिषु (ours मत्स्ययोनिजा) is really printed. The text continues: तत्रैव अष्टावतारानुक्त्वा “नवमो द्वापरे विष्णुरष्टाविंशे पुराभवत् । वेदव्यासस्तथा जज्ञे जातुकर्ण्य-…"}]})
assert [g['id'] for g in out]==[g['id'] for g in d]
for a,b in zip(out,d): assert [o['rid'] for o in a['occ']]==[o['rid'] for o in b['occ']]
json.dump(out,open(S+'mout004.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
r=json.load(open(S+'mout004.json',encoding='utf-8'))
from collections import Counter
print(len(r),Counter(o['status'] for g in r for o in g['occ']),sum(o['link_changed'] for g in r for o in g['occ']))
