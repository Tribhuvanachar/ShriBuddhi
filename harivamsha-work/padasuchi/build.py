"""Harivamsha mula word index: mula file, word list with parva/adhyaya/shloka, frequencies,
and whether Nilakantha / Govindaraja / Tilaka / Amrtakataka explain the word.
Word division is by spaces only (sandhi and compounds are NOT split)."""
import subprocess, json, re, collections, os, glob
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
OUT = os.path.dirname(os.path.abspath(__file__))
REPO = r'C:\GitHub\ShriBuddhi'; B = 'pradeep/nilakantha-mahabharata'
PARVA = [(1, 'harivamsa_parva', 'हरिवंशपर्व'), (2, 'vishnu_parva', 'विष्णुपर्व'), (3, 'bhavishya_parva', 'भविष्यपर्व')]

def words(t):
    t = re.sub(r'[।॥०-९0-9,;:.!?\'"‘’“”()\[\]{}\-–—*|/…‌‍]', ' ', t)
    return [w for w in t.split() if re.search('[ऀ-ॿ]', w)]
def norm(w):
    w = w.replace('ऽ', '')
    w = re.sub(r'[ङञणनम]्(?=[क-म])', 'ं', w)
    w = re.sub(r'म्$', 'ं', w)
    return w

AVY = set(norm(x) for x in words('''च वा तु हि एव एवं इव अपि अथ अथो अथवा न नो मा नैव चैव चापि तथा यथा तदा यदा कदा सदा सर्वदा ततः यतः कुतः अतः इतः इति इत्थं तत्र यत्र कुत्र अत्र क्व इह अद्य श्वः ह्यः पुनः पुनर् पुरा पुरस्तात् पश्चात् प्राक् उपरि अधः अन्तः बहिः सह साकं सार्धं विना ऋते प्रति अनु अभि परि आ अति उत वै किल खलु ननु नूनं स्म ह भोः हे रे अहो हन्त हा हाहा धिक् साधु सम्यक् शीघ्रं तूर्णं सहसा भृशं अतीव अत्यर्थं किंचित् किञ्चित् कथं कथंचित् कथञ्चन कथञ्चित् यावत् तावत् यद्वा यदि चेत् तर्हि अद्यापि तथापि यद्यपि नाम इदानीं अधुना संप्रति साम्प्रतं सम्प्रति चिरं अचिरात् नचिरात् दिवा नक्तं प्रातः सायं नित्यं नित्यशः सततं पुनःपुनः मुहुः मुहुर्मुहुः असकृत् सकृत् एकदा पुरतः अग्रतः पृष्ठतः समन्ततः समन्तात् सर्वतः सर्वत्र अन्यत्र अन्यथा सर्वथा बहुधा द्विधा त्रिधा शतधा सहस्रधा क्रमशः शतशः सहस्रशः सर्वशः तत्त्वतः भूयः यथावत् विधिवत् उच्चैः नीचैः शनैः शनैःशनैः तूष्णीं पृथक् मिथः स्वयं स्वैरं वृथा मिथ्या मृषा अलं नमः स्वस्ति स्वाहा वषट् ओं खलु तस्मात् यस्मात् कस्मात् तेन येन एवमेव तथैव यथैव इहैव तत्रैव अत्रैव नापि नच नहि नु किमु किमुत उताहो आहो स्वित् किंस्वित् चित् चन अङ्ग अयि समं परं परतः परस्परं अन्योन्यं उभयतः ऊर्ध्वं आरात् दूरात् अन्तिकात् समीपतः पुरः मध्ये अग्रे युगपत् झटिति आशु सद्यः क्षिप्रं'''))
PRON = set(norm(x) for x in words('''सः स सा तत् तद् तं तौ ते तान् ताः तानि तेन ताभ्यां तैः तया ताभिः तस्मै तेभ्यः तस्यै ताभ्यः तस्मात् तस्याः तस्य तयोः तेषां तासां तस्मिन् तस्यां तेषु तासु तां
एषः एष एषा एतत् एतद् एतं एनं एनां एनान् एतौ एते एतान् एताः एतानि एतेन एतैः एतया एतस्मै एतस्मात् एतस्य एतस्याः एतयोः एतेषां एतासां एतस्मिन् एतेषु एतां
यः य या यत् यद् यं यौ ये यान् याः यानि येन याभ्यां यैः यया याभिः यस्मै येभ्यः यस्यै यस्मात् यस्याः यस्य ययोः येषां यासां यस्मिन् यस्यां येषु यासु यां
कः क का किं कं कौ के कान् काः कानि केन कैः कया कस्मै केभ्यः कस्यै कस्मात् कस्याः कस्य कयोः केषां कासां कस्मिन् कस्यां केषु कां कश्चित् काचित् केचित् कश्चन कंचित् कञ्चित् कस्यचित् केनचित् किंचन कोऽपि कोपि किमपि
अयं इयं इदं इमं इमां इमौ इमे इमान् इमाः इमानि अनेन अनया आभ्यां एभिः आभिः अस्मै अस्यै एभ्यः अस्मात् अस्याः अस्य अनयोः एषां आसां अस्मिन् अस्यां एषु आसु असौ अदः अमुं अमी अमून् अमुना अमुष्य अमुष्मिन् अमीषां
अहं मां मा मया मह्यं मे मत् मम मयि आवां नौ वयं अस्मान् नः अस्माभिः अस्मभ्यं अस्मत् अस्माकं अस्मासु
त्वं त्वां त्वा त्वया तुभ्यं ते त्वत् तव त्वयि युवां वां यूयं युष्मान् वः युष्माभिः युष्मभ्यं युष्मत् युष्माकं युष्मासु
भवान् भवन्तं भवता भवते भवतः भवति भवन्तः भवद्भिः भवतां भवती भवतीं भवत्या भवत्याः
सर्वः सर्व सर्वा सर्वं सर्वे सर्वान् सर्वाः सर्वाणि सर्वेण सर्वैः सर्वया सर्वाभिः सर्वस्मै सर्वेभ्यः सर्वस्मात् सर्वस्य सर्वेषां सर्वासां सर्वस्मिन् सर्वेषु सर्वासु सर्वां सर्वौ
अन्यः अन्या अन्यत् अन्यं अन्ये अन्यान् अन्याः अन्यानि अन्येन अन्यैः अन्यस्य अन्येषां अन्यस्मिन् स्वः स्वं स्वां स्वेन स्वस्य स्वया उभौ उभे उभयोः आत्मनः आत्मानं आत्मना सोऽहं सोऽयं तावुभौ'''))
UVACA = set(norm(x) for x in words('उवाच ऊचुः ऊचतुः'))
NAMES = '''कृष्ण केशव गोविन्द जनार्दन वासुदेव मधुसूदन हरि विष्णु नारायण दामोदर अच्युत हृषीकेश माधव पुरुषोत्तम पुण्डरीकाक्ष शौरि
राम बलराम बलदेव संकर्षण हलायुध रौहिणेय कंस उग्रसेन वसुदेव देवकी रोहिणी यशोदा नन्द नन्दगोप अक्रूर सात्यकि उद्धव गद सारण
जरासंध शिशुपाल रुक्मि रुक्मी रुक्मिणी सत्यभामा जाम्बवती जाम्बवान् भीष्मक दमघोष पौण्ड्रक हंस डिम्भक नरक मुर शम्बर प्रद्युम्न अनिरुद्ध साम्ब बाण उषा चित्रलेखा कुम्भाण्ड
ब्रह्मा ब्रह्मन् पितामह शिव रुद्र हर शंकर शङ्कर भव शर्व महादेव महेश्वर उमा पार्वती स्कन्द गुह कार्तिकेय गणेश नन्दी
इन्द्र शक्र वासव मघवा पुरंदर शतक्रतु अग्नि यम वरुण कुबेर धनद वायु सोम चन्द्र सूर्य आदित्य विवस्वान् भृगु अङ्गिरस् बृहस्पति शुक्र उशना
नारद वसिष्ठ विश्वामित्र व्यास द्वैपायन वैशम्पायन जनमेजय शौनक सूत मार्कण्डेय अत्रि कश्यप पुलस्त्य पुलह क्रतु मरीचि दक्ष मनु ऊर्व और्व च्यवन जमदग्नि परशुराम
पृथु वेन इक्ष्वाकु सगर भगीरथ रघु दशरथ लक्ष्मण सीता रावण हैहय कार्तवीर्य ययाति यदु पूरु तुर्वसु द्रुह्यु अनु नहुष पुरूरवा पुरूरवस् उर्वशी बुध इला सुद्युम्न कुवलाश्व धुन्धु त्रिशङ्कु हरिश्चन्द्र
सत्राजित् प्रसेन शतधन्वा परीक्षित् पाण्डु युधिष्ठिर भीम भीमसेन अर्जुन पार्थ नकुल सहदेव द्रौपदी दुर्योधन भीष्म द्रोण कर्ण धृतराष्ट्र विदुर कुन्ती शंतनु शान्तनु ब्रह्मदत्त
हिरण्यकशिपु हिरण्याक्ष प्रह्लाद विरोचन बलि मय तारक वृत्र नमुचि कालनेमि मधु कैटभ धेनुक प्रलम्ब अरिष्ट केशी पूतना चाणूर मुष्टिक कुवलयापीड कालिय तृणावर्त कालयवन मुचुकुन्द गार्ग्य सान्दीपनि
गरुड वैनतेय शेष अनन्त वासुकि अदिति दिति दनु कद्रू विनता सरस्वती लक्ष्मी गङ्गा यमुना भद्रकाली
मथुरा द्वारका द्वारवती गोवर्धन वृन्दावन व्रज रैवतक कैलास मेरु हिमवान् मन्दर विन्ध्य भारत भारता कौरव कौरव्य कुरुनन्दन कुरुश्रेष्ठ विशाम्पते'''
NSTEM = set()
for n in words(NAMES):
    NSTEM.add(norm(n))
ENDS = ['', 'ः', 'ं', 'म', 'स्य', 'ेन', 'ेण', 'ाय', 'ात्', 'े', 'ौ', 'ो', 'ाः', 'ान्', 'ैः', 'ानां', 'ेषु', 'ा', 'ां', 'या', 'यै', 'याः', 'यां', 'ी', 'ीं', 'िः', 'िं', 'िना', 'ेः', 'ये', 'ु', 'ुः', 'ुं', 'ुना', 'ोः', 'वे', 'ू', 'ूः', 'ूं', 'स्', 'श्', 'र्', 'ाभ्यां', 'ेभ्यः', 'ाणां', 'ीनां', 'ूनां', 'ास्', 'श्च', 'ोऽपि', 'श्चैव', 'ोपि', 'स्तु', 'स्तदा', 'स्ततः', 'स्तथा']
NAMEFORMS = set()
for s in NSTEM:
    bases = {s}
    if s[-1] in 'ािीुूा' and len(s) > 2: bases.add(s[:-1])
    for b in bases:
        for e in ENDS: NAMEFORMS.add(norm(b + e))

def bare(w):   # join visarga/anusvara sandhi variants of one inflected form
    w = re.sub(r'(श्च|ष्च|स्तु|श्चैव)$', 'ः', w)
    w = re.sub(r'(ो|ः|र्|स्|श्|ष्)$', 'ः', w)
    return w
PRONB = {bare(x) for x in PRON}; AVYB = {bare(x) for x in AVY}; NAMEB = {bare(x) for x in NAMEFORMS}
STRIP = ['ाभ्यां', 'ेभ्यः', 'ानां', 'ाणां', 'स्य', 'ेन', 'ेण', 'ाय', 'ात्', 'ेषु', 'ान्', 'ैः', 'ाः', 'ौ', 'ः', 'ं', 'े', 'ा']
def stem(w):
    for e in STRIP:
        if w.endswith(e) and len(w) - len(e) >= 2: return w[:-len(e)]
    return w

# ---- read
mula = []; tika = {}
for num, folder, name in PARVA:
    d = json.loads(subprocess.check_output(['git', '-C', REPO, 'show', f'{B}:data/itihasa/mahabharata/harivamsa/{folder}/nilakantha/data.json']).decode('utf8'))
    for a in d['items']:
        adh = int(a['id'].split('_')[1])
        for s in a['shlokas']:
            t = (s.get('sanskrit_text') or '').strip()
            if not t: continue
            mula.append((num, name, adh, s.get('number'), t))
            if s.get('artha'): tika[len(mula) - 1] = s['artha']
print('mula units', len(mula))

H = Font(bold=True); F = PatternFill('solid', fgColor='DDDDDD')
def book(path, sheets):
    wb = Workbook(write_only=False); wb.remove(wb.active)
    for title, head, rows, widths in sheets:
        ws = wb.create_sheet(title); ws.append(head)
        for c in ws[1]: c.font = H; c.fill = F
        for r in rows: ws.append(r)
        ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
        for i, w in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = w
    wb.save(path); print('saved', os.path.basename(path))

book(os.path.join(OUT, '1_Harivamsha_mula.xlsx'),
     [('ಮೂಲ', ['ಪರ್ವ ಸಂ.', 'ಪರ್ವ', 'ಅಧ್ಯಾಯ', 'ಶ್ಲೋಕ', 'ಮೂಲ'], [list(m) for m in mula], [9, 14, 9, 8, 120])])

# ---- words
rows = []; removed = collections.Counter(); kept = []
for idx, (num, name, adh, sh, t) in enumerate(mula):
    for w in words(t):
        n = norm(w)
        rows.append((w, num, adh, sh, f'{num}.{adh}.{sh}'))
        if n in UVACA: removed[(n, 'उवाच')] += 1
        elif n in PRON or bare(n) in PRONB: removed[(n, 'ಸರ್ವನಾಮ')] += 1
        elif n in AVY or bare(n) in AVYB: removed[(n, 'ಅವ್ಯಯ')] += 1
        elif n in NAMEFORMS or bare(n) in NAMEB: removed[(n, 'ಹೆಸರು')] += 1
        elif len(n) < 2: removed[(n, 'ಒಂದೇ ಅಕ್ಷರ')] += 1
        else: kept.append((bare(n), w, num, adh, sh, idx))
rows.sort(key=lambda r: (norm(r[0]), r[1], r[2], r[3] or 0))
kept.sort(key=lambda r: (r[0], r[2], r[3], r[4] or 0))
print('tokens', len(rows), 'kept', len(kept), 'removed', sum(removed.values()))
book(os.path.join(OUT, '2_Ella_padagalu_sorted.xlsx'),
     [('ಎಲ್ಲ ಪದಗಳು', ['ಪದ', 'ಪರ್ವ', 'ಅಧ್ಯಾಯ', 'ಶ್ಲೋಕ', 'ಸ್ಥಳ'], rows, [34, 7, 9, 8, 12])])

# ---- commentaries
KOSHA_END = re.compile(r"इति\s+(अमरः|विश्वः|विश्वकोशात्|मेदिनी|मेदिनि|कोशः|कोशात्|निघण्टुः|वैजयन्ती|हैमः|यादवः|हलायुधः|धरणिः)|इत्यमरः")
def kosha_quotes(text):
    out = []
    for m in KOSHA_END.finditer(text):
        before = text[max(0, m.start() - 220):m.start()]
        q = re.search(r"['‘’\"“]([^'‘’\"“”]{6,200})['‘’\"”]?\s*$", before)
        if q: out.append((q.group(1).replace('\n', ' '), m.group(0).replace('\n', ' ')))
    return out
def index_quotes(texts):
    ix = {}
    for ref, t in texts:
        for q, src in kosha_quotes(t):
            ws = words(q)
            for w in (ws[:1] + ws[-1:]):
                k = stem(bare(norm(w)))
                if len(k) >= 2 and k not in ix: ix[k] = f"{ref}: '{q.strip()}' {src}"
    return ix
nk_q = index_quotes((f'{mula[i][0]}.{mula[i][2]}.{mula[i][3]}', t) for i, t in tika.items())
RAM = r'C:\GitHub\ShriBuddhi\data\itihasa\ramayana'
ram_q = {}; ram_h = {}
for c in ('bhushana', 'tilaka', 'amrtakataka'):
    texts = []
    for p in glob.glob(f'{RAM}\\*\\{c}\\data.json'):
        k = p.split(os.sep)[-3]
        for s in json.load(open(p, encoding='utf8'))['items']:
            for x in s.get('shlokas', []):
                if x.get('artha'): texts.append((f"{k} {s['id'].split('_')[-1].lstrip('0')}.{x.get('number')}", x['artha']))
    ram_q[c] = index_quotes(texts)
    h = {}
    for p in glob.glob(rf'C:\GitHub\Ramayana_pada_kosha\*\{c}\kosha.json'):
        k = p.split(os.sep)[-3]
        for it in json.load(open(p, encoding='utf8'))['items']:
            key = stem(bare(norm(it['headword'].strip())))
            o = sorted(it['occurrences'], key=lambda o: o['confidence'] != 'high')[0]
            if key not in h and o['confidence'] == 'high': h[key] = f"{k} {o['sarga']}.{o['shloka']}: {o['explanation'][:140]}"
    ram_h[c] = h

tk = {i: [stem(bare(norm(w))) for w in words(t)] for i, t in tika.items()}
tkset = {i: set(v) for i, v in tk.items()}

groups = {}
for b_, w, num, adh, sh, idx in kept:
    g = groups.setdefault(stem(b_), dict(n=0, forms=collections.Counter(), p=[0, 0, 0], refs=[], units=set()))
    g['n'] += 1; g['forms'][b_] += 1; g['p'][num - 1] += 1; g['units'].add(idx)
    if len(g['refs']) < 8: g['refs'].append(f'{num}.{adh}.{sh}')
stat = []
for k, g in groups.items():
    same = 0; sample = ''
    for i in g['units']:
        if i in tkset and k in tkset[i]:
            same += 1
            if not sample: sample = f'{mula[i][0]}.{mula[i][2]}.{mula[i][3]}: ' + tika[i][:220].replace('\n', ' ')
    def ram(c):
        if k in ram_q[c]: return 'ಕೋಶ — ' + ram_q[c][k]
        if k in ram_h[c]: return 'ಅರ್ಥ? — ' + ram_h[c][k]
        return ''
    b_, t_, a_ = ram('bhushana'), ram('tilaka'), ram('amrtakataka')
    nk = nk_q.get(k, '')
    yes = 'ಕೋಶಸಹಿತ' if (nk or any(x.startswith('ಕೋಶ') for x in (b_, t_, a_))) else ('ಇರಬಹುದು' if (same or b_ or t_ or a_) else 'ಸಿಗಲಿಲ್ಲ')
    stat.append([g['forms'].most_common(1)[0][0], g['n'], ', '.join(f'{f} ({c})' for f, c in g['forms'].most_common(6)),
                 g['p'][0], g['p'][1], g['p'][2], ', '.join(g['refs']), yes, nk, same or '', sample, b_, t_, a_])
HEAD = ['ಶಬ್ದ', 'ಒಟ್ಟು ಬಾರಿ', 'ಬಂದ ರೂಪಗಳು', 'ಹರಿವಂಶಪರ್ವ', 'ವಿಷ್ಣುಪರ್ವ', 'ಭವಿಷ್ಯಪರ್ವ', 'ಸ್ಥಳಗಳು (ಮೊದಲ 8)', 'ವಿವರಣೆ?', 'ನೀಲಕಂಠೀಯ: ಕೋಶ ಉದ್ಧರಣೆ', 'ನೀಲಕಂಠೀಯ: ಅದೇ ಶ್ಲೋಕದ ಟೀಕೆಯಲ್ಲಿ', 'ನೀಲಕಂಠೀಯ ವಾಕ್ಯ (ಮಾದರಿ)', 'ಗೋವಿಂದರಾಜೀಯ', 'ತಿಲಕ', 'ಅಮೃತಕತಕ']
W = [22, 10, 45, 11, 10, 11, 40, 11, 60, 12, 70, 60, 60, 60]
byfreq = sorted(stat, key=lambda r: (-r[1], r[0]))
alpha = sorted(stat, key=lambda r: r[0])
rem = sorted(([w, why, n] for (w, why), n in removed.items()), key=lambda r: (r[1], -r[2]))
book(os.path.join(OUT, '3_Shabda_statistics.xlsx'),
     [('ಹೆಚ್ಚು ಬಾರಿ ಬಂದದ್ದು', HEAD, byfreq, W), ('ಅಕಾರಾದಿ', HEAD, alpha, W), ('ತೆಗೆದ ಪದಗಳು', ['ಪದ', 'ಕಾರಣ', 'ಬಾರಿ'], rem, [28, 16, 10])])
c = collections.Counter(r[7] for r in stat)
print('groups', len(stat), dict(c), 'once only', sum(1 for r in stat if r[1] == 1))
by = collections.Counter()
for (w, why), n in removed.items(): by[why] += n
print(dict(by))
for r in byfreq[:25]: print(r[0], r[1], r[7])
