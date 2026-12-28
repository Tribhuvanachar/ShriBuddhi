#!/usr/bin/env python3
"""Build the Bhagavata Saroddhara study data: every shloka in the printed order,
its tika, its footnotes, and the other commentaries on the same Bhagavata verse.

    python3 tools/saroddhara/build_study.py            # rewrite study/
    python3 tools/saroddhara/build_study.py --check    # compare, write nothing

Inputs, all in this repository:
  data/ocr_staging/bhagavata_saroddhara/   two independent readings of every page
  tools/saroddhara/study_readings.json     which reading stands where the two differ
  bhagavata_purana_madhva/                 the moola, to locate each verse
  .../bhagavata_tatparya_nirnaya/tika_*    the commentaries, one unit per adhyaya

Output: data/Tattvavada/Itara/Bhagavata_Saroddhara/study/{index,prakarana_NN}.json
Authored study notes live apart, in study/notes/NNN.json, and are never touched here:
nothing in this script composes Sanskrit or Kannada.
"""
import glob, html, json, os, re, sys
from bisect import bisect_left
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from functools import lru_cache
from itertools import accumulate

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STAGE = os.path.join(ROOT, 'data/ocr_staging/bhagavata_saroddhara')
WORK = os.path.join(ROOT, 'data/Tattvavada/Itara/Bhagavata_Saroddhara')
MOOLA = os.path.join(ROOT, 'data/purana/maha_purana/bhagavata_purana_madhva')
TIKA = os.path.join(ROOT, 'data/darshana/vedanta/dvaita/DvaitaVedantaIn/purana_prasthana/bhagavata_tatparya_nirnaya')
BTN = os.path.join(ROOT, 'data/darshana/vedanta/dvaita/Anandamakaranda/itihasa_purana_tatparya_nirnaya/bhagavata_tatparya_nirnaya/mula/data.json')
SHLOKAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'study_shlokas.json')
READINGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'study_readings.json')
OUT = os.path.join(WORK, 'study')
REPORT = os.path.join(STAGE, 'study_readings_report.json')

FIRST, LAST = 99, 440                 # the work itself; 1-98 are the front matter
DIG = str.maketrans('०१२३४५६७८९', '0123456789')
WORD = re.compile(r'[\u0900-\u0963\u0970-\u097f]+')

PRAKARANA = [                          # printed contents, pages 97-98
    (1, 'भागवतागतिप्रकरणम्', 1, 16), (2, 'राजविरागप्रकरणम्', 17, 30),
    (3, 'शुकागमनप्रकरणम्', 31, 42), (4, 'संक्षिप्तशास्त्रार्थप्रकरणम्', 43, 56),
    (5, 'वैराग्यप्रकरणम्', 57, 101), (6, 'महत्समागमप्रकरणम्', 102, 111),
    (7, 'महत्सेवाप्रशंसाप्रकरणम्', 112, 121), (8, 'महन्निन्दावर्जनप्रकरणम्', 122, 132),
    (9, 'आत्मप्रशंसावर्जनप्रकरणम्', 133, 137), (10, 'इन्द्रियजयप्रकरणम्', 138, 146),
    (11, 'ब्रह्मोपदेशप्रकरणम्', 147, 171), (12, 'प्रवृत्तकर्मत्यागप्रकरणम्', 172, 177),
    (13, 'निवृत्तकर्मकरणप्रकरणम्', 178, 184), (14, 'देशप्रशंसाप्रकरणम्', 185, 193),
    (15, 'कालप्रशंसाप्रकरणम्', 194, 196), (16, 'देहप्रशंसाप्रकरणम्', 197, 199),
    (17, 'ध्यानप्रकरणम्', 200, 208), (18, 'बिम्बोपासकगुरुप्राप्तिप्रकरणम्', 209, 221),
    (19, 'अध्यात्मप्रकरणम्', 222, 236), (20, 'धर्मोपदेशप्रकरणम्', 237, 313),
    (21, 'बिम्बोपदेशप्रकरणम्', 314, 323), (22, 'बिम्बोपासनापरपर्यायात्मसमर्पणप्रकरणम्', 324, 331),
    (23, 'भक्तिस्तुतिप्रकरणम्', 332, 337), (24, 'भक्तिकार्यप्रकरणम्', 338, 343),
    (25, 'अन्यथामत्यकरणप्रकरणम्', 344, 346), (26, 'गुरुविचारप्रकरणम्', 347, 347),
    (27, 'अपरोक्षप्रकरणम्', 348, 349), (28, 'गुणनिवृत्तिप्रकरणम्', 350, 350),
    (29, 'नामप्रशंसाप्रकरणम्', 351, 361), (30, 'गुरुदक्षिणाप्रकरणम्', 362, 364),
    (31, 'उपसंहारः', 365, 367),
]
# The copy above leaves out the Tatparya Nirnaya on these two verses; this one has it.
BTN_ALSO = os.path.join(ROOT, 'data/Tattvavada/SarvaMula/purana_prasthana/bhagavata_tatparya_nirnaya/data.json')
TATPARYA_ALSO = {(7, 14, 42): 'bhagavata_tatparya_nirnaya_01888', (11, 3, 21): 'bhagavata_tatparya_nirnaya_02326'}
COMMENTARIES = [
    ('tika_padaratnavali', 'पदरत्नावली', 'श्रीविजयध्वजतीर्थः', r'पदरत्नावली'),
    ('tika_prakashika', 'प्रकाशिका', 'श्रीयदुपत्याचार्यः (यादवार्यः)', r'प्रकाशिका'),
    ('tika_satyadharma', 'सत्यधर्मीयटिप्पणी', 'श्रीसत्यधर्मतीर्थः', r'(?:श्री)?सत्यधर्मा?'),
    ('tika_satyadharmiya', 'सत्यधर्मीयटिप्पणी', 'श्रीसत्यधर्मतीर्थः', r'सत्यधर्मीया'),
]


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


# ---------------------------------------------------------------- the pages
def first_reading():
    """[page, label, line] of the work, in reading order."""
    pages = {}
    for name in ('sarvam_pages1-200', 'sarvam_pages201-400', 'sarvam_pages401-459'):
        for p in load(os.path.join(STAGE, name + '.json'))['pages']:
            pages[p['page']] = p.get('html') or ''
    out = []
    block = re.compile(r'<\w+ data-layout="([^"]+)"[^>]*>(.*?)</(?:p|div|h\d|li|td|table|span|blockquote)>', re.S)
    for n in range(FIRST, LAST + 1):
        for lab, body in block.findall(pages[n]):
            if lab in ('footer', 'page-number'):
                continue
            for x in re.split(r'<br\s*/?>|\n', body):
                x = html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
                if x and 'Archiv' not in x:
                    out.append([n, lab, x])
    return out


def second_reading():
    return {p['page']: [x for x in p['text'].split('\n') if 'Archiv' not in x]
            for p in load(os.path.join(STAGE, 'vision_pages_1-459.json'))['pages']}


def norm(w):
    """Spelling differences that are not differences of reading."""
    w = re.sub('ङ्(?=[कखगघ])|ञ्(?=[चछजझ])|ण्(?=[टठडढ])|न्(?=[तथदध])|म्(?=[पफबभ])', 'ं', w)
    return w.replace('म्म', 'ंम').replace('ँ', 'ं').rstrip('ंम्')


def join_lines(lines, ids):
    """One string, words broken over a line end rejoined, and each character's line."""
    out, owner = '', []
    for i, l in zip(ids, lines):
        if out.endswith('-'):
            out, owner = out[:-1], owner[:-1]
        elif out:
            out += ' '
            owner.append(i)
        out += l
        owner += [i] * len(l)
    return out, owner


def settle(lines):
    """Compare the two readings word by word and apply study_readings.json.
    Returns the lines, and the differences that no settled reading covers."""
    settled = {(r['page'], r['first'], r['second']): r['reading'] for r in load(READINGS)}
    other = second_reading()
    text = [''] * len(lines)
    stat, unsettled = Counter(), []
    for n in range(FIRST, LAST + 1):
        ids = [i for i, x in enumerate(lines) if x[0] == n]
        t, own = join_lines([lines[i][2] for i in ids], ids)
        at = list(WORD.finditer(t))
        a = [m[0] for m in at]
        b = WORD.findall(join_lines(other[n], range(len(other[n])))[0])
        na, nb = [norm(w) for w in a], [norm(w) for w in b]
        edits = []
        for op, i1, i2, j1, j2 in SequenceMatcher(None, na, nb, autojunk=False).get_opcodes():
            if op == 'equal':
                stat['agree'] += i2 - i1
                for i in range(i1, i2):        # both readings slip the same way
                    if (n, a[i], a[i]) in settled:
                        edits.append((at[i].start(), at[i].end(), settled[(n, a[i], a[i])]))
                continue
            if ''.join(na[i1:i2]) == ''.join(nb[j1:j2]):
                stat['spacing'] += 1
                continue
            s, v = ' '.join(a[i1:i2]), ' '.join(b[j1:j2])
            stat['differ'] += 1
            if not v:
                continue                   # only the order of blocks on the page differs
            if not s:
                if (n, '', v) in settled and settled[(n, '', v)]:
                    p = at[i1 - 1].end()
                    edits.append((p, p, ' ' + settled[(n, '', v)]))
                elif v not in ' '.join(a) and (n, '', v) not in settled:
                    unsettled.append((n, s, v))
                continue
            if (n, s, v) not in settled:
                unsettled.append((n, s, v))
                continue
            r = settled[(n, s, v)]
            if r != s:
                edits.append((at[i1].start(), at[i2 - 1].end(), r))
        for x, y, r in sorted(edits, reverse=True):
            old, lines_of = t[x:y], own[x:y]
            new = [None] * len(r)
            for m in SequenceMatcher(None, old, r, autojunk=False).get_matching_blocks() if old else []:
                for z in range(m.size):
                    new[m.b + z] = lines_of[m.a + z]
            nxt = lines_of[-1] if lines_of else own[x - 1]
            for z in range(len(new) - 1, -1, -1):
                nxt = new[z] = nxt if new[z] is None else new[z]
            t, own = t[:x] + r + t[y:], own[:x] + new + own[y:]
        for c, i in zip(t, own):
            text[i] += c
    return [[n, lab, ' '.join(text[i].split())] for i, (n, lab, _) in enumerate(lines)], stat, unsettled


HEADER = re.compile(r'^(?:[०-९0-9]*\s*)?[^।॥]*(?:प्रकरणम्|भागवतसारोद्धारः)\s*[०-९0-9]*$')
FOOT = re.compile(r'^[१-९][०-९]?\s*\.\s*\S')


def split_pages(lines):
    """Body lines and footnotes of each page, running heads dropped."""
    body, foot, last, in_foot = [], defaultdict(list), None, False
    for n, lab, l in lines:
        if n != last:
            pos, in_foot, last = 0, False, n
        pos += 1
        if not l or (pos <= 3 and len(l) < 48 and HEADER.match(l) and n != FIRST):
            continue
        if lab == 'footnote' or FOOT.match(l):
            in_foot = True
        if in_foot:
            foot[n].append(l)
        else:
            body.append((n, l))
    return body, foot


# ------------------------------------------------------------ verse and tika
REFLINE = re.compile(r'^[\s।|॥.,()०-९0-9–\-ं]+$')
COLOPHON = re.compile(r'^(?:॥|।।)?\s*इति\s*(?!स्तुत्वा)[^।॥]*(?:प्रकरण|प्रकरणं\s*समाप्त)[^।॥]*(?:॥[^॥]*)*$')
CLOSING = re.compile(r'इति\s*श्रीमदवधूतशिरोमणि')
TITLE = re.compile(r'^(?:\[\[\d+\]\])?[^\s॥।]*प्रकरणम्\s*॥\s*[०-९]+\s*॥$')
SENTENCE = re.compile(r'.*?(?:॥\s*[०-९,\s–-]+\s*॥|।।\s*[०-९,\s–-]+\s*।।|॥|।।|।|$)["”\'’]*', re.S)
MARK = r'(?<=[\u0900-\u0963]){0}(?![०-९])|(?<![०-९।.(/॥])(?<![०-९।॥] ){0}(?=[\u0904-\u0939])'


def rejoin(body, second):
    """Words the print breaks over a line with a hyphen that the first reading lost."""
    broken = {p: set(re.findall(r'([\u0900-\u0963]+) ?[-–]\s*\n\s*([\u0900-\u0963]+)', '\n'.join(t)))
              for p, t in second.items()}
    out = []
    for i, (n, l) in enumerate(body):
        nxt = body[i + 1][1] if i + 1 < len(body) else ''
        w, z = re.search(r'([\u0900-\u0963]+)$', l), re.match(r'([\u0900-\u0963]+)', nxt)
        if l.endswith('-'):
            l = l[:-1].rstrip() + '\u0001'
        elif w and z and (w[1], z[1]) in broken[n]:
            l += '\u0001'
        out.append((n, l))
    return out


def flow(lines):
    return re.sub(r'\u0001\s*', '', ' '.join(lines)).strip()


# Footnotes whose mark neither reading caught: (page, how the note begins) -> the shloka it explains,
# by the word it glosses. Without this they fall to the last shloka that starts on their page.
NOTE_OF = {(253, 'स्थूलसन्निहितसूक्ष्मरूपयोः'): 201, (254, '"खण्डस्मृतिर्धारणा'): 203, (255, 'महान्ति धनानि'): 206,
           (256, '"यस्मात्स चिन्तितो'): 207, (261, 'तुशब्देन कर्दम'): 215, (272, 'सर्वथा वैषम्य'): 225,
           (272, 'सर्वेषु एकरूप'): 225, (274, 'पञ्चम्यर्थे षष्ठीति'): 227, (274, 'हन्त मुह्येन्न'): 227,
           (349, 'अत्र पापफल'): 280, (370, 'भक्तिशाणोल्लीढा'): 300, (370, 'यच्छतिरत्र'): 300}


def place_notes(body, foot, verse_rows):
    """Footnotes per page with the line their mark stands on; marks become [[n]]."""
    body = [list(x) for x in body]
    notes, pending = [], None
    at_page = defaultdict(list)
    for i, (n, _) in enumerate(body):
        at_page[n].append(i)
    for n in sorted(foot):
        for l in foot[n]:
            m = re.match(r'^([१-९][०-९]?)\s*\.\s*(.*)$', l)
            if m:
                for part in re.split(r'(?<=। )(?=[२-९]\. )', l):     # two notes on one line
                    q = re.match(r'^([१-९][०-९]?)\s*\.\s*(.*)$', part)
                    notes.append(dict(page=n, mark=q[1], text=[q[2].strip()], line=None))
            elif notes:
                notes[-1]['text'].append(l)
    for k, note in enumerate(notes):
        pat = re.compile(MARK.replace('{0}', note['mark']))
        for i in at_page[note['page']]:
            m = pat.search(body[i][1])
            if not m and note['mark'] == '१':
                # the first reading often takes a small raised 1 for an apostrophe
                q = re.search(r"(?:^|(?<=\s))'(?=[\u0904-\u0939])", body[i][1])
                if q and body[i][1].count("'") % 2:
                    m = q
            if m:
                note['line'] = i
                body[i][1] = body[i][1][:m.start()] + '[[%d]]' % k + body[i][1][m.end():]
                break
    # marks both readings lost as digits but left as an apostrophe on a verse line
    for page, idx in at_page.items():
        mine = [k for k, x in enumerate(notes) if x['page'] == page]
        for at, k in enumerate(mine):
            if notes[k]['line'] is not None:
                continue
            lo = max([notes[q]['line'] for q in mine[:at] if notes[q]['line'] is not None], default=idx[0])
            hi = min([notes[q]['line'] for q in mine[at + 1:] if notes[q]['line'] is not None], default=idx[-1])
            for i in range(lo, hi + 1):
                m = re.search(r"(?<=[\u0900-\u0963])'(?=\s|$)|(?:^|(?<=[\s\u0900-\u0963]))'(?=[\u0904-\u0939])", body[i][1])
                if m and i in verse_rows:
                    notes[k]['line'] = i
                    body[i][1] = body[i][1][:m.start()] + '[[%d]]' % k + body[i][1][m.end():]
                    break
    for i in verse_rows:                        # a verse has no quotation marks of its own
        body[i][1] = re.sub(r"(?<=[\u0900-\u0963])१(?=\s)", '', body[i][1].replace("'", ''))
    return [tuple(x) for x in body], notes


def verse_lines(lines, starts=None):
    """The verse as printed, numbers and reference taken off, one half to a line."""
    t = flow(x for x in lines if not REFLINE.match(x))
    # a prose passage carries a number after each part; only the last one closes the shloka
    t = re.sub(r'(?:॥|।।)\s*[०-९]+\s*(?:॥|।।)(?=\s*[\u0904-\u0939])', '॥', t)
    t = re.sub(r'(?:॥|।।)\s*[०-९]+\s*(?:॥|।।).*$|॥\s*[०-९]+\s*$', '॥', t)
    t = re.sub(r'[।॥]?\s*[०-९]+\s*।\s*[०-९]+\s*।\s*[०-९]+\s*[।॥]?', ' ॥', t)
    t = re.sub(r'(?<=[\u0900-\u0963])\s*$', ' ॥', t)
    t = re.sub(r'\s*(॥|।।|।)\s*', lambda m: ' ॥\n' if m[1] != '।' else ' ।\n', t)
    out = [x.strip() for x in t.split('\n') if x.strip(' ॥।')]
    if starts and len(out) == 1:                # printed with no stop inside; the second half starts here
        out = [x.strip() for x in re.split('(?=%s)' % starts, out[0], maxsplit=1)]
    return out


def sentences(text):
    out = []
    # the bars inside a reference, (११। ३। २१), end no sentence
    text = re.sub(r'(?<=[०-९])(\s*)।(?=\s*[०-९])', '\\1\ue000', text)
    for m in SENTENCE.finditer(text):
        x = m[0].strip().replace('\ue000', '।')
        if not x:
            continue
        if out and (len(WORD.findall(x)) == 0 or not re.search(r'[\u0904-\u0939]', x)):
            out[-1] += ' ' + x
        else:
            out.append(x)
    return out


def verse_spans(body, shlokas):
    pos, spans = 0, []
    for s in shlokas:
        bare = re.sub(r'\[\[\d+\]\]', '', s['first'])
        key = re.sub(r"[^\u0904-\u0939]", '', bare)[:16]
        for i in range(pos, len(body)):
            if body[i][0] == s['page'] and re.sub(r'[^\u0904-\u0939]', '', re.sub(r'\[\[\d+\]\]', '', body[i][1]))[:16] == key:
                break
        else:
            raise SystemExit('shloka %d not found on page %d' % (s['n'], s['page']))
        spans.append((i, i + s['lines']))
        pos = i + s['lines']
    return spans


def cut(body, shlokas, spans):
    """Verse, tika and closing lines of every shloka."""
    out = []
    for k, (s, (a, e)) in enumerate(zip(shlokas, spans)):
        end = spans[k + 1][0] if k + 1 < len(spans) else len(body)
        head, rest, close, title = body[a:e], body[e:end], [], []
        while rest and REFLINE.match(rest[0][1]):
            rest = rest[1:]
        rest = [x for x in rest if not re.match('^[०-९]+$', x[1])]      # page numbers
        if s['n'] == 367:                       # the mula closes here, its last tika follows
            at = next(j for j, (_, l) in enumerate(rest) if l.endswith('समाप्तः ॥') or 'समाप्तः' in l)
            r0, rest = flow(x for _, x in rest[:at + 1]), rest[at + 1:]
        elif s['n'] == 364:
            at = next(j for j, (_, l) in enumerate(rest) if l.startswith('॥ इति गुरुदक्षिणा'))
            r0 = rest[at][1]
            rest = rest[:at] + rest[at + 1:]
        else:
            r0 = ''
        r = dict(n=s['n'], page=s['page'], mula=[l for _, l in head], tika=[], end_mula=r0, end_tika='')
        # closing lines of a prakarana: after its last verse, and after its last tika
        if rest and COLOPHON.match(rest[0][1]) and not CLOSING.search(rest[0][1]):
            r['end_mula'], rest = rest[0][1], rest[1:]
        for j, (_, l) in enumerate(rest):
            if CLOSING.search(l):
                last = next((q for q in range(j, len(rest)) if re.search(r'॥\s*[०-९]+\s*॥$', rest[q][1])), len(rest) - 1)
                r['end_tika'] = flow(x for _, x in rest[j:last + 1])
                left = [x for _, x in rest[last + 1:] if not TITLE.match(x)]
                if left:
                    r['end_tika'] += ' ' + flow(left)
                rest = rest[:j]
                break
        r['tika'] = [l for _, l in rest if not TITLE.match(l)]
        r['span'] = (a, end)
        out.append(r)
    return out


def share_tika(rows):
    """Where one passage of tika follows several verses, cut it at the verse numbers it prints."""
    group = []
    for r in rows:
        group.append(r)
        if not flow(r['tika']):
            continue
        if len(group) > 1:
            text, last, prev, parts = flow(r['tika']), 0, group[0]['n'], []
            for g in group:
                m = re.search(r'(?:॥|।।)\s*%s\s*(?:॥|।।)' % str(g['n']).translate(str.maketrans('0123456789', '०१२३४५६७८९')), text[last:])
                if m:
                    parts.append((prev, g['n'], text[last:last + m.end()].strip()))
                    last, prev = last + m.end(), g['n'] + 1
            merged = []
            for a, z, t in parts:
                if merged and len(re.findall(r'[\u0904-\u0939]', t)) < 6:
                    merged[-1] = (merged[-1][0], z, merged[-1][2] + ' ' + t)
                else:
                    merged.append((a, z, t))
            if not merged:
                raise SystemExit('no verse numbers in the tika of %s' % [g['n'] for g in group])
            if text[last:].strip():
                merged[-1] = (merged[-1][0], group[-1]['n'], merged[-1][2] + ' ' + text[last:].strip())
            byn = {g['n']: g for g in group}
            for g in group:
                g['tika'] = []
            for a, z, t in merged:
                for n in range(a, z + 1):
                    if a != z:
                        byn[n]['tika_covers'] = [a, z]
                byn[a]['tika'] = [t]
        group = []
    return rows


# --------------------------------------------------- the Bhagavata and its tikas
def key_text(s):
    s = re.sub('[ंङञणन](?=्)|म(?=्)', 'म', s.replace('ं', 'म्'))
    return re.sub(r'[^\u0905-\u0939\u093e-\u094c]', '', s)


def bhagavata():
    out = {}
    for f in sorted(glob.glob(os.path.join(MOOLA, 'skandha_*/data.json'))):
        sk = int(re.search(r'skandha_(\d+)', f)[1])
        for a in load(f)['items']:
            for s in a['shlokas']:
                if s['number'] is None:
                    continue
                k = (sk, int(a['id'].split('_')[1]), s['number'])
                out[k] = out[k] + '\n' + s['sanskrit_text'] if k in out else s['sanskrit_text']
    return out


SKANDHA = {'प्रथम': 1, 'द्वितीय': 2, 'तृतीय': 3, 'चतुर्थ': 4, 'पञ्चम': 5, 'षष्ठ': 6, 'सप्तम': 7,
           'अष्टम': 8, 'नवम': 9, 'दशम': 10, 'एकादश': 11, 'द्वादश': 12}
FIRST_UNIT = {1: 1, 2: 21, 3: 31, 4: 65, 5: 96, 6: 120, 7: 139, 8: 154, 9: 176, 10: 197, 11: 302, 12: 333}
NUMBER = re.compile(r'।।\s*([०-९0-9][०-९0-9\s,–\-—]*)\s*।।')


def segments(text, head):
    """[(verse numbers, text)] of one adhyaya; a passage ends at its own printed number."""
    out = []
    for p in re.split(r'(?:^|\n)\s*' + head + r'\s*[–—-]?\s*(?=\n)', text)[1:]:
        chunk, buf = [], []
        for l in (x.strip() for x in p.strip().split('\n')):
            if not l:
                continue
            if re.match(r'^(?:।।|॥)\s*(?:इति|श्री)[^।]*(?:टीकायां|टिप्पण्यां|विरचिता|व्याख्या|भागवत)', l):
                break
            buf.append(l)
            m = list(NUMBER.finditer(l))
            # "।। २० ।। (६)": a second count in brackets may follow the verse number
            if m and len(re.sub(r'\s*\([०-९0-9]+\)\s*$', '', l).rstrip(' )\'’”"')) - m[-1].end() <= 1:
                xs = [int(x) for x in re.findall(r'\d+', m[-1][1].translate(DIG))]
                dash = re.search('[–—-]', m[-1][1])
                seen = max((chunk or out or [({0}, '')])[-1][0])
                if dash and len(xs) == 2 and xs[1] < seen <= int('%d%d' % tuple(xs)) <= seen + 1:
                    xs = [int('%d%d' % tuple(xs))]      # "६-८": 68, hyphenated where the print broke its line
                run = dash and len(xs) == 2 and 0 < xs[1] - xs[0] < 25
                nums = set(range(xs[0], xs[1] + 1)) if run else set(xs)
                t, buf = '\n'.join(buf), []
                if chunk and min(nums) == 1:        # the commentator's own verses, numbered apart
                    if len(t) < 600:
                        break                       # closing verses: the adhyaya is over
                    chunk = []                      # opening verses: the commentary starts here
                chunk.append((nums, t))
        out += chunk
    return out


class Commentaries:
    def __init__(self, moola):
        self.units, self.seg, self.moola = {}, {}, {k: key_text(v) for k, v in moola.items()}
        for t, _, _, head in COMMENTARIES:
            got = defaultdict(list)
            for y in load(os.path.join(TIKA, t, 'data.json'))['items']:
                sk = SKANDHA[re.match('|'.join(SKANDHA), y['breadcrumb'][2])[0]]
                adh = int(y['id'].split(':')[1].split('-')[0]) - FIRST_UNIT[sk] + 1
                got[(sk, adh)].append(y['sanskrit_text'])
            self.units[t] = {k: '\n'.join(v) for k, v in got.items()}
        self.btn = {}
        for x in load(BTN)['items']:
            m = re.match(r'BTN_C(\d+)_S(\d+)_V(\d+)', x['id'])
            body = x['sanskrit_text'][len(x['mula']):].strip() if x['sanskrit_text'].startswith(x['mula']) else x['sanskrit_text']
            if m and body:
                self.btn.setdefault((int(m[1]), int(m[3])), []).append((key_text(x['mula']), body))
        text = {x['id']: x['sanskrit_text'] for x in load(BTN_ALSO)['items']}
        self.also = {k: re.sub(r'^\([०-९]+\)\s*', '', text[i]) for k, i in TATPARYA_ALSO.items()}

    @staticmethod
    def share(v, c):
        g = {v[i:i + 5] for i in range(len(v) - 4)}
        return len(g & {c[i:i + 5] for i in range(len(c) - 4)}) / max(1, len(g))

    def trim(self, text, k, nums):
        """Leave out the verse and the Tatparya Nirnaya where a tika prints them again."""
        grams = lambda v: {v[i:i + 5] for i in range(len(v) - 4)}
        verse = grams(''.join(self.moola.get((*k[:2], n), '') for n in nums))
        btn = grams(key_text(' '.join(b for n in nums for b in self.tatparya((*k[:2], n)))))
        out, tat = [], False
        for l in text.split('\n'):
            g = grams(key_text(l))
            if re.match(r'^तात्पर्यम्\W*$', l.strip()):
                tat = True
                continue
            if re.match(r'^\S+\s+(?:उवाच|ऊचुः)\W*$', l.strip()) or (g and len(g & verse) > .85 * len(g)):
                continue
            if tat and g and len(g & btn) > .8 * len(g):
                continue
            out.append(l)
        return '\n'.join(out)

    def tatparya(self, k):
        if k in self.also:
            return [self.also[k]]
        me = self.moola.get(k, '')
        for c in range(k[2] - 2, k[2] + 3):
            for m, body in self.btn.get((k[0], c), []):
                q = SequenceMatcher(None, me, m, autojunk=False)
                if me and q.quick_ratio() > .8 and q.ratio() > .8:
                    return [body]
        return []

    # Two tikas print 5.3 cut into more, shorter passages than this moola: its verse -> their numbers,
    # matched by the words each passage explains.
    TIKA_NUMBERS = {(5, 3): {3: (3, 4), 4: (5, 6), 5: (7,), 6: (8, 9), 7: (10,), 8: (11,), 9: (12,),
                             10: (13,), 11: (14, 15), 12: (16,), 13: (17,)}}

    def on(self, k):
        out = [dict(work='tatparya_nirnaya', text=sentences(t.replace('\n', ' '))) for t in self.tatparya(k)]
        for t, name, author, head in COMMENTARIES:
            if k[:2] not in self.units[t]:
                continue
            if (t, k[:2]) not in self.seg:
                self.seg[(t, k[:2])] = segments(self.units[t][k[:2]], head)
            seg = self.seg[(t, k[:2])]
            fixed = self.TIKA_NUMBERS.get(k[:2], {}).get(k[2])
            if fixed:
                text = '\n'.join(p for n, p in seg if n & set(fixed))
                text = self.trim(text, k, [k[2]])
                text = re.sub(r'^[\s।॥०-९,]+', '', text)  # the number left behind by the verse printed again
                out.append(dict(work=t, text=sentences(text.replace('\n', ' ')), numbered=list(fixed)))
                continue
            pick = lambda v: '\n'.join(p for n, p in seg if v in n)
            text, v = pick(k[2]), k[2]
            me = self.moola.get(k, '')
            own = self.share(me, key_text(text)) if text else 0
            # a tika whose verse numbers run one or two off from this moola
            for d in (-1, 1, -2, 2):
                alt = pick(k[2] + d)
                near = self.share(me, key_text(alt)) if alt else 0
                if near > .3 and near > own + .15 and near > self.share(self.moola.get((*k[:2], k[2] + d), ''), key_text(alt)):
                    text, v, own = alt, k[2] + d, near
            if text:
                nums = sorted({x for n, p in seg if v in n for x in n})
                text = self.trim(text, k, nums)
                if not re.search('[\u0904-\u0939]{2}', text):
                    continue
                r = dict(work=t, text=sentences(text.replace('\n', ' ')))
                if nums != [k[2]]:
                    r['numbered'] = nums
                out.append(r)
        return out


# Lists of names every author gives in the same words (kinsmen, sacrifices, the seven continents and
# seas): the tika speaks of the things here, it does not quote the verse.
NOT_QUOTED = {(70, (2, 4, 2)), (177, (5, 7, 4)), (200, (5, 1, 32)), (200, (5, 1, 33))}


def quoted(texts, moola, own):
    """Bhagavata verses quoted in each tika: twelve-letter runs shared with the moola."""
    N, at, norm_t = 12, defaultdict(list), {}
    for n, t in texts.items():
        v = norm_t[n] = key_text(t)
        for i in range(len(v) - N + 1):
            at[v[i:i + N]].append((n, i))
    hits = defaultdict(list)
    for k, v in moola.items():
        q = key_text(v)
        for j in range(len(q) - N + 1):
            for n, i in at.get(q[j:j + N], ()):
                hits[(n, k)].append((i, j))
    found = defaultdict(list)
    for (n, k), h in hits.items():
        lane, much = max(sorted(Counter((i - j) // 8 for i, j in h).items()), key=lambda x: x[1])
        if k == own.get(n) or much < 8 or (n, k) in NOT_QUOTED:
            continue
        # only the place that holds most of the verse: its words may come back pages later,
        # and what stands between the two is not this quotation
        ii = [i for i, j in h if abs((i - j) // 8 - lane) <= 4]
        found[n].append((min(ii), max(ii) + N, len(set(ii)), k))
    out = {}
    refs = re.compile(r'[(（]\s*(\d{1,2})\s*[।|.,/]+\s*(\d{1,3})\s*[।|.,/]+\s*(\d{1,3})')
    for n, t in texts.items():
        keep = []
        for x in sorted(found[n], key=lambda x: (-x[2], x[3])):
            if all(min(x[1], y[1]) - max(x[0], y[0]) <= .6 * (x[1] - x[0]) for y in keep):
                keep.append(x)
        got = [dict(loc='%d.%d.%d' % x[3], at=x[0], end=x[1]) for x in sorted(keep)]
        # verses the tika names by number and quotes by a word or two only
        for m in refs.finditer(t.translate(DIG)):
            a = tuple(int(x) for x in m.groups())
            here = key_text(t[max(0, m.start() - 160):m.start()])
            best = max(((Commentaries.share(here, key_text(moola[(a[0], a[1] + d, a[2])])), -abs(d), (a[0], a[1] + d, a[2]))
                        for d in (0, -1, 1, -2, 2) if (a[0], a[1] + d, a[2]) in moola), default=None)
            if best and best[0] >= .03 and best[2] != own.get(n) and '%d.%d.%d' % best[2] not in [g['loc'] for g in got]:
                got.append(dict(loc='%d.%d.%d' % best[2], at=len(key_text(t[:m.start()])), end=len(key_text(t[:m.start()])), brief=True))
        if got:
            out[n] = [{k: v for k, v in g.items() if k != 'at'} for g in sorted(got, key=lambda g: g['at'])]
    return out


def variants(printed, moola):
    """Words where the print and the Bhagavata mula of this library part ways.

    Spelling that says the same thing (anusvara or its nasal, a doubled letter,
    joined or separated words) is passed over; nothing is corrected on either side."""
    def spell(text):
        words = [w.strip('"“”\'‘’,;-–—.') for w in re.sub(r'[।॥]\s*[०-९]*', ' ', re.sub(r'\[\[\d+\]\]', '', text)).split()]
        words = [w for w in words if re.search(r'[\u0904-\u0939]', w)]
        raw = [(c, i) for i, w in enumerate(words) for c in w if re.match(r'[\u0901-\u093c\u093e-\u0963]', c)]
        out = []
        for c, i in raw:
            if c == 'ं':
                out += [('म', i), ('्', i)]
            elif out and out[-1][0] == '्' and '\u0905' <= c <= '\u0914':     # tam + atha = tamatha
                out.pop()
                if c != 'अ':
                    out.append((chr(ord(c) + 0x38), i))
            else:
                out.append((c, i))
        soft = []
        for j, (c, i) in enumerate(out):
            nxt = out[j + 1][0] if j + 1 < len(out) else ''
            aft = out[j + 2][0] if j + 2 < len(out) else ''
            if c in 'ङञणन' and nxt == '्' and 'क' <= aft <= 'म' and aft not in 'नम':
                c = 'म'
            if nxt == '्' and aft == c or c == '्' and nxt and out[j - 1][0] == nxt or c == 'ः' and nxt in 'शषस':
                continue                                                     # sattva = satva, duhkha
            soft.append((c, i))
        return words, soft
    wa, a = spell(printed)
    wb, b = spell(moola)
    codes = SequenceMatcher(None, [c for c, _ in a], [c for c, _ in b], autojunk=False).get_opcodes()
    same = {(i + d, k + d) for op, i, j, k, l in codes if op == 'equal' for d in range(j - i)}
    heads = [{}, {}]
    for h, x in zip(heads, (a, b)):
        for pos, (_, w) in enumerate(x):
            h.setdefault(w, pos)
    # places where a word begins on both sides at the same letter
    cuts = [(0, 0)] + [(p, q) for p, q in sorted(same) if p and q and (p - 1, q - 1) in same
                       and heads[0].get(a[p][1]) == p and heads[1].get(b[q][1]) == q] + [(len(a), len(b))]
    out = []
    for (p, q), (r, t) in zip(cuts, cuts[1:]):
        if any(op != 'equal' and i < max(r, p + 1) and j >= p and k <= t and l >= q and (i < r or k < t) and (j > p or l > q) for op, i, j, k, l in codes):
            pick = lambda words, x, m, n: ' '.join(words[i] for i in sorted({w for _, w in x[m:n]}))
            x, y = pick(wa, a, p, r), pick(wb, b, q, t)
            if out and out[-1][2] == p:
                out[-1] = [(out[-1][0] + ' ' + x).strip(), (out[-1][1] + ' ' + y).strip(), r]
            else:
                out.append([x, y, r])
    return [[x, y] for x, y, _ in out]


# --------------------------------------------------------------------- output
def build():
    shlokas = load(SHLOKAS)
    assert [s['n'] for s in shlokas] == list(range(1, PRAKARANA[-1][3] + 1))
    lines, stat, unsettled = settle(first_reading())
    if unsettled:
        raise SystemExit('readings not settled: %s' % unsettled[:5])
    body, foot = split_pages(lines)
    body = rejoin(body, second_reading())
    places = verse_spans(body, shlokas)
    body, notes = place_notes(body, foot, [i for a, e in places for i in range(a, e)])
    rows = cut(body, shlokas, places)
    prelude = [l for _, l in body[:rows[0]['span'][0]]]
    # the author's own benediction stands between verse 1 and its tika
    first = flow(rows[0]['tika'])
    m = re.match(r'(ॐ स्वस्तिश्रीरस्तु.*?॥\s*१\s*॥)\s*', first)
    benediction, rows[0]['tika'] = m[1], [first[m.end():]]
    spans = [r.pop('span') for r in rows]
    share_tika(rows)
    moola = bhagavata()
    com = Commentaries(moola)
    texts = {r['n']: re.sub(r'\[\[\d+\]\]', '', flow(r['tika'])) for r in rows}
    own = {s['n']: tuple(int(x) for x in s['loc'].split('.')) for s in shlokas if s['loc'] and '-' not in s['loc']}
    quotes = quoted(texts, moola, own)
    doubtful = [r for r in load(READINGS) if r.get('doubtful')]

    pages = [r['page'] for r in rows] + [10 ** 6]
    upto_page = {r['n']: next(p for p in pages[i + 1:] if p > r['page']) + 1 for i, r in enumerate(rows)}

    # every footnote to its shloka: where its mark stands, else the last one on the page
    by = defaultdict(list)
    for k, note in enumerate(notes):
        if note['line'] is not None:
            n = next(r['n'] for r, (a, e) in zip(rows, spans) if a <= note['line'] < e) if note['line'] >= spans[0][0] else 1
        else:
            n = next(r['n'] for r, (a, e) in reversed(list(zip(rows, spans))) if any(body[i][0] == note['page'] for i in range(a, e)))
            told = [m for (p, start), m in NOTE_OF.items() if p == note['page'] and flow(note['text']).startswith(start)]
            n = told[0] if told else n
        by[n].append((k, note))

    def renumber(text, order):
        return re.sub(r'\[\[(\d+)\]\]', lambda m: '[[%d]]' % order[int(m[1])] if int(m[1]) in order else '', text)

    files, index = {}, []
    for p, title, a, z in PRAKARANA:
        out, verses = [], {}

        def add(loc):
            if loc in verses:
                return
            k = tuple(int(x) for x in loc.split('.'))
            verses[loc] = dict(mula=moola[k], commentaries=com.on(k))
        for r, s in list(zip(rows, shlokas))[a - 1:z]:
            order = {k: i + 1 for i, (k, _) in enumerate(by[r['n']])}
            mula = [renumber(x, order) for x in verse_lines(r['mula'], s.get('second_half'))]
            x = dict(n=r['n'], no='%d.%d' % (p, r['n'] - a + 1), page=r['page'], printed_ref=s['printed'], loc=s['loc'], mula=mula)
            for f in ('other_text', 'in_tika', 'printed_prakarana_no'):
                if f in s:
                    x[f] = s[f]
            x['tika'] = sentences(renumber(flow(r['tika']), order))
            if 'tika_covers' in r:
                x['tika_covers'] = r['tika_covers']
            if order:
                x['footnotes'] = [dict(page=note['page'], text=sentences(flow(note['text'])), **({} if note['line'] is not None else {'mark_not_seen': True})) for _, note in by[r['n']]]
            if s['loc']:
                locs = [s['loc']] if '-' not in s['loc'] else ['5.3.%d' % i for i in range(4, 14)]
                x['verses'] = locs
                for l in locs:
                    if tuple(int(q) for q in l.split('.')) in moola:
                        add(l)
                if len(locs) == 1 and s['loc'] in verses and not s.get('other_text'):
                    differ = variants(' '.join(mula), verses[s['loc']]['mula'])
                    if differ:
                        x['variants'] = differ
            if 'in_tika' in s:                  # not in this moola, but the commentators read it here
                x['verses'] = [s['in_tika']]
                k = tuple(int(q) for q in s['in_tika'].split('.'))
                com.moola[k] = key_text(' '.join(x['mula']))
                verses[s['in_tika']] = dict(mula=' '.join(x['mula']), commentaries=com.on(k))
            unsure = [d['reading'] for d in doubtful if r['page'] <= d['page'] < upto_page[r['n']] and d['reading'] in re.sub(
                r'\[\[\d+\]\]', '', ' '.join(mula + x['tika'] + [t for f in x.get('footnotes', []) for t in f['text']]))]
            if unsure:
                x['doubtful'] = unsure
            if r['n'] in quotes:
                # each quoted verse opens under the sentence its quotation ends in
                upto = list(accumulate(len(key_text(re.sub(r'\[\[\d+\]\]', '', t))) for t in x['tika']))
                x['quotes'] = [dict(loc=q['loc'], after=min(bisect_left(upto, q.pop('end')), len(upto) - 1),
                                    **({'brief': True} if q.get('brief') else {})) for q in quotes[r['n']]]
                for q in quotes[r['n']]:
                    add(q['loc'])
            for f in ('end_mula', 'end_tika'):
                if r[f]:
                    x[f] = renumber(r[f], {})
            out.append(x)
            index.append(dict(n=x['n'], no=x['no'], first=re.sub(r'\[\[\d+\]\]', '', mula[0]), loc=s['loc'] or s['printed']))
        doc = dict(n=p, title=title, shlokas=out, bhagavata=verses)
        if p == 1:
            order = {k: 1 for k, _ in enumerate(notes) if '[[%d]]' % k in benediction}
            doc['mangalacharana'] = dict(page=FIRST, heading=prelude, text=verse_lines([renumber(benediction, order)]),
                                         footnotes=[dict(text=sentences(flow(notes[k]['text']))) for k in order])
            out[0]['footnotes'] = [f for f in out[0].get('footnotes', []) if f['text'] != doc['mangalacharana']['footnotes'][0]['text']]
            out[0]['tika'] = [re.sub(r'\[\[2\]\]', '[[1]]', t) for t in out[0]['tika']]
        files['prakarana_%02d.json' % p] = doc
    files['index.json'] = dict(
        title='श्रीमद्भागवतसारोद्धारः', author='श्रीविष्णुतीर्थः (अवधूतशिरोमणिः श्रीजयतीर्थमुनिः)',
        works={**{t: dict(name=n, author=au) for t, n, au, _ in COMMENTARIES},
               'tatparya_nirnaya': dict(name='श्रीमद्भागवततात्पर्यनिर्णयः', author='श्रीमदानन्दतीर्थभगवत्पादाचार्याः')},
        prakaranas=[dict(n=p, title=t, first=a, last=z) for p, t, a, z in PRAKARANA], shlokas=index,
        notes=sorted(int(os.path.basename(f)[:-5]) for f in glob.glob(os.path.join(OUT, 'notes', '*.json'))))
    # which pages still need a look; kept with the readings, not with the pages readers open
    files[REPORT] = dict(agree=stat['agree'], differ=stat['differ'],
                         doubtful=[dict(page=r['page'], first=r['first'], second=r['second'], reading=r['reading']) for r in doubtful])
    return files


def main():
    check = '--check' in sys.argv
    bad = 0
    os.makedirs(OUT, exist_ok=True)
    for name, doc in build().items():
        path, text = os.path.join(OUT, name), json.dumps(doc, ensure_ascii=False, indent=1) + '\n'
        if check:
            same = os.path.exists(path) and open(path, encoding='utf-8').read() == text
            bad += not same
            if not same:
                print('differs:', name)
        else:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
    print('checked' if check else 'written', '- %d differ' % bad if check else '')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
