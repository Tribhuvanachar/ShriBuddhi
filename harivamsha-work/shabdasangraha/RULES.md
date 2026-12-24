# Collecting word explanations from a Sanskrit commentary

Read every unit (verse `mula` + commentary `tika`) of your input file, in order, and record the words
whose meaning the commentator teaches. Judge by meaning. Do NOT collect every pratika word.

## What to collect (field `type`)
1. `kosha` — a word explained with a dictionary quoted as authority (इत्यमरः, इति विश्वः, इति मेदिनी, इति निघण्टुः ...).
2. `artha` — a word or epithet (विशेषण) for which the commentator writes a lexical meaning or gloss that would
   hold elsewhere too: निस्त्रिंशः खड्गः, कलापिनः तूणवन्तः, कम्बुग्रीवा शङ्खवत् रेखात्रयाङ्कितग्रीवा.
3. `vyakarana` — an explicit grammatical remark on a word (dhatu, pratyaya, sutra, arsha form ...).
4. `nirukti` — an explicit derivation of a word.

## What NOT to collect
- General words: तत्र, अत्र, ततः, तदा, एवम्, इह, pronouns (अयम्, सः, तम् ...), particles.
- Meanings valid only in this episode: who a word refers to (प्रभुः = धर्मः, भर्ता = राजा, सैन्धवम् = जयद्रथम्), शेषः supplied words,
  syntax/anvaya notes, variant-reading notes, गूढार्थ / hidden double meanings, general discussion of the story.
- Plain repetition of the verse.

## Keep the case form and the order — most important
- `shabda`: the word in the SAME vibhakti/form in which it is explained. If the text explains दान्तान्, write दान्तान्, never दान्तः.
  (Only undo external sandhi with the neighbouring word where needed: मृदुरनिष्ठुरः -> shabda मृदुः, artha अनिष्ठुरः.)
- `artha`: the meaning exactly as the commentator gives it, in the same vibhakti, in the commentator's own word order.
- Often the word and its meaning are in some oblique case while the quoted kosha verse is in prathama.
  Then `shabda` and `artha` stay in the oblique case and only `kosha_quote` is prathama.
- `vakya`: the commentary's sentence for this word, copied CHARACTER FOR CHARACTER as one contiguous substring of `tika`,
  in the commentator's order, including the kosha quotation and its source name when there is one.
  Do not reorder, normalise, correct or join separate places.

## Output
JSON Lines, UTF-8, one object per collected word, in text order, only these keys:
{"adhyaya":1,"shloka":24,"type":"kosha","shabda":"सभास्तारः","artha":"सभ्यः","kosha_quote":"'सभासदः सभास्ताराः'","kosha":"अमरः","vakya":"सभास्तारः सभ्यः । 'सभासदः सभास्ताराः' इत्यमरः"}
`kosha_quote` and `kosha` are "" when no dictionary is quoted. For vyakarana / nirukti put the remark or derivation in `artha`.
A unit may give several lines or none. Precision matters more than recall; when unsure whether a gloss is episode-bound, leave it out.
Before finishing, check with a script that every `vakya` is a substring of the `tika` of its adhyaya+shloka and fix any that are not.

## Ramayana addendum (20 Dec 2026, user's instruction)
- For every word, include EVERY gloss / etymology / grammar note / kosha citation the commentary gives for it (each distinct explanation is its own row). Do not drop an explanation because another one was already taken for the same word.
- Exclude avyayas (indeclinables: ca, tu, vai, api, eva, na, iti, atha, tatra, yatha ... ) and sarvanamas (pronouns: tad, etad, idam, yad, kim, asmad, yusmad, sarva-type pronominal forms) as headwords.
- Number: first column kanda-sarga-shloka (e.g. 1-3-3,4); a unit is a commentary paragraph ending in "।। K.S.N ।।".
