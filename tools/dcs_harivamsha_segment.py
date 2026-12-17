#!/usr/bin/env python3
"""Reads DCS (Hellwig) CoNLL-U files of the Harivamsa and writes the sandhi/compound-split
word list.  Usage: dcs_harivamsha_segment.py <conllu_dir> <out_dir>
Output: dcs_tokens.jsonl (one sentence per line: file, sent_id, text, tokens[form,lemma,upos,feats])
        dcs_word_forms.tsv  (surface form <TAB> lemma <TAB> upos <TAB> count), the split word list."""
import sys, os, json, glob, collections
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
freq = collections.Counter(); nsent = 0
with open(os.path.join(out, 'dcs_tokens.jsonl'), 'w', encoding='utf8') as jf:
    for path in sorted(glob.glob(os.path.join(src, '**', '*.conllu'), recursive=True)):
        sent = None
        def flush():
            global nsent
            if sent and sent['tokens']:
                jf.write(json.dumps(sent, ensure_ascii=False) + '\n'); nsent += 1
        for line in open(path, encoding='utf8'):
            line = line.rstrip('\n')
            if line.startswith('#'):
                if line.startswith('# sent_id'):
                    flush(); sent = {'file': os.path.basename(path), 'sent_id': line.split('=', 1)[-1].strip(), 'text': '', 'tokens': []}
                elif line.startswith('# text') and sent is not None:
                    sent['text'] = line.split('=', 1)[-1].strip()
                continue
            if not line.strip():
                continue
            c = line.split('\t')
            if len(c) < 6 or '-' in c[0] or '.' in c[0]:
                continue
            if sent is None:
                sent = {'file': os.path.basename(path), 'sent_id': '', 'text': '', 'tokens': []}
            sent['tokens'].append({'form': c[1], 'lemma': c[2], 'upos': c[3], 'feats': c[5]})
            freq[(c[1], c[2], c[3])] += 1
        flush(); sent = None
with open(os.path.join(out, 'dcs_word_forms.tsv'), 'w', encoding='utf8') as f:
    for (form, lemma, upos), n in sorted(freq.items(), key=lambda x: (-x[1], x[0])):
        f.write(f'{form}\t{lemma}\t{upos}\t{n}\n')
print('sentences', nsent, 'distinct forms', len(freq))
