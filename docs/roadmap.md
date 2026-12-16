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

<p class="vc-legenda"><span class="vc-voce fatto">fatto</span> <span class="vc-voce corso">in corso</span> <span class="vc-voce">da fare</span> · aggiornato al 10/12/2026</p>

<div class="vc-fase" markdown="1">
## Fase 0 · Avvio
<span class="vc-quando">dicembre 2026</span> · <span class="vc-stato fatto">completata</span>

- {:.fatto} Repository, regole di lavoro, licenze (AGPL-3.0, CC BY-SA 4.0).
- {:.fatto} Sito in stile Bootstrap Italia, con missione, chi siamo, roadmap e comunità.
- {:.fatto} Kit di identità: logo, avatar per Telegram, copertine social.
- {:.fatto} Ricerca iniziale sulle [fonti](ricerca/fonti.html): art. 68-69 CAD, Linee guida AgID, Developers Italia, giurisprudenza, riforma del CAD.
- {:.fatto} Ticket per gli obiettivi, le analisi e l'attuazione, raggruppati in [milestone](https://github.com/hermescenter/valutazionecomparativa/milestones).
</div>

<div class="vc-fase" markdown="1">
## Fase 1 · Comunità e casa propria
<span class="vc-quando">dicembre 2026 – gennaio 2027</span> · obiettivi 1, 5, 6, 9 · <span class="vc-stato avvio">in corso</span>

- {:.fatto} Dominio `valutazionecomparativa.it` registrato e sito sul server di Hermes Center, allineato al repository ([#1](https://github.com/hermescenter/valutazionecomparativa/issues/1)).
- {:.fatto} Statistiche self-hosted senza cookie (GoatCounter) ([#1](https://github.com/hermescenter/valutazionecomparativa/issues/1)).
- {:.fatto} Gruppo Telegram aperto, bot creato, messaggio di benvenuto fissato ([#5](https://github.com/hermescenter/valutazionecomparativa/issues/5)).
- {:.corso} Registro pubblico delle attività pubblicato dal bot ([#6](https://github.com/hermescenter/valutazionecomparativa/issues/6)).
- {:.fatto} Pagina [Aderisci e sostieni](aderisci.html) con modulo di adesione e elenco dei sostenitori.
- {:.corso} **Coinvolgimento degli stakeholder** per raccogliere il maggior numero di organizzazioni partecipanti ([#9](https://github.com/hermescenter/valutazionecomparativa/issues/9)):
  - {:.da} mappa degli stakeholder e priorità ([#10](https://github.com/hermescenter/valutazionecomparativa/issues/10));
  - {:.corso} **invito ad AgID** a contribuire e collaborare, anche sul modello standard di valutazione comparativa: bozza pronta, invio da approvare ([#11](https://github.com/hermescenter/valutazionecomparativa/issues/11));
  - {:.da} campagna di adesione verso associazioni, comunità del software libero, università, ordini professionali e fornitori ([#12](https://github.com/hermescenter/valutazionecomparativa/issues/12)).
</div>

<div class="vc-fase" markdown="1">
## Fase 2 · Fotografia di partenza
<span class="vc-quando">gennaio – febbraio 2027</span> · obiettivi 2, 3

- {:.da} Analisi su un campione: dove le PA pubblicano oggi le valutazioni ([#14](https://github.com/hermescenter/valutazionecomparativa/issues/14)).
- {:.corso} Schema della base dati e archivio dei documenti: prima versione con il crawler, [base dati](base-dati.html) online ([#15](https://github.com/hermescenter/valutazionecomparativa/issues/15)).
- {:.corso} Programma di raccolta ([crawler](crawler.html), `raccolta/`): v0.1 sui documenti trovati con ricerche web; poi sui siti degli enti con il crawler di Transparency Monitor ([#16](https://github.com/hermescenter/valutazionecomparativa/issues/16)).
- {:.corso} Fotografia **prima** della riforma: quante valutazioni sono pubbliche oggi e dove ([#17](https://github.com/hermescenter/valutazionecomparativa/issues/17)); dal 14/12/2026 corpo di almeno 500 acquisti di software con il loro atto e [primi numeri](numeri.html) su art. 68 e valutazione comparativa ([#53](https://github.com/hermescenter/valutazionecomparativa/issues/53)).
- {:.corso} Iter del riordino del CAD (Atto del Governo n. 476, parere atteso entro l'11/1/2027) e modello standard AgID ([#18](https://github.com/hermescenter/valutazionecomparativa/issues/18)).
- {:.da} Coinvolgimento dei Responsabili per la transizione digitale e di enti pilota ([#13](https://github.com/hermescenter/valutazionecomparativa/issues/13)).
</div>

<div class="vc-fase" markdown="1">
## Fase 3 · Campagna di accesso civico e cruscotto
<span class="vc-quando">gennaio – aprile 2027</span> · obiettivi 3, 4

- {:.corso} Regola di selezione (decisione dell'11/12/2026): **tutti gli enti che dal 2024 hanno acquistato software**, anche in cloud o SaaS, con **al massimo 10 CIG per ente** (uno Microsoft, uno Google, uno per gestionale principale, il resto per importo; il SaaS è software, il cloud senza software no), dai dati dell'Osservatorio sulla spesa ICT; estrazione dell'11/12/2026: 11.713 enti e 44.594 CIG; elenco dei gestionali da confermare ([#19](https://github.com/hermescenter/valutazionecomparativa/issues/19)).
- {:.corso} [Modello di richiesta](campagna/modello-richiesta.html) che spiega in modo collaborativo le novità del CAD, la giurisprudenza e gli scopi del progetto, nel testo e in allegato: bozza 0.5 dell'11/12/2026 (fino a 10 CIG), revisione legale in corso ([#20](https://github.com/hermescenter/valutazionecomparativa/issues/20)).
- {:.corso} Campagna in Accesso Civico Online con prova a secco: categoria di richiesta e schema di estrazione pronti l'11/12/2026; partenza prevista a gennaio 2027 ([#21](https://github.com/hermescenter/valutazionecomparativa/issues/21)). **Gli invii partono solo dopo che il decreto di riordino del CAD è definitivo e pubblicato.**
- {:.corso} [Cruscotto](cruscotto.html) di conformità: primo ciclo dal 10/12/2026 con analisi LLM requisito per requisito, revisione umana e segnalazione degli errori; poi: quanti enti pubblicano, con quale qualità, come cambia dopo la riforma ([#22](https://github.com/hermescenter/valutazionecomparativa/issues/22)).
</div>

<div class="vc-fase" markdown="1">
## Fase 4 · Strumenti per chi scrive la valutazione
<span class="vc-quando">marzo – giugno 2027</span> · obiettivi 7, 8

- {:.da} Analisi: dalla spesa ICT dell'Osservatorio alle categorie di soluzioni e alle alternative open source ([#23](https://github.com/hermescenter/valutazionecomparativa/issues/23)); riuso del tool AgID/Nexa, già descritto in [Linee guida e modelli](ricerca/linee-guida-e-modelli.html) ([#27](https://github.com/hermescenter/valutazionecomparativa/issues/27)).
- {:.da} Indice locale del catalogo Developers Italia e del catalogo UE ([#24](https://github.com/hermescenter/valutazionecomparativa/issues/24)).
- {:.fatto} [Requisiti per un documento di valutazione comparativa](requisiti.html): versione 0.1, poi 0.2 dopo una revisione critica su documenti reali 0.3 dopo la revisione di quattro LLM di terze parti (10/12/2026), 0.4 senza la sezione sulla sovranità digitale e con un tono più sobrio (11/12/2026), 0.5 con tre risposte separate: completezza, conformità formale alle tre fasi delle Linee guida con lo sforzo di ciascuna, merito (12/12/2026).
- {:.corso} Istruzioni per LLM (skill 0.5 nel repository, riviste da un agente critico e da un pannello di LLM di terze parti) per **valutare** un documento ([#25](https://github.com/hermescenter/valutazionecomparativa/issues/25)) e per **scriverne** uno nuovo ([#26](https://github.com/hermescenter/valutazionecomparativa/issues/26)).
- {:.fatto} Pagina [Gli skill per LLM](skill.html): che cos'è uno skill e come usare i due skill del progetto con Claude, ChatGPT, Gemini, Mistral, Copilot e modelli locali, con esempi (11/12/2026).
- {:.da} Applicazione con procedura guidata che propone le alternative open source ([#28](https://github.com/hermescenter/valutazionecomparativa/issues/28)).
- {:.da} Interfacce web per gli skill di analisi e di produzione, con la scelta di dove gira il modello: dentro lo strumento LLM dell'utente, Gemini Nano nel browser (esperimento), ponte verso altre API con la chiave dell'utente, LLM sul nostro server; niente applicazione da installare. Priorità bassa ([#30](https://github.com/hermescenter/valutazionecomparativa/issues/30), scenari [#34](https://github.com/hermescenter/valutazionecomparativa/issues/34)-[#37](https://github.com/hermescenter/valutazionecomparativa/issues/37)).
- {:.da} Prove con gli enti pilota.
</div>

<div class="vc-fase" markdown="1">
## Fase 5 · Monitoraggio continuo
<span class="vc-quando">da luglio 2027</span>

- {:.da} Aggiornamento periodico della base dati e del cruscotto, rapporti pubblici, strumenti allineati al modello AgID ([#29](https://github.com/hermescenter/valutazionecomparativa/issues/29)).
- {:.da} Coinvolgimento degli stakeholder continuo: nuove adesioni, collaborazione con AgID e con le istituzioni ([#9](https://github.com/hermescenter/valutazionecomparativa/issues/9)).
</div>

<div class="vc-fase" markdown="1">
## Fase 6 · Analisi economica ed econometrica
<span class="vc-quando">2027 (date da definire)</span> · obiettivo 10 ([#60](https://github.com/hermescenter/valutazionecomparativa/issues/60))

Analisi economiche ed econometriche collegate al costo totale di possesso (TCO) dei documenti di valutazione comparativa. Richiesta di Fabio del 14/12/2026.

- {:.da} Knowledge base italiana e internazionale sull'economia del software pubblico: TCO, riuso, open source, lock-in ([#61](https://github.com/hermescenter/valutazionecomparativa/issues/61)).
- {:.da} Lacune della ricerca ([#62](https://github.com/hermescenter/valutazionecomparativa/issues/62)).
- {:.da} Metodologia di analisi economica consolidata e versionata ([#63](https://github.com/hermescenter/valutazionecomparativa/issues/63)).
- {:.da} Software aperto per la valutazione economica dei progetti software e infrastrutturali ([#64](https://github.com/hermescenter/valutazionecomparativa/issues/64)).
- {:.da} Scenari: vantaggio o svantaggio economico delle scelte nelle valutazioni comparative ([#65](https://github.com/hermescenter/valutazionecomparativa/issues/65)).
- {:.da} Rendiconto tecnico-economico per le Corti dei conti, con linee guida di valutazione della spesa ICT e i rischi di danno erariale ([#66](https://github.com/hermescenter/valutazionecomparativa/issues/66)).
- {:.da} Campagna di informazione verso le Corti dei conti nazionali e regionali, con invii approvati da Fabio ([#67](https://github.com/hermescenter/valutazionecomparativa/issues/67)).
- {:.da} Webinar a guida dell'avv. Marco Ciurcina con specialisti di settore ([#68](https://github.com/hermescenter/valutazionecomparativa/issues/68)).
- {:.da} Base dati di valutazioni comparative **pre-fatte, pro open source**, per tutte le soluzioni più usate che hanno alternative open source ([#69](https://github.com/hermescenter/valutazionecomparativa/issues/69)).
- {:.da} **Stima del risparmio mancato** negli acquisti in convenzione e in affidamento diretto di cui si sa che cosa è stato comprato, con un'incertezza dichiarata. Si fa solo dopo #69 e dopo i modelli econometrici (#63-#65) ([#70](https://github.com/hermescenter/valutazionecomparativa/issues/70)). Serve a due cose: alle comunicazioni agli enti di [Preferiamo Software Libero](https://preferiamosoftwarelibero.it/) (versioni 0.2 e 0.3) e al rendiconto per le Corti dei conti regionali sulle opportunità di risparmio mancate (#66, #67). Ogni invio richiede l'approvazione di Fabio.
</div>

<div class="vc-fase" markdown="1">
## Fase 7 · Documenti di riferimento
<span class="vc-quando">dal 15/12/2026</span> · obiettivo 11 ([#73](https://github.com/hermescenter/valutazionecomparativa/issues/73)) · [roadmap dedicata]({{ '/riferimenti.html' | relative_url }})

Valutazioni comparative di riferimento per le soluzioni proprietarie più usate nella PA, a partire da Microsoft 365 e Google Workspace (D-39). Richiesta di Fabio del 15/12/2026; seguito di #69.

- {:.fatto} Obiettivi iniziali: Microsoft 365 e Google Workspace; la prima classifica per spesa è ritirata ([#74](https://github.com/hermescenter/valutazionecomparativa/issues/74)).
- {:.fatto} Ricerca dei lavori già fatti in Italia e in Europa e [pagina delle fonti e del metodo]({{ '/riferimenti/fonti.html' | relative_url }}): fonti verificate sull'originale, ciascuna con la parte del metodo che riusa ([#80](https://github.com/hermescenter/valutazionecomparativa/issues/80)).
- {:.corso} Metodo di costruzione: analisi funzionale, alternative, TCO, costo di uscita, casi studio ([#75](https://github.com/hermescenter/valutazionecomparativa/issues/75)).
- {:.corso} Documento su Microsoft 365, [bozza 0.1]({{ '/riferimenti/microsoft-365.html' | relative_url }}): 177 requisiti, 5 alternative requisito per requisito, TCO e costo di uscita ([#77](https://github.com/hermescenter/valutazionecomparativa/issues/77)); selezione delle alternative con metodo e [registro]({{ '/riferimenti/selezione.html' | relative_url }}) ([#85](https://github.com/hermescenter/valutazionecomparativa/issues/85)); poi Google Workspace ([#78](https://github.com/hermescenter/valutazionecomparativa/issues/78)).
- {:.da} Base di conoscenza e skill LLM che vi si appoggia ([#76](https://github.com/hermescenter/valutazionecomparativa/issues/76)).
- {:.da} Le altre soluzioni, un ticket ciascuna; revisione di esperti e pubblicazione come dati aperti.
</div>

