---
title: Roadmap
description: "Fasi, date proposte e obiettivi di Valutazione Comparativa: sito e comunità, base dati, raccolta dai siti degli enti, campagna FOIA, cruscotto di conformità, istruzioni per LLM e applicazione con procedura guidata."
---

# Roadmap

Stato al **10/12/2026**. Le date sono **proposte** e cambieranno con il lavoro reale; ogni obiettivo ha un ticket su GitHub dove si discute.

## Gli obiettivi

| n. | obiettivo | stato | ticket |
|---|---|---|---|
{% for o in site.data.obiettivi %}| {{ o.n }} | **{{ o.titolo }}**: {{ o.breve }} | {{ o.stato }} | [#{{ o.issue }}]({{ site.repo }}/issues/{{ o.issue }}) |
{% endfor %}

## Le fasi

<div class="vc-fase" markdown="1">
## Fase 0 · Avvio
<span class="vc-quando">dicembre 2026</span> · <span class="vc-stato avvio">in corso</span>

- Repository, regole di lavoro, licenze proposte.
- Questo sito su GitHub Pages, in stile Bootstrap Italia, con missione, chi siamo, roadmap e comunità.
- Kit di identità: logo, avatar per Telegram, copertine social.
- Ricerca iniziale sulle [fonti](ricerca/fonti.html): art. 68-69 CAD, Linee guida AgID, Developers Italia, giurisprudenza, riforma del CAD.
- Ticket per gli otto obiettivi.
</div>

<div class="vc-fase" markdown="1">
## Fase 1 · Comunità e casa propria
<span class="vc-quando">dicembre 2026 – gennaio 2027</span> · obiettivi 1, 5, 6

- Registrazione del dominio `valutazionecomparativa.it` e sito sul server di Hermes Center (Caddy), allineato al repository.
- Statistiche self-hosted (GoatCounter), senza cookie.
- Canale Telegram e bot con il registro pubblico delle attività.
- Elenco delle organizzazioni aderenti.
</div>

<div class="vc-fase" markdown="1">
## Fase 2 · Fotografia di partenza
<span class="vc-quando">gennaio – febbraio 2027</span> · obiettivi 2, 3

- Schema della base dati dei documenti (ente, procedura, CIG, data, soluzioni confrontate, esito, motivazione, fonte).
- Primo programma di raccolta dai siti degli enti, partendo dal crawler di Transparency Monitor.
- Fotografia **prima** della riforma: quante valutazioni sono pubbliche oggi e dove.
- Monitoraggio dell'iter della riforma del CAD (Atto del Governo n. 476, parere atteso entro l'11/1/2027) e del modello standard AgID.
</div>

<div class="vc-fase" markdown="1">
## Fase 3 · Campagna di accesso civico e cruscotto
<span class="vc-quando">febbraio – aprile 2027</span> · obiettivi 3, 4

- Campagna FOIA con Accesso Civico Online, **solo dopo la revisione legale** del testo e il via libera di Hermes Center. La richiesta spiega anche le novità del CAD, la giurisprudenza e gli scopi del progetto ([bozza del modello](campagna/modello-richiesta.html)).
- Cruscotto di conformità: quanti enti pubblicano, con quale qualità, come cambia dopo la riforma.
</div>

<div class="vc-fase" markdown="1">
## Fase 4 · Strumenti per chi scrive la valutazione
<span class="vc-quando">marzo – giugno 2027</span> · obiettivi 7, 8

- Istruzioni per LLM (skill) per **valutare** un documento rispetto a CAD, Linee guida AgID e giurisprudenza, e per **scriverne** uno nuovo.
- Applicazione con procedura guidata: per ogni soluzione principale propone le alternative open source, partendo dai dati di spesa ICT dell'Osservatorio e dal catalogo di Developers Italia.
- Prove con alcune amministrazioni volontarie.
</div>

<div class="vc-fase" markdown="1">
## Fase 5 · Monitoraggio continuo
<span class="vc-quando">da luglio 2027</span>

- Aggiornamento periodico della base dati e del cruscotto.
- Rapporti pubblici e aggiornamento degli strumenti con il modello AgID definitivo.
</div>
