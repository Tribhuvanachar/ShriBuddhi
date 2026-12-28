#!/usr/bin/env python3
"""Hold every study note against the text it explains.

  python3 tools/saroddhara/check_notes.py [shloka number ...]

A note in study/notes/ is written, not built, so nothing keeps it true to the
page except this. It fails when:
  - a sentence of the tika, a footnote or a commentary has no Kannada, or the
    Kannada stands against the wrong sentence;
  - words shown as a commentator's own are not in that commentary;
  - a pada of the padaccheda has no word entry, or a word entry is not a pada;
  - a word entry lacks its form, or a word its meaning, or its case tag
    says something else than the form;
  - a Bhagavata verse quoted in the tika has no study of its own, unless it is
    itself a shloka of this book;
  - a compound taken apart under a sentence is not in that sentence, or lacks
    its vigraha, its name or its Kannada;
  - a cited sutra's number and text do not match the Ashtadhyayi index;
  - Kannada prose carries Devanagari letters outside quotation marks.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / 'data/Tattvavada/Itara/Bhagavata_Saroddhara/study'
SUTRAS = ROOT / 'data/vedanga/vyakarana/ashtadhyayi/_index/sutra_index.json'
MARK = re.compile(r'\[\[\d+\]\]')
LETTERS = re.compile(r'[^\u0900-\u0963\u0970-\u097f]')


def flat(text):
    return LETTERS.sub('', MARK.sub('', text))


def first_words(text, key):
    if not flat(text):          # a printed line that is only the verse's number
        return key.strip() == text.strip()
    return flat(text).startswith(flat(key)) and flat(key)


def stem(pada):
    """What sandhi leaves alone in a pada: not its first vowel nor its last consonant."""
    return re.sub('(त्|म्|[ःंा])$', '', re.sub('^[अ-औ]', '', flat(pada)))


def compounds(where, text, found, bad):
    for c in found:
        if stem(c['sa']) not in flat(text):
            bad.append('%s: no compound %s there' % (where, c['sa']))
        if not c.get('steps') or not all(len(s) == 2 and all(s) for s in c['steps']):
            bad.append('%s: %s has no vigraha or no name for it' % (where, c['sa']))
        if not re.search(r'[\u0c80-\u0cff]{3}', c.get('kn', '')):
            bad.append('%s: %s has no Kannada' % (where, c['sa']))


def pairs(where, texts, notes, bad):
    if len(texts) != len(notes):
        bad.append('%s: %d sentences, %d explained' % (where, len(texts), len(notes)))
    for i, (text, (key, kn, *found)) in enumerate(zip(texts, notes)):
        compounds('%s, sentence %d' % (where, i + 1), text, found[0] if found else [], bad)
        if not first_words(text, key):
            bad.append('%s, sentence %d: note opens "%s", text "%s"' % (where, i + 1, key, text[:40]))
        if not re.search(r'[\u0c80-\u0cff]{3}', kn):
            bad.append('%s, sentence %d: no Kannada' % (where, i + 1))


def check_verse(where, note, source, bad):
    """The padaccheda, anvaya and word entries of one verse, against each other and the commentaries."""
    padas = [flat(p) for p in note['padaccheda'].replace('॥', '।').split('।') if flat(p)]
    padas = [p for p in padas if p != 'ॐ']
    words = [flat(w['pada']) for w in note['words'] if not w.get('adhyahara')]
    if sorted(padas) != sorted(words):
        bad.append('%spadas without an entry: %s; entries that are no pada: %s'
                   % (where, sorted(set(padas) - set(words)), sorted(set(words) - set(padas))))
    order = [flat(a[0]) for a in note['anvaya'] if len(a) == 1]
    if sorted(flat(''.join(order))) != sorted(flat(''.join(padas).replace('म्', 'म्'))):
        loose = lambda xs: sorted(re.sub('(म्|ं)$', '', x) for x in xs)
        if loose(order) != loose(padas):
            bad.append('%sthe anvaya and the padaccheda do not hold the same words' % where)
    for a in note['anvaya']:
        if len(a) == 2 and a[1] != 'own' and a[1] not in source:
            bad.append('%sadhyahara %s: no such commentary here' % (where, a[0]))

    def cited(work, sa, word):
        if work not in source:
            bad.append('%s%s: %s has nothing on this verse' % (where, word, work))
        elif flat(sa) not in source[work]:
            bad.append('%s%s: not in %s: %s' % (where, word, work, sa))

    for w in note['words']:
        if not w.get('kn') or not w.get('rupa'):
            bad.append('%s%s: meaning or form missing' % (where, w['pada']))
        form = wrong_number(w.get('rupa') or [])
        if form:
            bad.append('%s%s: %s' % (where, w['pada'], form))
        for s in w.get('said', []):
            cited(s['work'], s['sa'], w['pada'])
        for v in w.get('vigraha', []):
            if v.get('work'):
                cited(v['work'], v['sa'], w['pada'] + ' vigraha')


CASES = ['प्रथमा', 'द्वितीया', 'तृतीया', 'चतुर्थी', 'पञ्चमी', 'षष्ठी', 'सप्तमी']
NUMBERS = ['एकवचनम्', 'द्विवचनम्', 'बहुवचनम्']
PERSONS = {'प्रथमपुरुषः': 'P', 'मध्यमपुरुषः': 'M', 'उत्तमपुरुषः': 'U'}


def wrong_number(rupa):
    """The case tag at the end of a form (3.1, P1) has to say what the words before it say."""
    if not rupa or not re.fullmatch(r'(\d|P|M|U)\.?\d', rupa[-1]):
        return ''
    first = [str(CASES.index(r) + 1) for r in rupa if r in CASES] + [PERSONS[r] for r in rupa if r in PERSONS]
    number = [str(NUMBERS.index(r) + 1) for r in rupa if r in NUMBERS]
    tag = rupa[-1].replace('.', '')
    return '' if [tag[0]] == first and [tag[1]] == number else 'the tag %s is not the form named' % rupa[-1]


def check(note, page, shloka, sutra, shlokas=()):
    """shlokas: the verses that are shlokas of this book; quoted in a tika, they are explained in their own place."""
    bad = []
    tika = shloka.get('tika', [])
    feet = [f['text'] for f in shloka.get('footnotes', [])]
    source = {'tika_vishnutirtha': flat(''.join(tika)), 'footnote': flat(''.join(t for f in feet for t in f))}
    if tika:
        pairs('tika', tika, note.get('tika', []), bad)
    if len(feet) != len(note.get('footnotes', [])):
        bad.append('%d footnotes, %d explained' % (len(feet), len(note.get('footnotes', []))))
    for i, (text, notes) in enumerate(zip(feet, note.get('footnotes', []))):
        pairs('footnote %d' % (i + 1), text, notes, bad)

    def commentaries(loc, known):
        done = note.get('commentaries', {}).get(loc, {})
        for c in page['bhagavata'][loc]['commentaries']:
            known[c['work']] = known.get(c['work'], '') + flat(''.join(c['text']))
            pairs('%s on %s' % (c['work'], loc), c['text'], done.get(c['work'], []), bad)

    for loc in shloka.get('verses', []):
        if loc in page['bhagavata']:
            commentaries(loc, source)
    check_verse('', note, source, bad)
    quoted = {q['loc'] for q in shloka.get('quotes', [])} - set(shloka.get('verses', [])) - set(shlokas)
    quoted &= set(page.get('bhagavata', {}))
    if quoted != set(note.get('quoted', {})):
        bad.append('quoted verses without a study: %s; studies of verses not quoted: %s'
                   % (sorted(quoted - set(note.get('quoted', {}))), sorted(set(note.get('quoted', {})) - quoted)))
    for loc, study in note.get('quoted', {}).items():
        if loc in quoted:
            known = {'tika_vishnutirtha': source['tika_vishnutirtha'], 'footnote': source['footnote']}
            commentaries(loc, known)
            check_verse('%s, ' % loc, study, known, bad)

    def walk(x, key=''):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
        elif key == 'sutras' or (key == 'sandhi' and re.match(r'\d', x)):
            number, _, text = x.partition(' ')
            if sutra.get(number) != text:
                bad.append('sutra %s reads "%s", not "%s"' % (number, sutra.get(number), text))
        elif key.endswith('kn') or key in ('note', 'together', 'gaps'):
            if re.search(r'[\u0904-\u0963]', re.sub(r'"[^"]*"', '', x)):
                bad.append('Devanagari in Kannada prose: ' + x[:60])
            if '…' in x or 'ಇತ್ಯಾದಿ' in x:
                bad.append('shortened: ' + x[:60])
    walk(note)
    return bad


def load_pages():
    pages, shlokas = {}, set()
    for p in sorted(STUDY.glob('prakarana_*.json')):
        d = json.loads(p.read_text('utf-8'))
        for s in d['shlokas']:
            pages[s['n']] = (d, s)
            shlokas |= set(s.get('verses', []))
        if 'mangalacharana' in d:
            pages[0] = (d, {'footnotes': d['mangalacharana']['footnotes']})
    return pages, shlokas


def main(only=()):
    index = json.loads(SUTRAS.read_text('utf-8'))
    sutra = dict(zip(index['ids'], index['mula']))
    pages, shlokas = load_pages()
    total = 0
    files = [f for f in sorted((STUDY / 'notes').glob('*.json')) if not only or int(f.stem) in only]
    for f in files:
        note = json.loads(f.read_text('utf-8'))
        n = int(f.stem)
        bad = ['file name and "n" differ'] if note['n'] != n else []
        bad += check(note, *pages[n], sutra, shlokas)
        for b in bad:
            print('%s  %s' % (f.stem, b))
        total += len(bad)
    print('%d notes checked, %d problems' % (len(files), total))
    return total > 0


if __name__ == '__main__':
    sys.exit(main({int(a) for a in sys.argv[1:]}))
