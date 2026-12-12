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
    var tit = id + " · " + PRES[c.r.presenza] + (c.q != null ? " · qualità " + c.q : "") + (c.umano ? " · rivisto da persona" : "");
    return '<td class="q ' + cls + (c.umano ? " umano" : "") + '" title="' + h(tit) + '">' + t + (c.umano ? "<sup>✔</sup>" : "") + "</td>";
  }

  function testa() {
    var th = '<tr><th scope="col" class="vc-sticky">Documento</th><th scope="col">Scelta</th><th scope="col">Conformità formale</th><th scope="col">Merito</th>' +
      '<th scope="col" title="sforzo per fase: esigenze, riuso e open source, scelta motivata (0 assente, S sommario, D descritto, ✓ documentato)">Fasi</th><th scope="col" title="indice di qualità 0-1">Indice</th>';
    colonne.forEach(function (id) {
      th += '<th scope="col" class="qh" title="' + h(id + (R[id].bloccante ? " (bloccante)" : "") + ": " + R[id].breve) + '">' + id + (R[id].bloccante ? "<span class=vc-bl>⛔</span>" : "") + "</th>";
    });
    document.querySelector("#vc-matrice thead").innerHTML = th + '<th scope="col">Revisione</th></tr>';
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
        "<td>" + h(SCELTA[s.categoria_scelta] || "") + "</td><td>" + badgeFormale(s) + "</td><td>" + badgeMerito(s) + "</td><td>" + chipFasi(s) + "</td><td>" + (ind == null ? "–" : ind.toFixed(2).replace(".", ",")) + "</td>";
      colonne.forEach(function (id) { tr += cella(s, id); });
      return tr + "<td>" + (s.rivista ? '<span class="vc-rev ok">rivista</span>' : s.daRivedere ? '<span class="vc-rev da">da rivedere</span>' : '<span class="vc-rev llm">solo LLM</span>') + "</td></tr>";
    }).join("") || '<tr><td colspan="' + (colonne.length + 7) + '">Nessun documento con questi filtri.</td></tr>';
    riepilogo(l);
  }

  function badgeFormale(s) {
    return '<span class="vc-esito f-' + s.formale + '">' + FORMALE[s.formale] + "</span>" +
      (s.formale === "non_determinabile" ? '<br><small>' + h(COMPLETEZZA[s.completezza] || "") + "</small>" : "");
  }
  function badgeMerito(s) { return '<span class="vc-esito m-' + s.merito + '">' + MERITO[s.merito] + "</span>"; }
  function chipFasi(s) {
    var f = s._calcolato.fasi || {};
    return '<span class="vc-fasi">' + Object.keys(FASI).map(function (k) {
      var x = f[k] || {sforzo: "non_applicabile"};
      return '<span class="vc-fase s-' + x.sforzo + '" title="' + h(FASI[k] + ": " + SFORZO[x.sforzo]) + '">' + SIGLA[x.sforzo] + "</span>";
    }).join("") + "</span>";
  }

  function riepilogo(l) {
    var nf = {}, nm = {};
    l.forEach(function (s) { nf[s.formale] = (nf[s.formale] || 0) + 1; nm[s.merito] = (nm[s.merito] || 0) + 1; });
    var riv = l.filter(function (s) { return s.rivista; }).length;
    var x = '<div class="vc-tile"><b>' + l.length + "</b>documenti analizzati</div>";
    Object.keys(FORMALE).forEach(function (k) { x += '<div class="vc-tile f-' + k + '"><b>' + (nf[k] || 0) + "</b>formale: " + FORMALE[k] + "</div>"; });
    ["alto", "medio", "basso"].forEach(function (k) { x += '<div class="vc-tile m-' + k + '"><b>' + (nm[k] || 0) + "</b>merito " + MERITO[k] + "</div>"; });
    document.getElementById("vc-riepilogo").innerHTML = x + '<div class="vc-tile"><b>' + riv + "</b>riviste da persona</div>";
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
      " · essenziali a zero: " + (c.essenziali_mancanti && c.essenziali_mancanti.length ? h(c.essenziali_mancanti.join(", ")) : "nessuno") + "</small></dd></div></dl>";
    x += '<table class="vc-req vc-tabfasi"><caption>Le tre fasi delle Linee guida e lo sforzo di ciascuna</caption><thead><tr><th scope="col">Fase</th><th scope="col">C\'è?</th><th scope="col">Sforzo</th></tr></thead><tbody>' +
      Object.keys(FASI).map(function (k) {
        var f = (c.fasi || {})[k] || {presente: null, sforzo: "non_applicabile"};
        return '<tr><th scope="row">' + FASI[k] + "</th><td>" + (f.presente == null ? "non si applica" : f.presente ? "sì" : "no") + '</td><td><span class="vc-fase s-' + f.sforzo + '">' + SIGLA[f.sforzo] + "</span> " + SFORZO[f.sforzo] + "</td></tr>";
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

  testa(); righe();
  ["f-testo", "f-formale", "f-merito", "f-completezza", "f-scelta", "f-rivedere"].forEach(function (id) { document.getElementById(id).addEventListener("input", righe); });
  document.getElementById("vc-filtri").addEventListener("submit", function (e) { e.preventDefault(); });
  window.addEventListener("hashchange", rotta); rotta();
})();
