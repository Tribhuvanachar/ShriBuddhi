/* Bhagavata Saroddhara reader: one shloka to a page, in the printed order.
 *
 * Reads data/Tattvavada/Itara/Bhagavata_Saroddhara/study/ (built by
 * tools/saroddhara/build_study.py) and the study notes in study/notes/NNN.json.
 *
 * URL: #17 or #2.1 is a shloka, #0 the mangalacharana; "/study" after it opens
 * the study notes. Prefs: localStorage dge.saroddhara.v1.
 */
(function () {
  "use strict";

  var SELF = (document.currentScript && document.currentScript.src) || "";
  var BASE = window.SARODDHARA_DATA_BASE ||
    (SELF ? new URL("../data", SELF).href : "../data") + "/Tattvavada/Itara/Bhagavata_Saroddhara/study/";
  var PREF_KEY = "dge.saroddhara.v1";
  var ORDER = ["tatparya_nirnaya", "tika_padaratnavali", "tika_prakashika", "tika_satyadharma", "tika_satyadharmiya"];
  var S = { index: null, n: 1, script: "kn", notes: false, fs: 1.06, pages: {}, note: {} };

  /* ---- scripts ---------------------------------------------------------- */
  var VOWELS = { "अ": "a", "आ": "ā", "इ": "i", "ई": "ī", "उ": "u", "ऊ": "ū", "ऋ": "ṛ", "ॠ": "ṝ", "ऌ": "ḷ", "ॡ": "ḹ", "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au" };
  var MATRAS = { "ा": "ā", "ि": "i", "ी": "ī", "ु": "u", "ू": "ū", "ृ": "ṛ", "ॄ": "ṝ", "ॢ": "ḷ", "ॣ": "ḹ", "े": "e", "ै": "ai", "ो": "o", "ौ": "au" };
  var CONS = { "क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ṅ", "च": "c", "छ": "ch", "ज": "j", "झ": "jh", "ञ": "ñ", "ट": "ṭ", "ठ": "ṭh", "ड": "ḍ", "ढ": "ḍh", "ण": "ṇ", "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n", "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m", "य": "y", "र": "r", "ल": "l", "व": "v", "ळ": "ḻ", "श": "ś", "ष": "ṣ", "स": "s", "ह": "h" };
  var SIGNS = { "ं": "ṃ", "ः": "ḥ", "ँ": "m̐", "ऽ": "'", "ॐ": "oṃ", "।": "|", "॥": "||" };
  var DIGITS = "०१२३४५६७८९";

  function iast(s) {
    var out = "";
    for (var i = 0; i < s.length; i++) {
      var c = s[i], n = s[i + 1];
      if (CONS[c]) {
        out += CONS[c];
        if (n === "्") i++;
        else if (MATRAS[n]) { out += MATRAS[n]; i++; }
        else out += "a";
      } else if (DIGITS.indexOf(c) >= 0) out += DIGITS.indexOf(c);
      else out += VOWELS[c] || SIGNS[c] || c;
    }
    return out;
  }
  // Kannada stands 0x380 above Devanagari; danda and om are shared.
  function kannada(s) {
    return s.replace(/[\u0901-\u0903\u0905-\u090c\u090f\u0910\u0913-\u0928\u092a-\u0930\u0932\u0933\u0935-\u0939\u093c-\u0944\u0947\u0948\u094b-\u094d\u0960-\u0963\u0966-\u096f]/g,
      function (c) { return String.fromCharCode(c.charCodeAt(0) + 0x380); });
  }
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }
  function tr(s) {
    s = String(s == null ? "" : s).replace(/ (?=[।॥])/g, "\u00a0"); // a danda stays on its word's line
    return esc(S.script === "kn" ? kannada(s) : S.script === "iast" ? iast(s) : s);
  }
  // Latin digits as the chosen script writes them
  function num(s) {
    s = String(s);
    return S.script === "iast" ? tr(s) : tr(s.replace(/[0-9]/g, function (d) { return DIGITS[+d]; }));
  }
  // Kannada prose; Sanskrit quoted in it follows the reader's script
  function kn(s) {
    return String(s).split(/([\u0900-\u097f]+)/).map(function (part, i) { return i % 2 ? tr(part) : esc(part); }).join("");
  }

  /* ---- data ------------------------------------------------------------- */
  function getJSON(name) {
    return fetch(BASE + name, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(name + " " + r.status);
      return r.json();
    });
  }
  function pad(n, w) { return ("00" + n).slice(-w); }
  function prakaranaOf(n) {
    return S.index.prakaranas.filter(function (p) { return (n || 1) >= p.first && (n || 1) <= p.last; })[0];
  }
  function loadPage(p) {
    return S.pages[p] || (S.pages[p] = getJSON("prakarana_" + pad(p, 2) + ".json").catch(function (e) { delete S.pages[p]; throw e; }));
  }
  function loadNote(n) {
    if (S.index.notes.indexOf(n) < 0) return Promise.resolve(null);
    return S.note[n] || (S.note[n] = getJSON("notes/" + pad(n, 3) + ".json").catch(function (e) { delete S.note[n]; throw e; }));
  }

  /* ---- pieces ----------------------------------------------------------- */
  function workName(w) {
    if (w === "tika_vishnutirtha") return "श्रीविष्णुतीर्थीया टीका";
    if (w === "footnote") return "मुद्रिता टिप्पणी";
    return S.index.works[w].name;
  }
  function card(title, body, cls, small) {
    return '<div class="card ' + (cls || "") + '"><h2>' + title + (small ? "<small>" + small + "</small>" : "") + "</h2>" + body + "</div>";
  }
  function marks(text, id) {
    return text.split(/\[\[(\d+)\]\]/).map(function (x, i) {
      return i % 2 ? '<a class="mark" href="#" data-foot="' + id + x + '">' + num(x) + "</a>" : tr(x);
    }).join("");
  }
  // the compounds of one commentary sentence, taken apart
  function samasas(list) {
    if (!list || !list.length) return "";
    return '<div class="samasa"><b>' + tr("विग्रहवाक्यानि") + "</b> <small>" + kn("ಇಲ್ಲಿ ಬಿಡಿಸಿದ್ದು, ವ್ಯಾಖ್ಯಾನಕಾರರ ಮಾತಲ್ಲ") + "</small>" + list.map(function (c) {
      return "<div><b>" + tr(c.sa) + "</b>" + c.steps.map(function (x) { return "<div>" + tr(x[0]) + " <i>" + tr(x[1]) + "</i></div>"; }).join("") +
        "<div>" + kn(c.kn) + "</div>" + sutras(c.sutras) + "</div>";
    }).join("") + "</div>";
  }
  // sentences of a commentary: one paragraph, or each with its Kannada under it
  function lines(text, note, id, after) {
    var open = S.notes && note;
    var out = "", run = [];
    function flush() { if (run.length) out += "<p>" + run.join(" ") + "</p>"; run = []; }
    text.forEach(function (t, i) {
      if (open) out += '<p class="said-line">' + marks(t, id) + '</p><div class="explained">' + kn(note[i] ? note[i][1] : "") + samasas(note[i] && note[i][2]) + "</div>";
      else run.push(marks(t, id));
      var extra = after && after(i);
      if (extra) { flush(); out += extra; }
    });
    flush();
    return out;
  }
  function verse(text) {
    var parts = Array.isArray(text) ? text : text.replace(/([।॥])\s*(?=\S)/g, "$1\n").split("\n");
    return '<div class="shloka">' + parts.map(function (l) { return "<span>" + marks(l, "f") + "</span>"; }).join("") + "</div>";
  }
  function sutras(list) {
    return (list || []).map(function (s) {
      var i = s.indexOf(" ");
      return '<span class="sutra">' + num(s.slice(0, i)) + " " + tr(s.slice(i + 1)) + "</span>";
    }).join("");
  }
  function commentaries(page, loc, note, open) {
    var v = page.bhagavata[loc];
    if (!v) return "<p class='quiet'>" + kn("ಈ ಶ್ಲೋಕವು ಈ ಸಂಗ್ರಹದ ಮಾಧ್ವ ಭಾಗವತ ಪಾಠದಲ್ಲಿ ಸಿಗಲಿಲ್ಲ.") + "</p>";
    var have = v.commentaries.slice().sort(function (a, b) { return ORDER.indexOf(a.work) - ORDER.indexOf(b.work); });
    var out = have.map(function (c) {
      return '<details class="work"' + (open ? " open" : "") + "><summary>" + tr(workName(c.work)) + "<small>" + tr(S.index.works[c.work].author) + "</small></summary>" +
        lines(c.text, note && note.commentaries && note.commentaries[loc] && note.commentaries[loc][c.work], "") + "</details>";
    }).join("");
    var names = have.map(function (c) { return workName(c.work); });
    var none = ORDER.map(workName).filter(function (w, i, a) { return names.indexOf(w) < 0 && a.indexOf(w) === i; })
      .filter(function (w) { return !(/^सत्यधर्म/.test(w) && names.some(function (x) { return /^सत्यधर्म/.test(x); })); });
    if (none.filter(function (w) { return /^सत्यधर्म/.test(w); }).length > 1) none = none.filter(function (w) { return w !== workName("tika_satyadharma"); });
    if (none.length) out += '<p class="quiet">' + kn("ಈ ಶ್ಲೋಕಕ್ಕೆ ಈ ಸಂಗ್ರಹದಲ್ಲಿ ಸಿಗದ ವ್ಯಾಖ್ಯಾನ: ") + none.map(tr).join(", ") + "</p>";
    return out;
  }
  // where a supplied word comes from
  function from(source) { return source === "own" ? kn("ಇಲ್ಲಿ ಸೇರಿಸಿದ್ದು") : tr(workName(source)); }
  function wordCard(w, source) {
    var out = '<div class="word"><div class="pada">' + (w.adhyahara ? "[" + tr(w.pada) + "] <small>" + tr("अध्याहारः") + " · " + from(source) + "</small>" : tr(w.pada)) + "</div>";
    out += '<div class="sense">' + kn(w.kn) + "</div>";
    out += '<div class="tags">' + w.rupa.map(function (r) { return "<span>" + (/^\d/.test(r) ? num(r) : tr(r)) + "</span>"; }).join("") + "</div>";
    if (w.rupa_kn) out += '<p class="quiet">' + kn(w.rupa_kn) + "</p>";
    out += sutras(w.sutras);
    if (w.vigraha && w.vigraha.length) out += "<h4>" + tr("विग्रहवाक्यम्") + "</h4>" + w.vigraha.map(function (v) {
      return '<div class="item"><div>' + tr(v.sa) + "</div><div>" + tr(v.name) + (v.work ? ' <span class="from">' + tr(workName(v.work)) + "</span>" : "") + "</div><div>" + kn(v.kn) + "</div>" + sutras(v.sutras) + "</div>";
    }).join("");
    if (w.parts && w.parts.length) out += "<h4>" + tr("व्युत्पत्तिः") + "</h4>" + w.parts.map(function (p) {
      return '<div class="item"><div><b>' + tr(p.sa) + "</b>: " + kn(p.kn) + "</div>" +
        [["धातुः", p.dhatu], ["प्रकृतिः", p.prakriti], ["प्रत्ययः", p.pratyaya]].map(function (x) { return x[1] ? "<div>" + tr(x[0]) + ": " + tr(x[1]) + "</div>" : ""; }).join("") +
        (p.note ? "<div>" + kn(p.note) + "</div>" : "") + sutras(p.sutras) + "</div>";
    }).join("");
    if (w.said && w.said.length) out += "<h4>" + tr("व्याख्यानेषु") + "</h4>" + w.said.map(function (s) {
      return '<div class="item"><div class="from">' + tr(workName(s.work)) + "</div><div>" + tr(s.sa) + "</div><div>" + kn(s.kn) + "</div></div>";
    }).join("");
    if (w.together) out += "<h4>" + kn("ಒಟ್ಟು ಅರ್ಥ") + "</h4><div>" + kn(w.together) + "</div>";
    return out + "</div>";
  }
  // padaccheda, anvaya and the words of one verse, the shloka's own or a quoted one
  function study(note) {
    var added = note.anvaya.filter(function (a) { return a[1]; }), source = {};
    added.forEach(function (a) { source[a[0]] = a[1]; });
    var a = "<h3>" + tr("पदच्छेदः") + "</h3><p>" + tr(note.padaccheda) + "</p>";
    if (note.sandhi) a += "<h3>" + tr("सन्धिः") + "</h3>" + note.sandhi.map(function (s) { return "<p>" + tr(s[0]) + " = " + tr(s[1]) + (s[2] ? sutras([s[2]]) : "") + "</p>"; }).join("");
    if (note.chandas) a += "<h3>" + tr("छन्दः") + "</h3><p>" + tr(note.chandas) + "</p>";
    if (note.reading_kn) a += '<p class="quiet">' + kn(note.reading_kn) + "</p>";
    a += "<h3>" + tr("सरलान्वयः") + "</h3><p class='anvaya'>" + tr(note.anvaya_simple) + "</p>";
    if (added.length) {
      a += "<h3>" + tr("अध्याहारसहितः अन्वयः") + "</h3><p class='anvaya'>" + note.anvaya.map(function (x) { return x[1] ? '<span class="added">[' + tr(x[0]) + "]</span>" : tr(x[0]); }).join(" ") + "</p>";
      a += '<p class="quiet">' + added.map(function (x) { return "[" + tr(x[0]) + "] " + from(x[1]); }).join(" · ") + "</p>";
    }
    a += "<h3>" + tr("तात्पर्यम्") + "</h3><p>" + kn(note.meaning_kn) + "</p>";
    return card("✦ " + tr("पदच्छेदः अन्वयश्च"), a, "ai") +
      card("✦ " + tr("प्रतिपदार्थः"), note.words.map(function (w) { return wordCard(w, source[w.pada]); }).join(""), "ai",
        kn("ಅನ್ವಯದ ಕ್ರಮದಲ್ಲಿ. ವ್ಯಾಖ್ಯಾನದ ಹೆಸರಿಲ್ಲದ ವಿಗ್ರಹ, ಧಾತು ಮತ್ತು ಪ್ರತ್ಯಯಗಳನ್ನು ವ್ಯಾಕರಣದ ಪ್ರಕಾರ ಇಲ್ಲಿ ಬಿಡಿಸಿದೆ. ಅವು ವ್ಯಾಖ್ಯಾನಕಾರರ ಮಾತಲ್ಲ."));
  }
  function closing(note) {
    var out = "";
    if (note.pramana && note.pramana.length) out += card("✦ " + tr("प्रमाणवचनानि"), note.pramana.map(function (p) {
      return '<div class="word"><div>' + tr(p.sa) + '</div><div class="from">' + num(p.ref) + "</div><div>" + kn(p.kn) + "</div></div>";
    }).join(""), "ai");
    out += card("✦ " + tr("सारांशः"), note.summary_kn.map(function (p) { return "<p>" + kn(p) + "</p>"; }).join("") +
      (note.gaps || []).map(function (g) { return '<p class="quiet">' + kn(g) + "</p>"; }).join(""), "ai");
    return out;
  }
  function footnotes(x, note) {
    return (x.footnotes || []).map(function (f, i) {
      return '<div class="foot" id="foot-f' + (i + 1) + '"><b>' + num(i + 1) + "</b> <span class='quiet'>" + tr("मुद्रिता टिप्पणी") +
        (f.mark_not_seen ? ", " + kn("ಯಾವ ಪದಕ್ಕೆ ಎಂಬ ಗುರುತು ಓದಲು ಸಿಕ್ಕಿಲ್ಲ") : "") + "</span>" + lines(f.text, note && note.footnotes && note.footnotes[i], "") + "</div>";
    }).join("");
  }

  /* ---- the page --------------------------------------------------------- */
  function drawMangala(page, note) {
    var m = page.mangalacharana;
    var out = card(tr("मङ्गलाचरणम्"), m.heading.map(function (h) { return '<p style="text-align:center">' + tr(h) + "</p>"; }).join("") + verse(m.text) + footnotes(m, null).replace(/^$/, "") , "", kn("ಮುದ್ರಿತ ಪುಟ ") + num(m.page - 98));
    if (!S.notes || !note) return out;
    out = card(tr("मङ्गलाचरणम्"), m.heading.map(function (h) { return '<p style="text-align:center">' + tr(h) + "</p>"; }).join("") + verse(m.text) + footnotes(m, note), "", kn("ಮುದ್ರಿತ ಪುಟ ") + num(m.page - 98));
    return out.replace(/<div class="foot"/, "</div>" + study(note).replace(/\$/g, "$$$$") + '<div class="card"><div class="foot"') + closing(note);
  }
  function drawShloka(page, x, note) {
    var p = S.index.prakaranas[page.n - 1], out = "", loc = x.loc || x.printed_ref;
    var head = '<div class="where"><b>' + num(x.n) + "</b><span>" + tr(p.title) + " " + num(x.no) + "</span>" +
      (loc ? "<span>" + tr("भागवतम्") + " " + num(loc) + "</span>" : "") + "<span>" + kn("ಮುದ್ರಿತ ಪುಟ ") + num(x.page - 98) + "</span></div>";
    var said = [];
    if (x.printed_ref && x.loc && x.printed_ref !== x.loc) said.push(kn("ಮುದ್ರಣದಲ್ಲಿ ಕೊಟ್ಟ ಸ್ಥಾನ ") + num(x.printed_ref) + kn(". ಈ ಸಂಗ್ರಹದ ಭಾಗವತದಲ್ಲಿ ಇದೇ ಶ್ಲೋಕ ") + num(x.loc) + kn(" ಆಗಿದೆ."));
    if (!x.printed_ref) said.push(kn("ಮುದ್ರಣದಲ್ಲಿ ಈ ಶ್ಲೋಕದ ಭಾಗವತಸ್ಥಾನವನ್ನು ಕೊಟ್ಟಿಲ್ಲ."));
    if (x.other_text) said.push(kn("ಈ ಶ್ಲೋಕವು ಈ ಸಂಗ್ರಹದ ಮಾಧ್ವ ಭಾಗವತ ಪಾಠದಲ್ಲಿ ಸಿಗಲಿಲ್ಲ.") + (x.in_tika ? kn(" ವ್ಯಾಖ್ಯಾನಕಾರರು ಇದನ್ನು ") + num(x.in_tika) + kn(" ಎಂಬಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಿದ್ದಾರೆ.") : ""));
    if (page.n === 1 && x.n <= 2) said.push(kn("ಮುದ್ರಣದಲ್ಲಿ ಮೊದಲ ಪ್ರಕರಣದ ಶೀರ್ಷಿಕೆಯು ಎರಡನೆಯ ಶ್ಲೋಕದ ನಂತರ ಬರುತ್ತದೆ."));
    out += '<div class="card">' + head + verse(x.mula) + (x.end_mula ? "<p class='quiet'>" + tr(x.end_mula) + "</p>" : "") + said.map(function (s) { return '<p class="quiet">' + s + "</p>"; }).join("") + "</div>";
    if (S.notes && !note) out += '<div class="card ai"><p>' + kn("ಈ ಶ್ಲೋಕದ ಅಧ್ಯಯನ ಟಿಪ್ಪಣಿ ಇನ್ನೂ ಬರೆದಿಲ್ಲ.") + "</p></div>";
    if (S.notes && note) out += study(note);

    var quotes = x.quotes || [], seen = {};
    var tika = lines(x.tika || [], note && note.tika, "f", function (i) {
      return quotes.filter(function (q) { return q.after === i; }).map(function (q) {
        var v = page.bhagavata[q.loc], sub = note && note.quoted && note.quoted[q.loc];
        if (seen[q.loc]) return "";
        seen[q.loc] = 1;
        var own = S.index.shlokas.filter(function (s) { return s.loc === q.loc; })[0];
        return '<details class="quoted"><summary>' + kn("ಇಲ್ಲಿ ಉದ್ಧರಿಸಿದ ಭಾಗವತಶ್ಲೋಕ ") + num(q.loc) + '</summary><div class="in">' + (v ? verse(v.mula) : "") +
          (own && own.n !== x.n ? '<p class="quiet">' + kn("ಇದು ಈ ಗ್ರಂಥದ್ದೇ ಶ್ಲೋಕ: ") + '<a href="#' + own.n + '">' + num(own.n) + " (" + num(own.no) + ")</a></p>" : "") +
          (S.notes && sub ? study(sub) : "") + commentaries(page, q.loc, note, false) + "</div></details>";
      }).join("");
    });
    if (x.tika_covers) tika = '<p class="quiet">' + kn("ಈ ವ್ಯಾಖ್ಯಾನವು ಈ ಶ್ಲೋಕಗಳಿಗೆ ಒಟ್ಟಿಗೆ ಇದೆ: ") + [].concat(x.tika_covers).map(num).join(", ") + "</p>" + tika;
    if (!(x.tika || []).length) tika += '<p class="quiet">' + kn("ಈ ಶ್ಲೋಕಕ್ಕೆ ಮುದ್ರಣದಲ್ಲಿ ಪ್ರತ್ಯೇಕ ವ್ಯಾಖ್ಯಾನವಿಲ್ಲ.") + "</p>";
    out += card(tr("श्रीविष्णुतीर्थीया टीका"), tika + footnotes(x, note) + (x.end_tika ? "<p class='quiet'>" + tr(x.end_tika) + "</p>" : ""), "",
      S.notes && note ? kn("ಪ್ರತಿ ವಾಕ್ಯದ ಕೆಳಗೆ ಅದರ ಕನ್ನಡ ವಿವರಣೆ ಮತ್ತು ಸಮಾಸಗಳ ವಿಗ್ರಹ (✦) ಇದೆ. ಮೂಲಶ್ಲೋಕದ ಪದಗಳ ವಿಗ್ರಹ ಮೇಲಿನ ಪ್ರತಿಪದಾರ್ಥದಲ್ಲಿದೆ.") : "");
    (x.verses || []).forEach(function (l) {
      var many = x.verses.length > 1, v = page.bhagavata[l];
      out += card(tr("अन्यानि व्याख्यानानि") + " · " + tr("भागवतम्") + " " + num(l), (many && v ? verse(v.mula) : "") + commentaries(page, l, note, true));
    });
    if (S.notes && note) out += closing(note);
    var text = "";
    if (x.variants) text += "<h3>" + kn("ಪಾಠಭೇದ") + '</h3><div class="diff"><b>' + kn("ಸಾರೋದ್ಧಾರದ ಮುದ್ರಣ") + "</b><b>" + kn("ಈ ಸಂಗ್ರಹದ ಭಾಗವತ") + "</b>" + x.variants.map(function (v) { return "<span>" + (v[0] ? tr(v[0]) : "–") + "</span><span>" + (v[1] ? tr(v[1]) : "–") + "</span>"; }).join("") + "</div>";
    if (x.doubtful) text += "<h3>" + kn("ಮುದ್ರಿತ ಪುಟದಲ್ಲಿ ಮತ್ತೆ ನೋಡಬೇಕಾದ ಪದ") + "</h3><p>" + x.doubtful.map(tr).join(", ") + "</p>";
    if (text) out += card(kn("ಪಾಠದ ವಿವರ"), text);
    return out;
  }

  function draw(keep) {
    var n = S.n, p = prakaranaOf(n);
    pickers(p);
    Promise.all([loadPage(p.n), loadNote(n)]).then(function (r) {
      if (n !== S.n) return;
      document.getElementById("page").innerHTML = n === 0 ? drawMangala(r[0], r[1]) : drawShloka(r[0], r[0].shlokas[n - p.first], r[1]);
      if (!keep) window.scrollTo(0, 0);
    }).catch(function (e) {
      if (window.console) console.error(e);
      document.getElementById("page").innerHTML = '<div class="empty">' + kn("ಈ ಪುಟ ತೆರೆಯಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.") + "</div>";
    });
  }
  function pickers(p) {
    var a = document.getElementById("prakaranaSel"), b = document.getElementById("shlokaSel"), last = S.index.shlokas.length;
    a.innerHTML = '<option value="0">' + tr("मङ्गलाचरणम्") + "</option>" + S.index.prakaranas.map(function (q) { return '<option value="' + q.first + '">' + num(q.n) + " " + tr(q.title) + "</option>"; }).join("");
    a.value = S.n === 0 ? 0 : p.first;
    b.innerHTML = S.n === 0 ? "<option>–</option>" : S.index.shlokas.slice(p.first - 1, p.last).map(function (s) {
      return '<option value="' + s.n + '">' + num(s.n) + " (" + num(s.no) + ") " + tr(s.first.split(" ").slice(0, 3).join(" ")) + "</option>";
    }).join("");
    if (S.n) b.value = S.n;
    b.disabled = S.n === 0;
    document.getElementById("unitNow").textContent = S.n === 0 ? "" : S.n + " / " + last;
    document.getElementById("prev").disabled = S.n === 0;
    document.getElementById("next").disabled = S.n === last;
    var t = document.getElementById("notes");
    t.setAttribute("aria-pressed", S.notes);
    t.textContent = S.notes ? "✦ AI ಅಧ್ಯಯನ ಟಿಪ್ಪಣಿ ತೋರಿಸಿದೆ. ಮುಚ್ಚಲು ಒತ್ತಿ" : "✦ AI ಅಧ್ಯಯನ ಟಿಪ್ಪಣಿ ತೋರಿಸಿ: ಅನ್ವಯ, ಪ್ರತಿಪದಾರ್ಥ, ವಾಕ್ಯವಾಕ್ಯದ ಕನ್ನಡ";
    document.querySelectorAll("[data-script]").forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.script === S.script); });
  }

  /* ---- moving about ----------------------------------------------------- */
  function parse(text) {
    var m = /^#?\s*(\d+)(?:\.(\d+))?(\/study)?$/.exec(text || "");
    if (!m) return null;
    var n = +m[1];
    if (m[2]) {
      var hit = S.index.shlokas.filter(function (s) { return s.no === m[1] + "." + m[2]; })[0];
      if (!hit) return null;
      n = hit.n;
    }
    return n <= S.index.shlokas.length ? { n: n, study: !!m[3] } : null;
  }
  function go(n) { location.hash = "#" + n; }
  function step(d) { var n = S.n + d; if (n >= 0 && n <= S.index.shlokas.length) go(n); }
  function read() {
    var h = parse(decodeURIComponent(location.hash));
    if (h) { S.n = h.n; if (h.study) S.notes = true; }
    draw();
  }
  function save() {
    document.documentElement.style.setProperty("--fs", S.fs + "rem");
    try { localStorage.setItem(PREF_KEY, JSON.stringify({ script: S.script, notes: S.notes, fs: S.fs, theme: document.documentElement.dataset.theme })); } catch (e) {}
  }
  function on(id, ev, f) { document.getElementById(id).addEventListener(ev, f); }

  try {
    var pref = JSON.parse(localStorage.getItem(PREF_KEY) || "{}");
    if (/^(kn|deva|iast)$/.test(pref.script)) S.script = pref.script;
    S.notes = pref.notes === true;
    if (pref.fs > 0.7 && pref.fs < 2) S.fs = pref.fs;
    document.documentElement.dataset.theme = pref.theme === "dark" ? "dark" : "light";
  } catch (e) {}
  document.documentElement.style.setProperty("--fs", S.fs + "rem");

  document.querySelectorAll("[data-script]").forEach(function (b) {
    b.addEventListener("click", function () { S.script = b.dataset.script; save(); draw(true); });
  });
  on("notes", "click", function () { S.notes = !S.notes; save(); draw(true); });
  on("theme", "click", function () { var d = document.documentElement.dataset; d.theme = d.theme === "dark" ? "light" : "dark"; save(); });
  on("smaller", "click", function () { S.fs = Math.max(0.8, +(S.fs - 0.08).toFixed(2)); save(); });
  on("bigger", "click", function () { S.fs = Math.min(1.8, +(S.fs + 0.08).toFixed(2)); save(); });
  on("prev", "click", function () { step(-1); });
  on("next", "click", function () { step(1); });
  on("prakaranaSel", "change", function () { go(this.value); });
  on("shlokaSel", "change", function () { go(this.value); });
  on("jumpForm", "submit", function (ev) {
    ev.preventDefault();
    var box = document.getElementById("jumpInput"), h = parse(box.value.trim());
    if (h) { box.value = ""; box.blur(); go(h.n); }
  });
  on("page", "click", function (ev) {
    var a = ev.target.closest && ev.target.closest("[data-foot]");
    if (!a) return;
    ev.preventDefault();
    var f = document.getElementById("foot-" + a.dataset.foot);
    if (f) f.scrollIntoView({ block: "center" });
  });
  document.addEventListener("keydown", function (ev) {
    if (/input|select|textarea/i.test(ev.target.tagName || "")) return;
    if (ev.key === "ArrowLeft") step(-1);
    if (ev.key === "ArrowRight") step(1);
  });
  window.addEventListener("hashchange", function () { if (S.index) read(); });

  getJSON("index.json").then(function (d) { S.index = d; read(); }).catch(function () {
    document.getElementById("page").innerHTML = '<div class="empty">ಈ ಪುಟ ತೆರೆಯಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.</div>';
  });
})();
