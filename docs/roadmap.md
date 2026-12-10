---
title: Roadmap
description: "Fasi, date proposte e obiettivi di Valutazione Comparativa: sito e comunità, base dati, raccolta dai siti degli enti, campagna FOIA, cruscotto di conformità, istruzioni per LLM e applicazione con procedura guidata."
---

# Roadmap

Stato al **10/12/2026**. Le date sono **proposte** e cambieranno con il lavoro reale. Ogni obiettivo ha un ticket su GitHub; ogni fase è una [milestone](https://github.com/hermescenter/valutazionecomparativa/milestones) con i ticket di analisi e di attuazione.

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
- Ticket per gli obiettivi, le analisi e l'attuazione.
- Dominio `valutazionecomparativa.it` registrato, sito sul server di Hermes Center, gruppo Telegram aperto.
</div>

<div class="vc-fase" markdown="1">
## Fase 1 · Comunità e casa propria
<span class="vc-quando">dicembre 2026 – gennaio 2027</span> · obiettivi 1, 5, 6, 9

- Sito sul server di Hermes Center allineato al repository, statistiche self-hosted senza cookie ([#1](https://github.com/hermescenter/valutazionecomparativa/issues/1)).
- Bot Telegram con il registro pubblico delle attività ([#6](https://github.com/hermescenter/valutazionecomparativa/issues/6)).
- **Coinvolgimento degli stakeholder** per raccogliere il maggior numero di organizzazioni partecipanti ([#9](https://github.com/hermescenter/valutazionecomparativa/issues/9)):
  - mappa degli stakeholder e priorità ([#10](https://github.com/hermescenter/valutazionecomparativa/issues/10));
  - **invito ad AgID** a contribuire e collaborare, anche sul modello standard di valutazione comparativa ([#11](https://github.com/hermescenter/valutazionecomparativa/issues/11));
  - campagna di adesione verso associazioni, comunità del software libero, università, ordini professionali e fornitori ([#12](https://github.com/hermescenter/valutazionecomparativa/issues/12));
  - pagina [Aderisci e sostieni](aderisci.html) con l'elenco dei sostenitori.
</div>

<div class="vc-fase" markdown="1">
## Fase 2 · Fotografia di partenza
<span class="vc-quando">gennaio – febbraio 2027</span> · obiettivi 2, 3

- Analisi su un campione: dove le PA pubblicano oggi le valutazioni ([#14](https://github.com/hermescenter/valutazionecomparativa/issues/14)).
- Schema della base dati e archivio dei documenti ([#15](https://github.com/hermescenter/valutazionecomparativa/issues/15)).
- Primo programma di raccolta dai siti degli enti, sul crawler di Transparency Monitor ([#16](https://github.com/hermescenter/valutazionecomparativa/issues/16)).
- Fotografia **prima** della riforma: quante valutazioni sono pubbliche oggi e dove ([#17](https://github.com/hermescenter/valutazionecomparativa/issues/17)).
- Iter del riordino del CAD (Atto del Governo n. 476, parere atteso entro l'11/1/2027) e modello standard AgID ([#18](https://github.com/hermescenter/valutazionecomparativa/issues/18)).
- Coinvolgimento dei Responsabili per la transizione digitale e di enti pilota ([#13](https://github.com/hermescenter/valutazionecomparativa/issues/13)).
</div>

<div class="vc-fase" markdown="1">
## Fase 3 · Campagna di accesso civico e cruscotto
<span class="vc-quando">febbraio – aprile 2027</span> · obiettivi 3, 4

- Regola di selezione: **2 CIG per ente**, uno Microsoft/Google/Amazon e uno gestionale ([#19](https://github.com/hermescenter/valutazionecomparativa/issues/19)).
- Revisione legale del [modello di richiesta](campagna/modello-richiesta.html), che spiega in modo collaborativo le novità del CAD, la giurisprudenza e gli scopi del progetto, nel testo e in allegato ([#20](https://github.com/hermescenter/valutazionecomparativa/issues/20)).
- Campagna in Accesso Civico Online con prova a secco ([#21](https://github.com/hermescenter/valutazionecomparativa/issues/21)). **Gli invii partono solo dopo che il decreto di riordino del CAD è definitivo e pubblicato.**
- Cruscotto di conformità: quanti enti pubblicano, con quale qualità, come cambia dopo la riforma ([#22](https://github.com/hermescenter/valutazionecomparativa/issues/22)).
</div>

<div class="vc-fase" markdown="1">
## Fase 4 · Strumenti per chi scrive la valutazione
<span class="vc-quando">marzo – giugno 2027</span> · obiettivi 7, 8

- Analisi: dalla spesa ICT dell'Osservatorio alle categorie di soluzioni e alle alternative open source ([#23](https://github.com/hermescenter/valutazionecomparativa/issues/23)); riuso del tool AgID/Nexa ([#27](https://github.com/hermescenter/valutazionecomparativa/issues/27)).
- Indice locale del catalogo Developers Italia e del catalogo UE ([#24](https://github.com/hermescenter/valutazionecomparativa/issues/24)).
- Istruzioni per LLM (skill) per **valutare** un documento ([#25](https://github.com/hermescenter/valutazionecomparativa/issues/25)) e per **scriverne** uno nuovo ([#26](https://github.com/hermescenter/valutazionecomparativa/issues/26)).
- Applicazione con procedura guidata che propone le alternative open source ([#28](https://github.com/hermescenter/valutazionecomparativa/issues/28)).
- Prove con gli enti pilota.
</div>

<div class="vc-fase" markdown="1">
## Fase 5 · Monitoraggio continuo
<span class="vc-quando">da luglio 2027</span>

- Aggiornamento periodico della base dati e del cruscotto, rapporti pubblici, strumenti allineati al modello AgID ([#29](https://github.com/hermescenter/valutazionecomparativa/issues/29)).
- Coinvolgimento degli stakeholder continuo: nuove adesioni, collaborazione con AgID e con le istituzioni ([#9](https://github.com/hermescenter/valutazionecomparativa/issues/9)).
</div>
