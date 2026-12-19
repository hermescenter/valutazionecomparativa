/* Cruscotto delle valutazioni comparative: legge i dati inseriti nella pagina (analisi.json, requisiti.json),
   applica le revisioni umane, disegna la tabella e la scheda del documento (#d=<sha256 abbreviato>). Nessuna risorsa esterna. */
(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("vc-dati").textContent);
  var REQ = JSON.parse(document.getElementById("vc-req").textContent).requisiti;
  var R = {}; REQ.forEach(function (r) { R[r.id] = r; });
  var FORMALE = {conforme: "conforme", non_conforme: "non conforme", non_determinabile: "non determinabile"};
  var MERITO = {alto: "alto", medio: "medio", basso: "basso", non_determinabile: "non determinabile"};
  var COMPLETEZZA = {valutazione_nel_documento: "valutazione nel documento", valutazione_in_altro_atto: "valutazione in altro atto",
    modulo_d_ordine: "modulo d'ordine", documento_parziale: "documento parziale", non_pertinente_o_illeggibile: "non pertinente o illeggibile"};
  var FASI = {esigenze: "1. Esigenze", riuso_open_source: "2. Riuso e open source", scelta: "3. Scelta motivata"};
  var SFORZO = {assente: "assente", sommario: "sommario", descritto: "descritto", documentato: "documentato", non_applicabile: "non si applica"};
  var SIGLA = {assente: "0", sommario: "S", descritto: "D", documentato: "✓", non_applicabile: "–"};
  var SCELTA = {riuso: "riuso", open_source: "open source", proprietario: "proprietario", sviluppo_ex_novo: "sviluppo ex novo", misto: "misto", non_indicata: "non indicata"};
  var TIPO = {valutazione_autonoma: "valutazione autonoma", determina_con_valutazione: "determina con valutazione", determina_senza_valutazione: "determina senza valutazione",
    determina_con_rinvio: "determina con rinvio a una valutazione", ordinativo_convenzione: "ordinativo di convenzione", affidamento_in_house: "affidamento in house",
    atto_successivo: "atto successivo", relazione_parziale: "relazione parziale", altro: "altro"};
  var MOTIVI_REV = {testo_incompleto_o_ocr: "testo incompleto o letto con OCR", allegato_mancante: "manca un allegato citato", tipo_documento_incerto: "tipo di documento incerto",
    esito_vicino_alla_soglia: "vicino a una soglia", data_incerta: "data incerta", possibili_istruzioni_nel_documento: "possibili istruzioni rivolte all'analisi nel testo",
    affermazioni_da_verificare: "affermazioni da verificare"};
  var PRES = {presente: "presente", parziale: "parziale", assente: "assente", non_applicabile: "non si applica"};
  // requisiti di ogni fase e requisiti chiave (come in strumenti/analisi_llm.py e in requisiti.html)
  var MEMBRI = {esigenze: ["B1", "B4", "B5"], riuso_open_source: ["C2", "C3", "C4", "D1", "D3", "D4", "D6"],
    scelta: ["A3", "E1", "E2", "E3", "F1", "F2", "F3", "F6", "G1"]};
  var CHIAVE = {esigenze: "B1 e B4 (niente marchi senza motivazione)", riuso_open_source: "C2 e, se si applica, D1", scelta: "A3 e, se si applica, E1"};
  var FASE_DI = {}; Object.keys(MEMBRI).forEach(function (k) { MEMBRI[k].forEach(function (id) { FASE_DI[id] = k; }); });
  var QUAL = {0: "nulla, oppure solo formula di rito, copia della norma o autodichiarazione", 1: "dichiarato senza elementi verificabili",
    2: "fatti specifici del caso (nomi, cifre, link), ma incompleti", 3: "completo e verificabile da un terzo"};
  var SFORZO_SPIEGA = {assente: "la fase manca o è solo di rito (media sotto 0,5)", sommario: "dichiarata senza elementi verificabili (media da 0,5 a meno di 1,5)",
    descritto: "fatti specifici del caso, ma incompleti (media da 1,5 a meno di 2,5)", documentato: "completa e verificabile da un terzo (media da 2,5)",
    non_applicabile: "nessun requisito chiave della fase si applica (per esempio un atto anteriore alle Linee guida)"};
  var SCELTA_SPIEGA = {riuso: "software di un'altra PA, preso dal catalogo Developers Italia", open_source: "software con licenza approvata OSI",
    proprietario: "software con licenza proprietaria o servizio cloud proprietario", sviluppo_ex_novo: "software sviluppato per l'ente",
    misto: "combinazione di più soluzioni", non_indicata: "il documento non dice che cosa sceglie"};
  var COMPL_SPIEGA = {valutazione_nel_documento: "il documento contiene la valutazione, anche in poche righe, oppure avrebbe dovuto contenerla",
    valutazione_in_altro_atto: "il documento rinvia a una valutazione identificata (almeno due fra titolo o numero, data, ufficio) che non è nel testo",
    modulo_d_ordine: "è un modulo d'ordine, per esempio un ordinativo Consip", documento_parziale: "è parziale per sua natura, per esempio solo la ricerca nel catalogo",
    non_pertinente_o_illeggibile: "non riguarda l'acquisto di software o il testo non si legge"};
  var TIP = {
    documento: "Ente e titolo del documento. Clic sul nome per aprire la scheda: citazioni, note, fasi e pulsante per segnalare un errore.",
    scelta: "Che cosa sceglie il documento: riuso (software di un'altra PA), open source, proprietario, sviluppo ex novo, misto o non indicata. Per un rinnovo è la categoria del software rinnovato.",
    formale: "Ci sono le tre fasi delle Linee guida AgID, anche scritte in modo sommario? 1 esigenze, 2 riuso e open source, 3 scelta motivata.\nConforme: tutte e tre. Non conforme: ne manca almeno una. Non determinabile: la valutazione non è nel documento (per esempio rinvia a un altro atto).\nUsa solo requisiti di legge.",
    merito: "Quanto la scelta privilegia davvero riuso e open source, con ricerche e confronti verificabili.\nParte dall'indice di qualità (alto da 0,67, medio da 0,34, altrimenti basso); sale di un livello se si sceglie riuso od open source; al massimo medio se un requisito essenziale ⛔ è a zero; basso se si sceglie il proprietario senza traccia della ricerca.\nUsa anche i requisiti del progetto: non è un giudizio di legge.",
    fasi: "Sforzo di ciascuna fase, nell'ordine 1 esigenze, 2 riuso e open source, 3 scelta motivata. È la media delle qualità dei requisiti della fase.\n0 assente · S sommario · D descritto · ✓ documentato · – non si applica.",
    indice: "Indice di qualità da 0 a 1: somma delle qualità dei requisiti che si applicano, divisa per il massimo possibile (3 × numero dei requisiti che si applicano).",
    revisione: "Rivista: una persona ha controllato la scheda. Da rivedere: il modello chiede una revisione o i controlli automatici hanno trovato differenze. Solo LLM: nessuna revisione umana ancora."
  };
  function num(x, d) { return x == null ? "–" : (+x).toFixed(d == null ? 2 : d).replace(".", ","); }
  function tip(testo) { return ' data-tip="' + h(testo) + '"'; }

  function h(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]; }); }
  function corto(s) { return s.slice(0, 12); }

  // revisioni umane: righe {sha256, requisito, campo, valore, revisore, ticket, nota, data}
  D.schede.forEach(function (s) {
    var c = s._calcolato;
    s.rev = {}; s.formale = c.conformita_formale; s.merito = c.merito; s.completezza = c.completezza; s.rivista = false;
    (s._revisioni || []).forEach(function (r) {
      s.rivista = true;
      if (r.requisito && r.requisito !== "generale") s.rev[r.requisito] = r;
      if (r.campo === "conformita_formale" && FORMALE[r.valore]) s.formale = r.valore;
      if (r.campo === "merito" && MERITO[r.valore]) s.merito = r.valore;
      if (r.campo === "completezza" && COMPLETEZZA[r.valore]) s.completezza = r.valore;
    });
    s.daRivedere = !s.rivista && (s.revisione_umana_consigliata || (s._controlli || []).length > 0);
    s.q = {}; s.requisiti.forEach(function (r) {
      var o = s.rev[r.id], q = r.qualita;
      if (o && o.campo === "qualita" && o.valore !== "") q = o.valore === "na" ? null : +o.valore;
      s.q[r.id] = {q: q, r: r, umano: !!o};
    });
  });

  var colonne = REQ.map(function (r) { return r.id; });

  function cella(s, id) {
    var c = s.q[id];
    if (!c) return '<td class="q qna">?</td>';
    var t = c.q == null ? "–" : c.q, cls = c.q == null ? "qna" : "q" + c.q;
    var tit = id + " · " + R[id].breve + "\n" + (c.q == null ? "Non si applica" + (c.r.nota ? ": " + c.r.nota : ".") :
      "Qualità " + c.q + ": " + QUAL[c.q] + " (" + PRES[c.r.presenza] + ")." + (c.r.nota ? "\nNota: " + c.r.nota : "")) +
      (c.umano ? "\nRivisto da una persona." : "");
    return '<td class="q ' + cls + (c.umano ? " umano" : "") + '"' + tip(tit) + ">" + t + (c.umano ? "<sup>✔</sup>" : "") + "</td>";
  }

  function testa() {
    function c(nome, chiave, cls) { return '<th scope="col"' + (cls ? ' class="' + cls + '"' : "") + '><span class="vc-th" tabindex="0"' + tip(TIP[chiave]) + ">" + nome + "</span></th>"; }
    var th = "<tr>" + c("Documento", "documento", "vc-sticky") + c("Scelta", "scelta") + c("Conformità formale", "formale") + c("Merito", "merito") + c("Fasi", "fasi") + c("Indice", "indice");
    colonne.forEach(function (id) {
      var r = R[id], f = FASE_DI[id];
      var testo = id + (r.bloccante ? " ⛔ essenziale" : "") + " · " + r.livello + (f ? " · " + FASI[f] : " · documentazione (fuori dalle fasi)") + "\n" + r.testo +
        "\nValori: qualità da 0 a 3; – il requisito non si applica a questo documento.";
      th += '<th scope="col" class="qh"><span class="vc-th" tabindex="0"' + tip(testo) + ">" + id + (r.bloccante ? "<span class=vc-bl>⛔</span>" : "") + "</span></th>";
    });
    document.querySelector("#vc-matrice thead").innerHTML = th + c("Revisione", "revisione") + "</tr>";
  }

  function filtrate() {
    var t = document.getElementById("f-testo").value.toLowerCase(), fo = document.getElementById("f-formale").value,
        me = document.getElementById("f-merito").value, co = document.getElementById("f-completezza").value,
        sc = document.getElementById("f-scelta").value, rv = document.getElementById("f-rivedere").checked;
    return D.schede.filter(function (s) {
      var d = s._documento || {};
      return (!t || ((d.ente || "") + " " + (d.titolo || "")).toLowerCase().indexOf(t) >= 0) &&
        (!fo || s.formale === fo) && (!me || s.merito === me) && (!co || s.completezza === co) &&
        (!sc || s.categoria_scelta === sc) && (!rv || s.daRivedere);
    });
  }

  function righe() {
    var l = filtrate();
    l.sort(function (a, b) { return (a._documento.ente || "").localeCompare(b._documento.ente || ""); });
    document.querySelector("#vc-matrice tbody").innerHTML = l.map(function (s) {
      var d = s._documento || {}, ind = s._calcolato.indice_qualita;
      var tr = '<tr><th scope="row" class="vc-sticky"><a href="#d=' + corto(s._meta.sha256) + '">' + h(d.ente || "ente non indicato") + "</a><br><small>" + h((d.titolo || "").slice(0, 80)) + "</small></th>" +
        "<td><span" + tip((SCELTA[s.categoria_scelta] || "") + ": " + (SCELTA_SPIEGA[s.categoria_scelta] || "")) + ">" + h(SCELTA[s.categoria_scelta] || "") + "</span></td><td>" + badgeFormale(s) + "</td><td>" + badgeMerito(s) + "</td><td>" + chipFasi(s) + "</td><td><span" + tip(spiegaIndice(s)) + ">" + num(ind) + "</span></td>";
      colonne.forEach(function (id) { tr += cella(s, id); });
      return tr + "<td>" + (s.rivista ? '<span class="vc-rev ok"' + tip("Una persona ha controllato la scheda; le sue correzioni prevalgono sul modello.") + ">rivista</span>" :
        s.daRivedere ? '<span class="vc-rev da"' + tip("Da rivedere: " + motiviRevisione(s)) + ">da rivedere</span>" :
        '<span class="vc-rev llm"' + tip("Solo lettura automatica: nessuna persona ha ancora controllato la scheda.") + ">solo LLM</span>") + "</td></tr>";
    }).join("") || '<tr><td colspan="' + (colonne.length + 7) + '">Nessun documento con questi filtri.</td></tr>';
    riepilogo(l);
  }

  function spiegaFase(s, k) {
    var f = (s._calcolato.fasi || {})[k] || {presente: null, sforzo: "non_applicabile"}, sp = s._calcolato.spiegazione || {};
    var m = (sp.medie_fasi || {})[k];
    return FASI[k] + ": " + (f.presente == null ? "non si applica" : f.presente ? "c'è" : "manca") + ", sforzo " + SFORZO[f.sforzo] + ".\n" + SFORZO_SPIEGA[f.sforzo] +
      (m != null ? "\nMedia delle qualità: " + num(m) + " su " + MEMBRI[k].filter(function (id) { return s.q[id] && s.q[id].q != null; }).join(", ") + "." : "") +
      "\nLa fase c'è se " + CHIAVE[k] + " hanno qualità almeno 1.";
  }
  function spiegaIndice(s) {
    var sp = s._calcolato.spiegazione || {};
    return "Indice di qualità " + num(s._calcolato.indice_qualita) + (sp.requisiti_applicabili ? " = somma delle qualità " + sp.somma_qualita + " / (3 × " + sp.requisiti_applicabili + " requisiti che si applicano)." : ".");
  }
  function motiviRevisione(s) {
    var m = (s.motivi_revisione || []).map(function (k) { return MOTIVI_REV[k] || k; });
    if ((s._controlli || []).length) m.push("controlli automatici: " + s._controlli.join("; "));
    return m.join("; ") || "revisione consigliata dal modello";
  }
  function badgeFormale(s) {
    var c = s._calcolato, t;
    if (s.formale === "non_determinabile") t = "Non determinabile: " + (COMPLETEZZA[s.completezza] || "") + ". " + (COMPL_SPIEGA[s.completezza] || "") + "." + (s.atto_richiamato ? "\nAtto richiamato: " + s.atto_richiamato : "");
    else if (s.formale === "conforme") t = "Conforme: le tre fasi ci sono.\n" + Object.keys(FASI).map(function (k) { return FASI[k] + ": sforzo " + SFORZO[(c.fasi[k] || {}).sforzo || "non_applicabile"]; }).join("\n");
    else t = "Non conforme: manca " + (c.fasi_mancanti || []).map(function (k) { return FASI[k]; }).join(" e ") + ".\nUna fase manca se il suo requisito chiave è assente o solo di rito (qualità 0).";
    return '<span class="vc-esito f-' + s.formale + '"' + tip(t) + ">" + FORMALE[s.formale] + "</span>" +
      (s.formale === "non_determinabile" ? '<br><small>' + h(COMPLETEZZA[s.completezza] || "") + "</small>" : "");
  }
  function badgeMerito(s) {
    var sp = s._calcolato.spiegazione || {}, t;
    if (s.merito === "non_determinabile") t = "Non determinabile: la valutazione non è nel documento (" + (COMPLETEZZA[s.completezza] || "") + ").";
    else t = "Merito " + MERITO[s.merito] + ". Come ci si arriva:\n" + (sp.passi_merito || []).map(function (p) { return "· " + p.replace(/(\d)\.(\d)/g, "$1,$2"); }).join("\n") +
      ((s._calcolato.essenziali_mancanti || []).length ? "\nRequisiti essenziali a zero: " + s._calcolato.essenziali_mancanti.join(", ") + "." : "");
    return '<span class="vc-esito m-' + s.merito + '"' + tip(t) + ">" + MERITO[s.merito] + "</span>";
  }
  function chipFasi(s) {
    var f = s._calcolato.fasi || {};
    var nd = s.formale === "non_determinabile";
    return '<span class="vc-fasi' + (nd ? " vc-muto" : "") + '">' + Object.keys(FASI).map(function (k) {
      var x = f[k] || {sforzo: "non_applicabile"};
      return '<span class="vc-sf s-' + x.sforzo + '"' + tip((nd ? "Non giudicata: la valutazione non è nel documento (" + (COMPLETEZZA[s.completezza] || "") + "). Valori solo indicativi.\n" : "") + spiegaFase(s, k)) + ">" + SIGLA[x.sforzo] + "</span>";
    }).join("") + "</span>";
  }

  function riepilogo(l) {
    var nf = {}, nm = {};
    l.forEach(function (s) { nf[s.formale] = (nf[s.formale] || 0) + 1; nm[s.merito] = (nm[s.merito] || 0) + 1; });
    var riv = l.filter(function (s) { return s.rivista; }).length;
    var TF = {conforme: "le tre fasi delle Linee guida ci sono, anche sommarie", non_conforme: "manca almeno una delle tre fasi",
      non_determinabile: "la valutazione non è nel documento: rinvio a un altro atto, modulo d'ordine, documento parziale o non pertinente"};
    var TM = {alto: "preferenza per riuso e open source documentata", medio: "documentazione in parte verificabile", basso: "poca documentazione, o proprietario senza traccia della ricerca"};
    function tile(cls, n, testo, spiega) { return '<div class="vc-tile ' + cls + '" tabindex="0"' + tip(spiega) + "><b>" + n + "</b>" + testo + "</div>"; }
    var x = tile("", l.length, "documenti analizzati", "Documenti mostrati con i filtri attuali.");
    Object.keys(FORMALE).forEach(function (k) { x += tile("f-" + k, nf[k] || 0, "formale: " + FORMALE[k], "Conformità formale " + FORMALE[k] + ": " + TF[k] + "."); });
    ["alto", "medio", "basso"].forEach(function (k) { x += tile("m-" + k, nm[k] || 0, "merito " + MERITO[k], "Merito " + MERITO[k] + ": " + TM[k] + ". Regole nella sezione Metodologia."); });
    document.getElementById("vc-riepilogo").innerHTML = x + tile("", riv, "riviste da persona", "Schede controllate da una persona; le correzioni stanno in revisioni-umane.csv.");
  }

  function issue(s, req, tipo) {
    var d = s._documento || {};
    var p = new URLSearchParams({template: "segnalazione.yml", title: "Segnalazione: " + (d.ente || corto(s._meta.sha256)) + " — " + (req || "generale"),
      documento: s._meta.sha256, requisito: req || "generale"});
    return VC.repo + "/issues/new?" + p.toString();
  }

  function scheda(sha) {
    var box = document.getElementById("vc-scheda");
    var s = D.schede.filter(function (x) { return x._meta.sha256.indexOf(sha) === 0; })[0];
    if (!s) { box.hidden = true; return; }
    var d = s._documento || {}, c = s._calcolato, m = s._meta;
    var x = '<p><a href="#">← torna alla tabella</a></p><h2>' + h(d.ente || "") + "</h2><p class=vc-lead>" + h(d.titolo || "") + "</p>";
    x += '<dl class="vc-tre"><div><dt>Completezza</dt><dd>' + h(COMPLETEZZA[s.completezza] || "") +
      (s.atto_richiamato ? "<br><small>atto richiamato: " + h(s.atto_richiamato) + "</small>" : "") + "</dd></div>" +
      "<div><dt>Conformità formale</dt><dd>" + badgeFormale(s) + (c.fasi_mancanti && c.fasi_mancanti.length ? "<br><small>manca: " + h(c.fasi_mancanti.map(function (k) { return FASI[k]; }).join(", ")) + "</small>" : "") + "</dd></div>" +
      "<div><dt>Merito</dt><dd>" + badgeMerito(s) + "<br><small>indice di qualità " + (c.indice_qualita == null ? "–" : c.indice_qualita.toFixed(2).replace(".", ",")) +
      " · essenziali a zero: " + (c.essenziali_mancanti && c.essenziali_mancanti.length ? h(c.essenziali_mancanti.join(", ")) : "nessuno") +
      ((c.spiegazione || {}).passi_merito && c.spiegazione.passi_merito.length ? "<br>" + h(c.spiegazione.passi_merito.join(" · ").replace(/(\d)\.(\d)/g, "$1,$2")) : "") + "</small></dd></div></dl>";
    x += '<table class="vc-req vc-tabfasi"><caption>Le tre fasi delle Linee guida e lo sforzo di ciascuna</caption><thead><tr><th scope="col">Fase e requisiti</th><th scope="col">C\'è?</th><th scope="col">Sforzo</th></tr></thead><tbody>' +
      Object.keys(FASI).map(function (k) {
        var f = (c.fasi || {})[k] || {presente: null, sforzo: "non_applicabile"};
        var md = ((c.spiegazione || {}).medie_fasi || {})[k];
        return '<tr><th scope="row">' + FASI[k] + "<br><small>" + MEMBRI[k].join(", ") + "</small></th><td>" + (f.presente == null ? "non si applica" : f.presente ? "sì" : "no") +
          '</td><td><span class="vc-sf s-' + f.sforzo + '">' + SIGLA[f.sforzo] + "</span> " + SFORZO[f.sforzo] + (md != null ? "<br><small>media delle qualità " + num(md) + "</small>" : "") + "</td></tr>";
      }).join("") + "</tbody></table>";
    x += "<p class=small>Tipo: " + h(TIPO[s.tipo_documento] || s.tipo_documento) + " · scelta: " + h(SCELTA[s.categoria_scelta]) + " · percorso " + h(s.percorso) +
      " · data " + h(d.data_documento || "–") + ' · <a href="' + h(d.url) + '">documento originale</a> · sha256 <code>' + corto(m.sha256) + "</code><br>" +
      "Analisi: " + h(m.modello) + ", skill " + h(m.skill_versione) + ", " + h((m.analizzato_il || "").slice(0, 10)) + " · confidenza " + h(s.confidenza) +
      (m.superata ? ' · <strong>analisi fatta con una versione precedente dei requisiti</strong>' : "") + "</p>";
    x += '<p class="vc-azioni"><a class="btn btn-primary btn-sm" href="' + issue(s, "", "") + '">Segnala un errore o rivedi la scheda</a> ' +
      (VC.telegram ? '<a class="btn btn-outline-primary btn-sm" href="' + h(VC.telegram) + '">Discutine su Telegram</a>' : "") + "</p>";
    x += "<h3>Sintesi</h3><p>" + h(s.sintesi) + "</p>";
    if (s.miglioramenti && s.miglioramenti.length) x += "<h3>Come migliorare</h3><ol>" + s.miglioramenti.map(function (t) { return "<li>" + h(t) + "</li>"; }).join("") + "</ol>";
    var avvisi = [];
    if (s.rivista) avvisi.push("<strong>Rivista da persona</strong>: " + (s._revisioni || []).map(function (r) { return h(r.requisito + " " + r.campo + " → " + r.valore) + (r.ticket ? ' (<a href="' + h(r.ticket) + '">ticket</a>)' : ""); }).join("; "));
    if (s.revisione_umana_consigliata) avvisi.push("Il modello chiede una revisione umana: " + (s.motivi_revisione || []).map(function (k) { return h(MOTIVI_REV[k] || k); }).join(", ") + ".");
    if ((s._controlli || []).length) avvisi.push("Controlli automatici: " + s._controlli.map(h).join("; ") + ".");
    if (avvisi.length) x += '<div class="vc-avvisi">' + avvisi.map(function (a) { return "<p>" + a + "</p>"; }).join("") + "</div>";
    x += '<h3>Requisito per requisito</h3><div class="vc-matrice-box"><table class="vc-req"><thead><tr><th scope="col">Requisito</th><th scope="col">Qualità</th><th scope="col">Dal documento</th><th scope="col">Nota</th><th scope="col"><span class="visually-hidden">Azioni</span></th></tr></thead><tbody>';
    s.requisiti.slice().sort(function (a, b) { return colonne.indexOf(a.id) - colonne.indexOf(b.id); }).forEach(function (r) {
      var info = R[r.id] || {}, o = s.rev[r.id], qq = s.q[r.id].q;
      x += '<tr><th scope="row"><b>' + r.id + "</b>" + (info.bloccante ? " ⛔" : "") + "<br><small>" + h(info.breve) + "</small><br><small class=text-muted>" + h(info.livello || "") + "</small></th>" +
        '<td class="q ' + (qq == null ? "qna" : "q" + qq) + '">' + (qq == null ? "–" : qq) + "<br><small>" + h(PRES[r.presenza]) + "</small>" + (o ? "<br><small>✔ rivisto</small>" : "") + "</td>" +
        "<td>" + (r.citazione ? "<blockquote>" + h(r.citazione) + "</blockquote>" : "") + "</td><td>" + h(r.nota) + (o && o.nota ? "<br><em>Revisione: " + h(o.nota) + "</em>" : "") + "</td>" +
        '<td><a href="' + issue(s, r.id) + '" aria-label="Segnala un errore sul requisito ' + r.id + '">segnala</a></td></tr>';
    });
    x += "</tbody></table></div>";
    if (s.segnali && s.segnali.length) x += '<p class="small">Segnali da approfondire: ' + h(s.segnali.join(", ")) + ' (vedi <a href="requisiti.html">requisiti, sezione I</a>).</p>';
    box.innerHTML = x; box.hidden = false; box.focus(); box.scrollIntoView();
  }

  function rotta() {
    var m = location.hash.match(/^#d=([0-9a-f]{6,64})$/);
    if (m) scheda(m[1]); else document.getElementById("vc-scheda").hidden = true;
  }

  // Spiegazioni: un solo riquadro mobile (role=tooltip) per tutti gli elementi con data-tip.
  // Si apre al passaggio del mouse, con il focus da tastiera o con un tocco; si chiude con Esc o toccando altrove.
  var box = document.createElement("div"), corrente = null, aperto = 0;
  box.id = "vc-tip"; box.className = "vc-tip"; box.setAttribute("role", "tooltip"); box.hidden = true; document.body.appendChild(box);
  function mostra(el) {
    if (corrente === el) return;
    nascondi(); corrente = el; aperto = Date.now(); box.textContent = el.getAttribute("data-tip"); box.hidden = false; el.setAttribute("aria-describedby", "vc-tip");
    var r = el.getBoundingClientRect(), w = box.offsetWidth, hh = box.offsetHeight;
    var left = Math.max(8, Math.min(r.left, document.documentElement.clientWidth - w - 8));
    var top = r.bottom + 6 + hh > window.innerHeight && r.top - 6 - hh > 0 ? r.top - 6 - hh : r.bottom + 6;
    box.style.left = (left + window.scrollX) + "px"; box.style.top = (top + window.scrollY) + "px";
  }
  function nascondi() { if (corrente) corrente.removeAttribute("aria-describedby"); corrente = null; box.hidden = true; }
  document.addEventListener("mouseover", function (e) { var el = e.target.closest && e.target.closest("[data-tip]"); if (el) mostra(el); else if (!box.contains(e.target)) nascondi(); });
  document.addEventListener("focusin", function (e) { var el = e.target.closest && e.target.closest("[data-tip]"); if (el) mostra(el); else nascondi(); });
  document.addEventListener("click", function (e) { var el = e.target.closest && e.target.closest("[data-tip]"); if (el && !e.target.closest("a")) { if (corrente === el && Date.now() - aperto > 400) nascondi(); else mostra(el); } else if (!el) nascondi(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") nascondi(); });
  function scorre() { if (corrente && Date.now() - aperto > 400) nascondi(); }  // lo scorrimento che porta in vista l'elemento non chiude
  window.addEventListener("scroll", scorre, {passive: true});
  document.querySelector(".vc-matrice-box").addEventListener("scroll", scorre, {passive: true});

  testa(); righe();
  ["f-testo", "f-formale", "f-merito", "f-completezza", "f-scelta", "f-rivedere"].forEach(function (id) { document.getElementById(id).addEventListener("input", righe); });
  document.getElementById("vc-filtri").addEventListener("submit", function (e) { e.preventDefault(); });
  window.addEventListener("hashchange", rotta); rotta();
})();
