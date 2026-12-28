/* ==========================================================================
 * DGE · Brahma Sutra module  v1.2.0   (page: vedanta/brahmasutra.html)
 *
 * One page per sutra, all 564: the sutra with its section (adhikarana), the
 * word study where one is prepared, every commentary held in
 * DvaitaVedantaIn/sutra_prasthana/brahma_sutra (grantha_layer_v2 layers), and
 * the works that treat the section as a whole.
 *
 * Data, all under BASE:
 *   study/index.json      the 564 sutras, their sections, and how many
 *                         passages each layer has on each (built by
 *                         tools/brahmasutra/build_study_index.py)
 *   study/<a>.<p>.json    word study, by pada. Only sutras named in
 *                         index.studied have one; the page says so for the rest.
 *   study/works.json      the section-level works and where their text is
 *   <layer>/data.json     fetched only when a reader opens that commentary
 *
 * In a study, a line that carries `src` is the commentator's own wording and
 * is shown under that commentary's name (tools/brahmasutra/check_study.py
 * proves each one is in its source). Everything else in a study is ours and
 * the page says that.
 * ========================================================================== */
(function () {
  "use strict";
  var ROOT = "../data/darshana/vedanta/dvaita/DvaitaVedantaIn/";
  var BASE = ROOT + "sutra_prasthana/brahma_sutra/";
  var PADA_AK = "../vyakarana/ashtadhyayi.html#";
  var TAGS = ["var(--k)", "var(--sk)", "var(--b)", "var(--t)", "var(--n)", "var(--mb)", "var(--vs)"];
  // Reading order: what comments on the sutra itself, then on the bhashya,
  // then on the Tattvaprakashika. Each group in the order of the lineage.
  var ORDER = ["bhashya", "tika_tantradipika", "tika_sutradipika",
    "tika_sattarkadipavali", "tika_tattvapradipika", "tika_tattvaprakashika",
    "tika_gurvarthadipika", "tika_bhavabodha", "tika_bhavadipa", "tika_abhinavacandrika",
    "tika_vakyarthavivarana", "tika_vakyarthamuktavali", "tika_vakyarthamanjari",
    "tika_tattvasubodhini", "tika_vivritti"];
  var GROUPS = { sutra: "सूत्रव्याख्याः · on the sutra", bhashya: "भाष्यव्याख्याः · on the bhashya",
    tika_tattvaprakashika: "तत्त्वप्रकाशिकाव्याख्याः · on the Tattvaprakashika" };

  var LS = {
    get: function (k, d) { try { var v = localStorage.getItem("dge.bs." + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem("dge.bs." + k, JSON.stringify(v)); } catch (e) { /* private mode */ } }
  };
  var state = {
    index: null, sutras: [], pos: {}, meta: {}, layers: {}, studies: {}, works: null, idx: 0,
    enabled: LS.get("enabled", { bhashya: true, tika_tantradipika: true, tika_tattvaprakashika: true }),
    script: LS.get("script", "devanagari"), lang: LS.get("lang", "en"), mode: LS.get("mode", "read"), font: LS.get("font", 17),
    collapsed: {}, listPada: null, pending: null
  };

  /* ---------- small helpers ---------- */
  function $(s, r) { return (r || document).querySelector(s); }
  function all(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function dev(n) { return String(n).replace(/\d/g, function (d) { return "०१२३४५६७८९"[+d]; }); }
  function undev(s) { return String(s).replace(/[०-९]/g, function (d) { return "०१२३४५६७८९".indexOf(d); }); }
  function san(t, to, from) { try { return window.Sanscript ? window.Sanscript.t(t, from || "devanagari", to) : t; } catch (e) { return t; } }
  function tl(t) { return state.script === "devanagari" ? t : san(t, state.script); }
  // Script change for text that already sits in elements: every Devanagari
  // run in it, so Latin words and digits beside it are left alone.
  function script(root) {
    if (!root || state.script === "devanagari" || !window.Sanscript) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) {
      if (/[\u0900-\u097F]/.test(n.nodeValue)) {
        n.nodeValue = n.nodeValue.replace(/[\u0900-\u097F\u200c\u200d]+/g, function (m) { return tl(m); });
      }
    }
  }
  var cache = {};
  function getJSON(u) {
    if (!cache[u]) {
      cache[u] = fetch(u).then(function (r) { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); });
      cache[u].catch(function () { delete cache[u]; });   // a failed fetch may be tried again
    }
    return cache[u];
  }
  function cur() { return state.sutras[state.idx]; }
  function layerTitle(k) { return state.meta[k] ? state.meta[k].title : k; }
  function skel() { return '<span class="dge-skel"></span><span class="dge-skel" style="width:80%"></span><span class="dge-skel" style="width:60%"></span>'; }

  /* ---------- layers ---------- */
  function loadLayer(k) {
    var L = state.layers[k];
    if (L && L.byRef) return Promise.resolve(L);
    return getJSON(BASE + k + "/data.json").then(function (d) {
      var by = {};
      (d.units || []).forEach(function (u) { (by[u.ref] = by[u.ref] || []).push(u); });
      return (state.layers[k] = { byRef: by });
    });
  }
  function count(k, row) { var i = state.meta[k] ? state.meta[k].i : -1; return i < 0 ? 0 : (row || cur()).c[i]; }

  // The bhashya's marked-up html lost the spaces of its verse lines, so words
  // ran together ("बन्धूनांतन्त्र"), while its plain text kept them. The two
  // agree letter for letter otherwise: walk both and put the spaces back.
  // Any disagreement and the html is shown as it stands.
  function respace(html, text) {
    var i = 0, out = "", h = 0, t = text || "", last = " ", m;
    while (h < html.length) {
      if (html[h] === "<") {
        m = /^<sup[^>]*>[\s\S]*?<\/sup>/.exec(html.slice(h)) || /^<[^>]*>/.exec(html.slice(h));
        if (!m) return html;
        out += m[0]; h += m[0].length; continue;
      }
      var ch = html[h], len = 1;
      if (ch === "&") {
        m = /^&(amp|lt|gt|quot|#39);/.exec(html.slice(h));
        if (m) { len = m[0].length; ch = { amp: "&", lt: "<", gt: ">", quot: '"', "#39": "'" }[m[1]]; }
      }
      if (/\s/.test(ch)) { last = " "; out += html.substr(h, len); h += len; while (i < t.length && /\s/.test(t[i])) i++; continue; }
      var gap = false;
      while (i < t.length && /[\s\ud83d\udd17]/.test(t[i])) { gap = true; i++; }
      if (gap && last !== " ") out += " ";
      if (t[i] !== ch) return html;
      out += html.substr(h, len); h += len; i++; last = ch;
    }
    return out;
  }
  function unitHTML(k, u) {
    var id = ' id="u-' + esc(k + "-" + u.id) + '"';
    if (u.kind === "heading") return '<div class="bs-unit g2-lheading"' + id + ">" + esc(u.text) + "</div>";
    var body = u.html ? respace(u.html, u.text) : esc(u.text).replace(/\n/g, "<br>");
    // "ब्रह्मसूत्रम् ३/४/१२" in the edition's citations opens that sutra here
    body = body.replace(/<span class="g2-kutra">(?:🔗\s*)?(ब्रह्मसूत्रम्)\s*([०-९]+)\/([०-९]+)\/([०-९]+)<\/span>/g, function (m, w, a, p, s) {
      var r = undev(a + "." + p + "." + s);
      return state.pos[r] === undefined ? m : '<a class="g2-kutra" href="#' + r + '">' + w + " " + a + "/" + p + "/" + s + "</a>";
    });
    var fn = (u.footnotes || []).length ? '<div class="g2-fnotes">' + u.footnotes.map(function (f, i) {
      return "<div><sup>" + (i + 1) + "</sup>" + esc(f) + "</div>"; }).join("") + "</div>" : "";
    return '<div class="bs-unit' + (u.kind === "colophon" ? " g2-colophon" : "") + '"' + id + ">" +
      (u.sutra_text ? '<div class="bs-sm">' + esc(u.sutra_text) + "</div>" : "") + body + fn + "</div>";
  }

  /* ---------- the study: quoted lines and their sources ---------- */
  function srcTitle(src) {
    var k = src.split("#")[0];
    if (state.meta[k]) return state.meta[k].title;
    var w = state.works && state.works[k];
    return w ? w.title : k;
  }
  function srcTag(src) { var i = ORDER.indexOf(src.split("#")[0]); return i < 0 ? "var(--gold)" : TAGS[i % TAGS.length]; }
  function ak(list) {
    return (list || []).map(function (r) { return '<a class="bs-ref" href="' + PADA_AK + esc(r) + '" title="Panini ' + esc(r) + '">पा. ' + esc(r) + "</a>"; }).join("");
  }
  function quote(q) {
    return '<div class="bs-q" style="--tag:' + srcTag(q.src) + '"><button class="src deva" data-src="' + esc(q.src) + '" title="Open this passage">' +
      esc(srcTitle(q.src)) + '</button><div class="q deva">' + esc(q.q) + "</div>" +
      (q.en ? '<div class="n">' + ex(q) + ak(q.sutras) + "</div>" : "") + "</div>";
  }
  function quotes(a) { return (a || []).map(quote).join(""); }
  function steps(a) {
    if (!a || !a.length) return "";
    return '<ul class="bs-steps">' + a.map(function (s) {
      return '<li><span class="deva">' + esc(s.t) + "</span>" + ak(s.sutras) +
        (s.dhatu ? '<a class="bs-ref" href="../vyakarana/dhatu.html#' + esc(s.dhatu) + '" title="This root in the Dhatupatha">धातुः ' + esc(s.dhatu) + "</a>" : "") +
        (s.unadi ? '<a class="bs-ref" href="../vyakarana/unadi.html" title="Unadi sutra ' + esc(s.unadi) + '">उणादिः ' + esc(s.unadi) + "</a>" : "") + "</li>";
    }).join("") + "</ul>";
  }
  function sec(id, t, sub, body, open) {
    return '<details class="bs-sec" id="sec-' + id + '"' + (open ? " open" : "") + '><summary><span class="t deva">' + t +
      '</span><span class="sub">' + esc(sub) + '</span></summary><div class="bs-in">' + body + "</div></details>";
  }
  function kosha(w) { return '<a class="bs-ref" href="../kosha2.html#word=' + encodeURIComponent(w) + '" title="Look this word up in the dictionaries">कोशः</a>'; }

  // Our own explanations come in English (`en`) and, where drafted, Kannada
  // (`kn`; `into_note_kn` beside `into_note`). "both" puts one under the other.
  function ex(o, f) {
    var e = o[f || "en"], k = o[f ? f + "_kn" : "kn"];
    if (!e || !k || state.lang === "en") return esc(e);
    k = '<span class="bs-kn" lang="kn">' + esc(k) + "</span>";
    return state.lang === "kn" ? k : '<span lang="en">' + esc(e) + "</span>" + k;
  }
  function langBar(d) {
    if (!d.anvaya.kn) return "";
    return '<div class="bs-lang" role="group" aria-label="Language of the explanations"><span class="bs-sm">Explanations in</span>' +
      [["en", "English"], ["kn", "ಕನ್ನಡ"], ["both", "Both"]].map(function (x) {
        return '<button data-lang="' + x[0] + '" aria-pressed="' + (state.lang === x[0]) + '">' + x[1] + "</button>"; }).join("") + "</div>";
  }

  function secPada(d) {
    var h = '<div class="bs-line deva">' + d.padaccheda.map(function (p) { return "<span>" + esc(p.w) + "</span>"; }).join('<span class="sep">।</span>') + "</div>";
    if (d.sandhi && d.sandhi.length) h += '<div class="bs-sm deva">सन्धिः: ' + d.sandhi.map(function (s) { return esc(s.t) + ak(s.sutras); }).join(" &nbsp; ") + "</div>";
    h += '<p class="bs-sm">Tap a word for its derivation and what the commentators say of it.</p>';
    d.padaccheda.forEach(function (p) {
      var b = '<div class="bs-sm deva">' + [p.kind, p.stem && "प्रातिपदिकम्: " + p.stem, p.affix].filter(Boolean).map(esc).join(" · ") + kosha(p.stem || p.w) + "</div>" + steps(p.steps);
      if (p.samasa) {
        b += '<div class="bs-h">समासः</div><div class="deva">विग्रहः: <b>' + esc(p.samasa.vigraha) + "</b> · " + esc(p.samasa.type) +
          (p.samasa.note ? " (" + esc(p.samasa.note) + ")" : "") + ak(p.samasa.sutras) + "</div>" + quotes(p.samasa.quotes);
      }
      b += quotes(p.quotes);
      (p.parts || []).forEach(function (x) {
        b += '<div class="bs-part"><span class="w deva">' + esc(x.w) + '</span><span class="k deva">' + esc(x.kind) + "</span>" + kosha(x.w) +
          '<div class="bs-en">' + ex(x) + "</div>" + steps(x.steps) + quotes(x.quotes) + "</div>";
      });
      h += '<details class="bs-word"><summary><span class="w deva">' + esc(p.w) + '</span><span class="k deva">' + esc(p.kind) +
        '</span><span class="more">open ▾</span><span class="e">' + ex(p) + "</span></summary><div>" + b + "</div></details>";
    });
    return h;
  }
  function secAnuvritti(d) {
    var h = '<div class="bs-h">From earlier sutras</div>', a = d.anuvritti;
    h += a.into.length ? a.into.map(carried).join("") : '<div class="bs-en">' + (a.into_note ? ex(a, "into_note") : "Nothing is carried in.") + "</div>";
    if ((a.onward || []).length) h += '<div class="bs-h">Onward from this sutra</div>' + a.onward.map(carried).join("");
    h += '<div class="bs-h deva">अध्याहारः <span class="bs-sm">words supplied to complete the sentence</span></div>';
    if (d.adhyahara_note) h += '<div class="bs-en">' + ex(d, "adhyahara_note") + "</div>";
    h += (d.adhyahara || []).map(function (x) {
      return '<div class="bs-limb"><span class="k deva">[' + esc(x.w) + ']<small>with ' + esc(x["with"]) + '</small></span><div class="bs-en">' + ex(x) + "</div>" + steps(x.steps) + quotes(x.quotes) + "</div>";
    }).join("");
    return h;
  }
  function carried(x) {
    var r = x.to || x.from, link = /^\d+\.\d+\.\d+$/.test(r || "") ? '<a class="bs-ref" href="#' + r + '">' + r + "</a>" : esc(r);
    return '<div class="bs-limb"><span class="k deva">' + esc(x.w) + "<small>" + esc(x.label) + " · " + (x.to ? "to " : "from ") + "</small></span><small>" + link +
      '</small><div class="bs-en">' + ex(x) + "</div>" + quotes(x.quotes) + "</div>";
  }
  function secAnvaya(d) {
    var A = d.anvaya, add = {}, any = {};
    A.tokens.forEach(function (t) { any[t.k] = 1; if (t.k === "a" || t.k === "c") add[t.w] = t.k; });
    // k: "a" supplied, "c" carried down from an earlier sutra, "s" taken out of a compound
    function mark(w, k, from) {
      return k === "c" ? '<span class="carry" title="carried down' + (from ? " from " + esc(from) : "") + '">' + esc(w) + (from ? "<sup>" + esc(from) + "</sup>" : "") + "</span>"
        : '<span class="add" title="supplied">[' + esc(w) + "]</span>";
    }
    var h = '<div class="bs-line deva">' + A.tokens.map(function (t) {
      return add[t.w] ? mark(t.w, t.k, t.from) : '<span' + (t.k === "s" ? ' class="split" title="taken out of the compound"' : "") + ">" + esc(t.w) + "</span>";
    }).join(" ") + "</div>";
    h += '<div class="bs-sm">' + [any.a && "[ ] and a dashed line mark a word that is not in the sutra but is supplied.",
      any.c && "A solid line and a small number mark a word carried down from that earlier sutra."].filter(Boolean).join(" ") + '</div><div class="bs-en">' + ex(A) + "</div>";
    if (A.rows) {
      h += '<div class="bs-h">Each word as the commentators gloss it</div><div class="bs-grid"><div class="bs-gh deva"><span></span>' +
        A.columns.map(function (c) { return "<span>" + esc(c.t) + "</span>"; }).join("") + "</div>";
      h += A.rows.map(function (r) {
        return '<div class="bs-gr deva"><div class="gw">' + (add[r.w] ? mark(r.w, add[r.w]) : esc(r.w)) + "</div>" + r.c.map(function (c, i) {
          return '<div class="bs-gc' + (c ? "" : " none") + '" data-src="' + esc(A.columns[i].t) + '">' + (c ? esc(c.q) : "–") + "</div>"; }).join("") + "</div>";
      }).join("") + "</div>";
    }
    if (A.full) h += '<div class="bs-h">The whole sentence, in their words</div>' + quotes(A.full);
    if (d.padakritya) {
      h += '<div class="bs-h deva">पदकृत्यम् <span class="bs-sm">what each word is there to rule out</span></div>' +
        d.padakritya.rows.map(function (r) { return '<div class="an-row"><div class="an-k deva"><b>' + esc(r.w) + '</b></div><div class="an-v"><span class="deva">' + esc(r.sa) + '</span> <span class="bs-sm">' + ex(r) + "</span></div></div>"; }).join("") + quotes(d.padakritya.quotes);
    }
    return h;
  }
  function secAdhikarana(d) {
    var a = d.adhikarana, h = '<div class="deva"><b>' + esc(a.name) + "</b></div>";
    h += a.limbs.map(function (l) { return '<div class="bs-limb"><span class="k deva">' + esc(l.k) + "<small>" + ex(l) + "</small></span>" + quote({ src: l.src, q: l.q }) + "</div>"; }).join("");
    if (a.verses) h += '<div class="bs-h">The section in verse</div>' + quotes(a.verses);
    if (d.shastra) {
      h += '<div class="bs-h">Its place in the whole work</div><div class="bs-en">' + ex(d.shastra) + "</div>" + d.shastra.rows.map(function (r) {
        return '<div class="bs-limb"><span class="k deva">' + esc(r.w) + "<small>" + esc(r.label) + "</small></span> " + r.to.map(function (t) { return '<a class="bs-ref" href="#' + t + '">' + t + "</a>"; }).join("") + quote({ src: r.src, q: r.q }) + "</div>";
      }).join("");
    }
    return h;
  }

  function sameSection(i) {   // the run of sutras that share this one's section
    var a = state.sutras[i].a, p = padaOf(state.sutras[i].r), lo = i, hi = i;
    function same(j) { var s = state.sutras[j]; return s && s.a === a && padaOf(s.r) === p; }
    while (same(lo - 1)) lo--; while (same(hi + 1)) hi++;
    return [lo, hi];
  }
  function padaOf(r) { return r.split(".").slice(0, 2).join("."); }
  function studyPromise(r) {
    if (state.index.studied.indexOf(r) < 0) return Promise.resolve(null);
    return Promise.all([getJSON(BASE + "study/" + padaOf(r) + ".json"), getJSON(BASE + "study/works.json")]).then(function (x) {
      state.works = x[1].works; return x[0].sutras[r] || null;
    });
  }

  /* ---------- render ---------- */
  function renderHead() {
    var s = cur(), p = s.r.split("."), run = sameSection(state.idx);
    $("#dge-crumbs").textContent = tl("अध्यायः " + dev(p[0]) + " · पादः " + dev(p[1]) + " · सूत्रम् " + dev(p[2]));
    $("#dge-hnum").textContent = s.r;
    $("#dge-hpos").textContent = "sutra " + (state.idx + 1) + " of " + state.sutras.length;
    $("#dge-hsutra").textContent = tl("ॐ " + s.t + " ॐ");
    $("#dge-hsutraIt").textContent = state.script === "iast" ? "" : san("ॐ " + s.t + " ॐ", "iast");
    var h = '<button class="bs-tag deva" id="dge-secBtn" title="See this section in the list">' + esc(tl(s.a)) + " · " +
      (run[0] === run[1] ? "one sutra" : "sutra " + (state.idx - run[0] + 1) + " of " + (run[1] - run[0] + 1)) + "</button>";
    if (run[0] > 0) h += '<button class="bs-tag" data-go="' + state.sutras[sameSection(run[0] - 1)[0]].r + '">‹ section</button>';
    if (run[1] < state.sutras.length - 1) h += '<button class="bs-tag" data-go="' + state.sutras[run[1] + 1].r + '">section ›</button>';
    if (s.sh && s.sh !== s.r) h += '<span class="bs-tag" title="The number of this sutra in the Shankara bhashya">Shankara ' + esc(s.sh) + "</span>";
    else if (!s.sh) h += '<span class="bs-tag" title="Not a separate sutra in the Shankara bhashya">No match in Shankara\'s list</span>';
    $("#dge-hmeta").innerHTML = h;
    var here = state.idx, note = (state.index.notes || []).filter(function (n) { return here >= state.pos[n.from] && here <= state.pos[n.to]; });
    $("#dge-hnotice").innerHTML = note.map(function (n) { return '<div class="bs-notice">' + esc(n.en) + "</div>"; }).join("");
    script($("#dge-hnotice"));
    [["prev", -1], ["next", 1]].forEach(function (x) {
      var o = state.sutras[state.idx + x[1]];
      ["", "Top"].forEach(function (t) {
        var b = $("#dge-" + x[0] + "Btn" + t), l = $("#dge-" + x[0] + "T" + (t ? "Top" : "")) || $("#dge-" + x[0] + "T");
        b.disabled = !o; b.style.visibility = o ? "" : "hidden"; if (l) l.textContent = o ? tl(o.t) : "";
      });
    });
    document.title = s.r + " " + s.t + " · ब्रह्मसूत्राणि · DGE";
    $("#dge-jump").value = s.r;
  }

  function renderStudy() {
    var r = cur().r, box = $("#dge-study"), rel = $("#dge-related");
    box.innerHTML = state.index.studied.indexOf(r) < 0 ? "" : '<div class="bs-sec"><div class="bs-in" style="padding-top:14px">' + skel() + "</div></div>";
    rel.innerHTML = "";
    return studyPromise(r).then(function (d) {
      if (cur().r !== r) return;
      if (!d) {
        box.innerHTML = '<div class="bs-notice">The word study of this sutra (पदच्छेदः, अन्वयः, अनुवृत्तिः) is not prepared yet. Its commentaries are below. <a href="#1.1.1">See a finished one: 1.1.1</a></div>';
      } else {
        box.innerHTML = (d.status === "unreviewed" ? '<div class="bs-notice">A line under a commentary\'s name is that commentary\'s own wording: tap the name to see it in place. The word division, grammar steps and explanations, English and Kannada, were composed for this page and no scholar has checked them yet.</div>' : "") + langBar(d) +
          sec("pada", "पदच्छेदः", "the words, their grammar and derivation", secPada(d), true) +
          sec("anvaya", "अन्वयः", "prose order, and each word as glossed", secAnvaya(d), true) +
          sec("anuvritti", "अनुवृत्तिः · अध्याहारः", "words carried over and supplied", secAnuvritti(d), true) +
          sec("adhikarana", "अधिकरणम्", "doubt, opposing view, conclusion", secAdhikarana(d), true);
        renderRelated(d, rel);
      }
      box.insertAdjacentHTML("beforeend", '<div id="dge-cites"></div>');
      script(box); script(rel);
      renderToc(!!d); renderCites();
    }).catch(function () {
      if (cur().r !== r) return;
      box.innerHTML = '<div class="bs-notice">The word study did not load. <button class="btn" data-retry="study">Try again</button></div><div id="dge-cites"></div>';
      renderToc(false); renderCites();
    });
  }
  function renderToc(hasStudy) {
    var t = (hasStudy ? [["sec-pada", "पदच्छेदः"], ["sec-anvaya", "अन्वयः"], ["sec-anuvritti", "अनुवृत्तिः"], ["sec-adhikarana", "अधिकरणम्"]] : [])
      .concat([["dge-cnSummary", "व्याख्याः"]], hasStudy ? [["dge-related", "अन्ये ग्रन्थाः"]] : []);
    $("#dge-toc").innerHTML = t.length < 2 ? "" : t.map(function (x) { return '<button class="deva" data-to="' + x[0] + '">' + esc(tl(x[1])) + "</button>"; }).join("");
  }

  // Texts the bhashya cites on this sutra, read from the edition's own
  // citation marks, so it is there for every sutra and needs no upkeep.
  function renderCites() {
    var r = cur().r;
    if (!count("bhashya")) return;
    loadLayer("bhashya").then(function (L) {
      var box = $("#dge-cites"); if (!box || cur().r !== r) return;
      var seen = {}, list = [], unknown = 0;
      (L.byRef[r] || []).forEach(function (u) {
        var re = /<span class="g2-pramana" title="([^"]*)">([\s\S]*?)<\/span>/g, m;
        while ((m = re.exec(u.html || ""))) {
          var name = m[1].split(" · ")[0].trim();
          if (!name || /अज्ञात/.test(name)) { unknown++; continue; }
          var place = (/g2-kutra">(?:🔗\s*)?[^<०-९]*([०-९][०-९\/.\-]*)/.exec(m[2]) || [])[1] || "";
          var key = name + "|" + place;
          if (!seen[key]) { seen[key] = 1; list.push({ n: name, p: place, u: u.id }); }
        }
      });
      if (!list.length) return;
      box.innerHTML = sec("cites", "प्रमाणानि", list.length + (list.length === 1 ? " text" : " texts") + " the bhashya cites here",
        '<div class="bs-cites deva">' + list.map(function (c) { return '<button data-src="bhashya#' + esc(c.u) + '">' + esc(c.n) + (c.p ? "<small>" + esc(c.p) + "</small>" : "") + "</button>"; }).join("") + "</div>" +
        (unknown ? '<p class="bs-sm">' + unknown + " more where the edition could not trace the source.</p>" : ""), state.index.studied.indexOf(r) >= 0);
      script(box);
      var toc = $("#dge-toc"), ref = toc.querySelector('[data-to="dge-cnSummary"]');
      if (ref && !toc.querySelector('[data-to="sec-cites"]')) ref.insertAdjacentHTML("beforebegin", '<button class="deva" data-to="sec-cites">' + esc(tl("प्रमाणानि")) + "</button>");
    }).catch(function () { /* the card itself reports a failed load */ });
  }

  /* Where a link into another work lands, when that work names not every sutra. */
  var OPENS = { sutra: "opens at this sutra", section: "opens at this section", pada: "does not name this sutra; opens at the pada" };
  function renderRelated(d, box) {
    if (!(d.related || []).length) return;
    var h = d.related.map(function (r) {
      var w = state.works[r.work], who = w.author || (w.note ? w.note : "");
      if (r.link) return '<a class="bs-rellink" href="../' + esc(r.link) + '"><span class="w deva">' + esc(w.title) + '</span><span class="a deva">' + esc(who) + '</span><span class="go">' + (OPENS[r.at] || "open") + ' ›</span></a>';
      var lo = Array.isArray(r.n) ? r.n[0] : r.n, hi = Array.isArray(r.n) ? r.n[1] : r.n;
      return '<details class="bs-rel" id="rel-' + esc(r.work) + '" data-work="' + esc(r.work) + '" data-lo="' + lo + '" data-hi="' + hi + '" data-n="' + lo + '"><summary><span class="w deva">' + esc(w.title) + '</span><span class="a deva">' + esc(who) + '</span></summary><div class="body"></div></details>';
    }).join("");
    box.innerHTML = sec("related", "अन्ये ग्रन्थाः", "other works on this section", h, true);
    all(".bs-rel", box).forEach(function (el) { el.addEventListener("toggle", function () { if (el.open) showRel(el); }); });
  }
  function showRel(el, n) {
    if (n !== undefined) el.dataset.n = n;
    var w = state.works[el.dataset.work], lo = +el.dataset.lo, hi = +el.dataset.hi, at = +el.dataset.n, body = $(".body", el);
    if (body.dataset.shown === String(at)) return Promise.resolve();
    body.innerHTML = skel();
    return getJSON(ROOT + w.path + "/data.json").then(function (d) {
      var it = d.items[at]; body.dataset.shown = at;
      body.innerHTML = (hi > lo ? '<div class="bs-pager"><button data-rel="-1" aria-label="previous passage"' + (at === lo ? " disabled" : "") + ">‹</button><span>passage " + (at - lo + 1) + " of " + (hi - lo + 1) + '</span><button data-rel="1" aria-label="next passage"' + (at === hi ? " disabled" : "") + ">›</button></div>" : "") +
        '<div class="bs-reltext deva">' + esc(it ? it.sanskrit_text.trim() : "") + "</div>";
      script(body);
    }).catch(function () { body.dataset.shown = ""; body.innerHTML = '<div class="bs-notice">This text did not load. <button class="btn" data-retry="rel">Try again</button></div>'; });
  }

  function renderNavigator() {
    var s = cur(), have = ORDER.filter(function (k) { return state.meta[k] && count(k, s); });
    var on = have.filter(function (k) { return state.enabled[k]; });
    $("#dge-cnSummary").innerHTML = '<span><b class="deva">' + esc(tl("व्याख्याः")) + "</b> · " + have.length + " commentaries on this sutra, " + on.length + " open. Tap to open or close.</span>";
    var h = "";
    Object.keys(GROUPS).forEach(function (g) {
      var ks = ORDER.filter(function (k) { return state.meta[k] && state.meta[k].commentary_on === g; });
      if (!ks.length) return;
      h += '<div class="bs-group deva">' + GROUPS[g] + "</div>" + ks.map(function (k) {
        var m = state.meta[k], n = count(k, s);
        return '<button class="cn-row' + (n && state.enabled[k] ? " displayed" : "") + '" role="listitem" data-c="' + k + '" aria-pressed="' + (!!(n && state.enabled[k])) + '"' + (n ? "" : " disabled") + ' style="--tag:' + srcTag(k) + '"><span class="cn-dot"></span><span class="cn-label"><span class="t deva">' + esc(m.title) + '</span><span class="sub deva">' + esc(m.author || "author not identified") + '</span></span><span class="cn-status">' +
          (n ? (n === 1 ? "1 passage" : n + " passages") : "nothing on this sutra") + "</span></button>";
      }).join("");
    });
    $("#dge-cnList").innerHTML = h;
    script($("#dge-cnList"));
  }

  function renderCards() {
    var box = $("#dge-layers"), s = cur(), ks = ORDER.filter(function (k) { return state.meta[k] && state.enabled[k] && count(k, s); });
    box.className = "dge-layers " + state.mode;
    box.innerHTML = ks.length ? ks.map(function (k) {
      var m = state.meta[k];
      return '<div class="dge-card' + (state.collapsed[k] ? " collapsed" : "") + '" id="card-' + k + '" data-c="' + k + '" style="--tag:' + srcTag(k) + '"><div class="dge-head"><span class="t deva">' + esc(m.title) + '</span><span class="who deva">' + esc(m.author || "") + '</span><button class="dge-copy" title="Copy this commentary on this sutra" aria-label="Copy">⧉</button><span class="caret">▾</span></div><div class="dge-body deva" style="font-size:' + state.font + 'px">' + skel() + "</div></div>";
    }).join("") : '<div class="dge-empty">No commentary is open. Tap one in the list above.</div>';
    script(box);
    return Promise.all(ks.map(function (k) { return fillCard(k, s.r); }));
  }
  function fillCard(k, r) {
    return loadLayer(k).then(function (L) {
      var b = $("#card-" + k + " .dge-body"); if (!b || cur().r !== r) return;
      b.innerHTML = (state.meta[k].text_status === "uncorrected_ocr" ? '<div class="bs-ocr">Read from a scan and not yet proofread against the printed book, so expect misprints.</div>' : "") +
        (L.byRef[r] || []).map(function (u) { return unitHTML(k, u); }).join("");
      script(b);
      if (typeof window.dgeScanForEntities === "function") { try { window.dgeScanForEntities(b); } catch (e) { /* linking is an extra */ } }
      settle();
    }).catch(function () {
      var b = $("#card-" + k + " .dge-body"); if (b && cur().r === r) b.innerHTML = '<div class="bs-notice">This commentary did not load. <button class="btn" data-retry="card">Try again</button></div>';
    });
  }

  // Tapping a source name opens that commentary, scrolls to the passage and
  // marks it. The passage may still be on its way, hence `pending`.
  function openSrc(src) {
    var k = src.split("#")[0], uid = src.slice(k.length + 1);
    if (state.meta[k]) {
      var r = uid.replace(/\.p\d+$/, "");
      state.pending = "u-" + k + "-" + uid;
      state.collapsed[k] = false;
      if (r !== cur().r && state.pos[r] !== undefined) { state.enabled[k] = true; LS.set("enabled", state.enabled); location.hash = r; return; }
      if (!state.enabled[k]) { state.enabled[k] = true; LS.set("enabled", state.enabled); renderNavigator(); renderCards(); } else { var c = $("#card-" + k); if (c) c.classList.remove("collapsed"); settle(); }
      return;
    }
    var el = $("#rel-" + k); if (!el) return;
    $("#sec-related").open = true; el.open = true;
    var n = +uid;
    (n >= +el.dataset.lo && n <= +el.dataset.hi ? showRel(el, n) : showRel(el)).then(function () { el.scrollIntoView({ behavior: "smooth", block: "start" }); });
  }
  function settle() {
    if (!state.pending) return;
    var el = document.getElementById(state.pending); if (!el) return;
    state.pending = null;
    all(".bs-unit.hit").forEach(function (x) { x.classList.remove("hit"); });
    el.classList.add("hit");
    el.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function render() {
    renderHead(); $("#dge-toc").innerHTML = ""; renderNavigator(); renderStudy(); renderCards();
    LS.set("last", cur().r); syncHeaderOffset();
  }

  /* ---------- moving about ---------- */
  function findRef(raw) {
    var t = undev(raw).trim().split(/[^\d]+/).filter(Boolean);
    if (!t.length || /[^\d\s.\/,\-।॥|:]/.test(undev(raw).trim())) return null;
    var r = [t[0], t[1] || "1", t[2] || "1"].map(Number).join(".");
    return state.pos[r] === undefined ? null : r;
  }
  function go(r) { if (state.pos[r] === undefined) return; if (location.hash.slice(1) === r) show(r); else location.hash = r; }
  function step(d) { var s = state.sutras[state.idx + d]; if (s) go(s.r); }
  function show(r, keep) {
    state.idx = state.pos[r]; render();
    if (!keep && !state.pending) window.scrollTo(0, 0);
  }
  function fromHash() {
    var h = decodeURIComponent(location.hash.slice(1)), m = /^(?:ref=)?([\d.]+)(?:\/([a-z_]+))?$/.exec(h);
    if (!m) return null;
    if (m[2] && state.meta[m[2]]) { state.enabled[m[2]] = true; state.pendingCard = m[2]; }
    return findRef(m[1]);
  }

  /* ---------- the list, with search ---------- */
  // Fold spellings together so "ikshati", "īkṣati" and "ईक्षति" meet, and so
  // nasals and aspirates typed loosely still find their sutra.
  function fold(t) {
    if (/[\u0900-\u097F]/.test(t)) t = san(t, "iast");
    else if (/[\u0C80-\u0CFF]/.test(t)) t = san(t, "iast", "kannada");
    else if (/[\u0C00-\u0C7F]/.test(t)) t = san(t, "iast", "telugu");
    else if (/[\u0D00-\u0D7F]/.test(t)) t = san(t, "iast", "malayalam");
    return t.toLowerCase().replace(/ḥ/g, "").replace(/[ṛṝ]/g, "ri").normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      .replace(/[^a-z]/g, "").replace(/gy|jny/g, "jn").replace(/x/g, "ks").replace(/ee/g, "i").replace(/oo/g, "u").replace(/w/g, "v")
      .replace(/([kgcjtdpbs])h/g, "$1").replace(/m/g, "n").replace(/(.)\1+/g, "$1");
  }
  function openList(padaRef) {
    state.listPada = padaRef || padaOf(cur().r);
    $("#dge-listModal").classList.add("open"); $("#dge-backdrop").classList.add("open"); document.body.classList.add("modal-open");
    renderList();
    var on = $("#dge-results .bs-row.on"); if (on) on.scrollIntoView({ block: "center" });
  }
  function closeList() { $("#dge-listModal").classList.remove("open"); $("#dge-backdrop").classList.remove("open"); document.body.classList.remove("modal-open"); }
  function renderList() {
    var raw = $("#dge-listSearch").value.trim(), ref = raw ? findRef(raw) : null, f = raw && !ref ? fold(raw) : "", rows;
    var padas = []; state.sutras.forEach(function (s) { var p = padaOf(s.r); if (padas[padas.length - 1] !== p) padas.push(p); });
    if (ref) state.listPada = padaOf(ref);
    $("#dge-padas").innerHTML = padas.map(function (p) { return '<button data-p="' + p + '"' + (!f && p === state.listPada ? ' class="on"' : "") + ">" + p + "</button>"; }).join("");
    if (f) {
      rows = state.sutras.filter(function (s) { if (s.f === undefined) s.f = fold(s.t); if (s.fa === undefined) s.fa = fold(s.a); return s.f.indexOf(f) >= 0 || s.fa.indexOf(f) >= 0; });
    } else rows = raw && !ref ? [] : state.sutras.filter(function (s) { return padaOf(s.r) === state.listPada; });
    var last = null, h = f ? '<div class="bs-sm">' + rows.length + (rows.length === 1 ? " sutra" : " sutras") + "</div>" : "";
    rows.forEach(function (s) {
      var key = padaOf(s.r) + s.a;
      if (key !== last) { h += '<div class="bs-adh deva">' + esc(s.a) + "</div>"; last = key; }
      h += '<button class="bs-row' + (s.r === (ref || cur().r) ? " on" : "") + '" data-r="' + s.r + '"><span class="n">' + s.r + '</span><span class="s deva">' + esc(s.t) + "</span>" +
        (state.index.studied.indexOf(s.r) >= 0 ? '<span class="st">word study</span>' : "") + "</button>";
    });
    if (!rows.length) h = '<div class="dge-empty">No sutra matches. Try fewer letters, or <button class="btn" id="dge-listLib">search the whole library</button></div>';
    $("#dge-results").innerHTML = h; script($("#dge-results"));
  }

  /* ---------- copying and reporting ---------- */
  function copy(text, btn) {
    var was = btn.textContent;
    function done(ok) { btn.textContent = ok ? "✓" : "✗"; setTimeout(function () { btn.textContent = was; }, 1200); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); }); else done(false);
  }
  function pageUrl(tail) { return location.href.split("#")[0] + "#" + cur().r + (tail || ""); }
  function report() {
    var s = cur(), to = window.DGE_CONTACT_EMAIL || "sanatanavidyagurukulam@gmail.com";
    location.href = "mailto:" + to + "?subject=" + encodeURIComponent("[DGE-CONTENT-GAP] brahmasutra-correction — " + s.r) + "&body=" + encodeURIComponent(
      ["Type: brahmasutra-correction", "Surface: " + s.r, "Context: " + s.t, "Page: " + pageUrl(), "Timestamp: " + new Date().toISOString(), "", "What is wrong (please describe, or paste the corrected text):", ""].join("\n"));
  }

  /* ---------- wiring ---------- */
  function syncHeaderOffset() { var h = $("header"); if (h) document.documentElement.style.setProperty("--dge-header-h", h.getBoundingClientRect().height + "px"); }
  function marks() {
    all("#dge-modeSeg button").forEach(function (b) { b.classList.toggle("on", b.dataset.m === state.mode); });
    all("#dge-scriptSeg button").forEach(function (b) { b.classList.toggle("on", b.dataset.s === state.script); });
  }
  // The site's own two themes (theme-guard.js set one before first paint).
  // body.dark only picks ashtadhyayi.css's lighter tag colours for the dark one.
  function theme(t) {
    ["vandana", "traditional"].forEach(function (x) { document.documentElement.classList.toggle("theme-" + x, x === t); });
    document.documentElement.classList.toggle("dark-mode", t === "vandana");
    document.body.classList.toggle("dark", t === "vandana");
  }
  function drawer(open) { $("#dge-menuDrawer").classList.toggle("open", open); $("#dge-backdrop").classList.toggle("open", open); }
  function setFont(d) { state.font = Math.max(13, Math.min(30, state.font + d)); LS.set("font", state.font); all("#dge-layers .dge-body").forEach(function (b) { b.style.fontSize = state.font + "px"; }); }
  function foldAll(close) {
    all(".bs-sec").forEach(function (d) { d.open = !close; });
    ORDER.forEach(function (k) { state.collapsed[k] = close; });
    all("#dge-layers .dge-card").forEach(function (c) { c.classList.toggle("collapsed", close); }); drawer(false);
  }
  function wire() {
    syncHeaderOffset(); window.addEventListener("resize", syncHeaderOffset); marks();
    theme(document.documentElement.classList.contains("theme-traditional") ? "traditional" : "vandana");
    if (LS.get("focus", false)) { document.body.classList.add("dge-focus"); $("#dge-focusBtn").setAttribute("aria-pressed", "true"); }
    [["#dge-prevBtn", -1], ["#dge-prevBtnTop", -1], ["#dge-nextBtn", 1], ["#dge-nextBtnTop", 1]].forEach(function (x) { $(x[0]).addEventListener("click", function () { step(x[1]); }); });
    $("#dge-menuBtn").addEventListener("click", function () { drawer(true); });
    $("#dge-menuClose").addEventListener("click", function () { drawer(false); });
    $("#dge-backdrop").addEventListener("click", function () { drawer(false); closeList(); });
    $("#dge-modeSeg").addEventListener("click", function (e) { var m = e.target.dataset.m; if (!m) return; state.mode = m; LS.set("mode", m); marks(); $("#dge-layers").className = "dge-layers " + m; });
    $("#dge-scriptSeg").addEventListener("click", function (e) { var s = e.target.dataset.s; if (!s) return; state.script = s; LS.set("script", s); marks(); render(); });
    $("#dge-fontDn").addEventListener("click", function () { setFont(-1); });
    $("#dge-fontUp").addEventListener("click", function () { setFont(1); });
    $("#dge-themeBtn").addEventListener("click", function () { var t = document.body.classList.contains("dark") ? "traditional" : "vandana"; theme(t); try { localStorage.setItem("app_theme", t); } catch (e) { /* private mode */ } });
    $("#dge-focusBtn").addEventListener("click", function () { var f = document.body.classList.toggle("dge-focus"); LS.set("focus", f); this.setAttribute("aria-pressed", String(f)); });
    $("#dge-expandAll").addEventListener("click", function () { foldAll(false); });
    $("#dge-collapseAll").addEventListener("click", function () { foldAll(true); });
    function library(q) { drawer(false); closeList(); if (window.DGEGlobalSearch) window.DGEGlobalSearch.open(q || ""); }
    $("#dge-menuSearchBtn").addEventListener("click", function () { library(""); });
    $("#dge-shareBtn").addEventListener("click", function () { copy("॥ ॐ " + cur().t + " ॐ ॥ (ब्रह्मसूत्रम् " + dev(cur().r) + ")\n" + pageUrl(), this); });
    $("#dge-correctBtn").addEventListener("click", report);
    $("#dge-hmeta").addEventListener("click", function (e) { var b = e.target.closest("button"); if (!b) return; if (b.dataset.go) go(b.dataset.go); else { $("#dge-listSearch").value = ""; openList(); } });
    $("#dge-toc").addEventListener("click", function (e) { var b = e.target.closest("[data-to]"), el = b && document.getElementById(b.dataset.to); if (!el) return; if (el.tagName === "DETAILS") el.open = true; window.scrollTo({ top: el.getBoundingClientRect().top + window.pageYOffset - $("header").offsetHeight - 58, behavior: "smooth" }); });
    $("#dge-cnList").addEventListener("click", function (e) {
      var row = e.target.closest(".cn-row"); if (!row || row.disabled) return;
      var k = row.dataset.c; state.enabled[k] = !state.enabled[k]; if (state.enabled[k]) state.collapsed[k] = false;
      LS.set("enabled", state.enabled); renderNavigator(); renderCards();
    });
    $("#dge-layers").addEventListener("click", function (e) {
      var card = e.target.closest(".dge-card"); if (!card) return; var k = card.dataset.c;
      if (e.target.closest(".dge-copy")) { var L = state.layers[k]; if (L && L.byRef) copy(layerTitle(k) + " · ब्रह्मसूत्रम् " + dev(cur().r) + "\n\n" + (L.byRef[cur().r] || []).map(function (u) { return u.text; }).join("\n\n") + "\n\n" + pageUrl("/" + k), e.target); return; }
      if (e.target.closest(".dge-head")) state.collapsed[k] = card.classList.toggle("collapsed");
    });
    document.addEventListener("click", function (e) {
      var g = e.target.closest("[data-lang]"); if (g) { state.lang = g.dataset.lang; LS.set("lang", state.lang); renderStudy(); return; }
      var s = e.target.closest("[data-src]"); if (s && s.tagName === "BUTTON") { openSrc(s.dataset.src); return; }
      var p = e.target.closest("[data-rel]"); if (p) { var el = p.closest(".bs-rel"); showRel(el, +el.dataset.n + +p.dataset.rel); return; }
      var t = e.target.closest("[data-retry]"); if (!t) return;
      if (t.dataset.retry === "rel") showRel(t.closest(".bs-rel")); else if (t.dataset.retry === "card") renderCards(); else renderStudy();
    });
    $("#dge-listBtn").addEventListener("click", function () { $("#dge-listSearch").value = ""; openList(); });
    $("#dge-listClose").addEventListener("click", closeList);
    $("#dge-listModal").addEventListener("click", function (e) { if (e.target === this) closeList(); });
    $("#dge-listSearch").addEventListener("input", renderList);
    $("#dge-padas").addEventListener("click", function (e) { var p = e.target.dataset.p; if (!p) return; $("#dge-listSearch").value = ""; state.listPada = p; renderList(); $("#dge-results").scrollTop = 0; });
    $("#dge-results").addEventListener("click", function (e) { if (e.target.id === "dge-listLib") return library($("#dge-listSearch").value); var b = e.target.closest("[data-r]"); if (b) { closeList(); go(b.dataset.r); } });
    var jump = $("#dge-jump"), timer;
    function jumpNow() { var r = findRef(jump.value); if (r) { jump.classList.remove("miss"); go(r); } else if (jump.value.trim()) { jump.classList.add("miss"); setTimeout(function () { jump.classList.remove("miss"); }, 1200); } }
    jump.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); clearTimeout(timer); jumpNow(); jump.blur(); } });
    jump.addEventListener("focus", function () { jump.select(); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { drawer(false); closeList(); return; }
      if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName || "") || e.ctrlKey || e.metaKey || e.altKey) return;
      if ($("#dge-listModal").classList.contains("open")) return;
      if (e.key === "ArrowRight") step(1); else if (e.key === "ArrowLeft") step(-1);
    });
    window.addEventListener("hashchange", function () { var r = fromHash(); if (r) { show(r); showCard(); } });
  }
  function showCard() {
    var k = state.pendingCard; state.pendingCard = null; if (!k) return;
    loadLayer(k).then(function () { setTimeout(function () { var c = $("#card-" + k); if (c) c.scrollIntoView({ block: "start" }); }, 150); }, function () { });
  }

  function boot() {
    getJSON(BASE + "study/index.json").then(function (ix) {
      state.index = ix; state.sutras = ix.sutras;
      // The list types some visargas as a Latin colon ("यत:"); show them as visargas.
      ix.sutras.forEach(function (s, i) { state.pos[s.r] = i; s.t = s.t.replace(/([\u0900-\u097F]):/g, "$1ः"); });
      ix.layers.forEach(function (l, i) { l.i = i; state.meta[l.slug] = l; if (ORDER.indexOf(l.slug) < 0) ORDER.push(l.slug); });
      wire();
      var r = fromHash() || LS.get("last", null); if (state.pos[r] === undefined) r = "1.1.1";
      show(r); showCard();
    }).catch(function () { $("#dge-hsutra").textContent = "The sutras did not load."; $("#dge-hsutraIt").textContent = "Check the connection and reload the page."; });
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { respace: respace, fold: fold, findRef: findRef }; return; }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
