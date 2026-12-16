---
title: Documenti di riferimento
description: "Programma e roadmap dei documenti di valutazione comparativa di riferimento per le soluzioni software proprietarie più usate nella PA, a partire da Microsoft 365 e Google Workspace: analisi funzionale, alternative open source, TCO e costo di uscita, casi studio, con le fonti di ogni affermazione."
last_modified_at: 2026-12-16
---

# Documenti di riferimento

Stato al **15/12/2026**: programma avviato, **obiettivi iniziali Microsoft 365 e Google Workspace** ([#73]({{ site.repo }}/issues/73)). Seguito di [#69]({{ site.repo }}/issues/69), dentro l'obiettivo 10 ([#60]({{ site.repo }}/issues/60)).

## Che cosa sono

Un **documento di riferimento** è una valutazione comparativa già fatta, scritta secondo le [Linee guida AgID]({{ '/ricerca/linee-guida-e-modelli.html' | relative_url }}) e i nostri [requisiti]({{ '/requisiti.html' | relative_url }}), per una soluzione proprietaria molto acquistata dalle PA. Si comincia da **Microsoft 365** e **Google Workspace**. Per ciascuna:

1. un'**analisi funzionale di dettaglio** della soluzione, da fonti pubbliche citate;
2. **più alternative open source** (e a riuso, se ci sono) che fanno le stesse cose;
3. per ogni alternativa una **valutazione comparativa estesa**: funzioni, aspetti tecnici, **costo complessivo (TCO)** sul ciclo di vita e **costo di uscita** (lock-in), con **casi studio** di PA italiane ed europee.

Ogni affermazione ha una fonte: norme, documentazione dei produttori, schede delle convenzioni Consip, capitolati, studi, casi reali. Ciò che non è verificato si scrive **[da verificare]**.

Un ente non copia il documento: lo **adatta** al suo caso (esigenze, dimensioni, contratti in corso). Lo [skill di produzione]({{ '/skill.html' | relative_url }}) parte dal documento di riferimento invece che da zero.

## Perché

- Danno agli enti una base solida, con fonti, per una valutazione comparativa vera.
- Sono il primo prerequisito della **stima del risparmio mancato** ([#70]({{ site.repo }}/issues/70)), insieme ai modelli economici ([#63]({{ site.repo }}/issues/63)-[#65]({{ site.repo }}/issues/65)) (decisione D-37).
- Il **metodo** con cui si costruiscono conta quanto i documenti: ciò che impariamo entra nello skill LLM.

## Roadmap

<p class="vc-legenda"><span class="vc-voce fatto">fatto</span> <span class="vc-voce corso">in corso</span> <span class="vc-voce">da fare</span> · aggiornato al 15/12/2026</p>

<div class="vc-fase" markdown="1">

- {:.fatto} **A. Obiettivi iniziali:** Microsoft 365 e Google Workspace (decisione D-39). Una prima classifica per spesa dai CIG ANAC è stata ritirata perché classificava male i prodotti ([#74]({{ site.repo }}/issues/74)).
- {:.fatto} **A2. Lavori già fatti:** ricerca in Italia e in Europa; le fonti più autorevoli, verificate sull'originale, e la parte del metodo che ciascuna dà sono nella pagina [Microsoft 365 e Google Workspace: le fonti e il metodo]({{ '/riferimenti/fonti.html' | relative_url }}) ([#80]({{ site.repo }}/issues/80)).
- {:.corso} **B. Metodo** di costruzione, versionato: schema del documento, regole delle fonti, analisi funzionale, alternative, TCO e costo di uscita, casi studio ([#75]({{ site.repo }}/issues/75)).
- {:.corso} **C. I primi due documenti:** [Microsoft 365, bozza 0.1]({{ '/riferimenti/microsoft-365.html' | relative_url }}) (177 requisiti, 5 alternative, TCO e costo di uscita); Microsoft 365 ([#77]({{ site.repo }}/issues/77)) e Google Workspace ([#78]({{ site.repo }}/issues/78)), per collaudare il metodo. Le alternative sono in gran parte le stesse.
- {:.da} **D. Base di conoscenza** in `dati/riferimenti/` e **skill LLM** che vi si appoggia ([#76]({{ site.repo }}/issues/76)).
- {:.da} **E. Le altre soluzioni** più usate, scelte dopo i primi due documenti, un ticket ciascuna.
- {:.da} **F. Revisione** di esperti per dominio e pubblicazione come dati aperti (CC BY-SA 4.0).

</div>

## Obiettivi iniziali

| soluzione | che cosa comprende | alternative open source da valutare (prima lista) | ticket |
|---|---|---|---|
| **Microsoft 365** | Office (Word, Excel, PowerPoint), Exchange Online, Teams, SharePoint, OneDrive | LibreOffice, Collabora Online, OnlyOffice, Nextcloud Hub, openDesk, La Suite numérique | [#77]({{ site.repo }}/issues/77) |
| **Google Workspace** | Gmail, Calendar, Drive, Docs, Sheets, Slides, Meet, Chat | Nextcloud Hub, Collabora Online, OnlyOffice, openDesk, La Suite numérique, Jitsi, Matrix | [#78]({{ site.repo }}/issues/78) |

Le alternative si verificano nel lavoro su ciascun documento.

## Schema del documento (proposta 0.1)

1. Scopo e perimetro; esigenze tipiche di una PA, descritte per **funzioni**, senza marchi.
2. Analisi funzionale della soluzione proprietaria.
3. Ricerca delle alternative: riuso (Developers Italia), open source (Developers Italia, catalogo europeo), con i parametri di qualità delle Linee guida.
4. Matrice funzionale, requisito per requisito, per ogni alternativa.
5. Valutazione tecnica: interoperabilità, formati aperti, sicurezza, protezione dei dati, accessibilità, cloud (classificazione ACN).
6. **TCO** sul ciclo di vita, con lo stesso perimetro per tutte: licenze o abbonamenti, infrastruttura, migrazione, formazione, assistenza, uscita; con la fonte dei prezzi.
7. **Costo di uscita e lock-in**: formati, dati, integrazioni, competenze, contratti.
8. Casi studio con fonti.
9. Conclusioni per scenario (ente piccolo, medio, grande) e limiti.

Il metodo definitivo è in [#75]({{ site.repo }}/issues/75). Non parte da zero: per ogni parte riusa la fonte migliore già esistente (matrice funzionale di Zurigo e BFH, prove d'uso della Cancelleria federale svizzera, modello del costo di uscita di Digdir, costo per postazione della Cour des comptes, DPIA olandesi, schema di sovranità della Commissione europea). La mappa completa è nella pagina [le fonti e il metodo]({{ '/riferimenti/fonti.html' | relative_url }}).
