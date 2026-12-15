---
title: Documenti di riferimento
description: "Programma e roadmap dei documenti di valutazione comparativa di riferimento per le 20 soluzioni software proprietarie con più spesa nella PA: analisi funzionale, alternative open source, TCO e costo di uscita, casi studio, con le fonti di ogni affermazione."
last_modified_at: 2026-12-15
---

# Documenti di riferimento

Stato al **15/12/2026**: programma avviato ([#73]({{ site.repo }}/issues/73)). Seguito di [#69]({{ site.repo }}/issues/69), dentro l'obiettivo 10 ([#60]({{ site.repo }}/issues/60)).

## Che cosa sono

Un **documento di riferimento** è una valutazione comparativa già fatta, scritta secondo le [Linee guida AgID]({{ '/ricerca/linee-guida-e-modelli.html' | relative_url }}) e i nostri [requisiti]({{ '/requisiti.html' | relative_url }}), per una soluzione proprietaria molto acquistata dalle PA. Per ciascuna:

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

- {:.corso} **A. Le 20 soluzioni** proprietarie con più spesa, dai CIG ANAC dal 2024 ([#74]({{ site.repo }}/issues/74)).
- {:.da} **B. Metodo** di costruzione, versionato: schema del documento, regole delle fonti, analisi funzionale, alternative, TCO e costo di uscita, casi studio ([#75]({{ site.repo }}/issues/75)).
- {:.da} **C. Pilota** completo su Microsoft 365 / Office, per collaudare il metodo ([#77]({{ site.repo }}/issues/77)).
- {:.da} **D. Base di conoscenza** in `dati/riferimenti/` e **skill LLM** che vi si appoggia ([#76]({{ site.repo }}/issues/76)).
- {:.da} **E. Le altre soluzioni** della classifica, un ticket ciascuna aperto quando si inizia.
- {:.da} **F. Revisione** di esperti per dominio e pubblicazione come dati aperti (CC BY-SA 4.0).

</div>

## Le 20 soluzioni (proposta 0.1)

Spesa per acquisti dal 2024 al {{ site.data.riferimenti.aggiornato }}, dai dati aperti ANAC dei CIG ([#74]({{ site.repo }}/issues/74)). In tutto **{{ site.data.riferimenti.totale_m }} milioni di euro**. «R» indica le soluzioni chieste da Fabio, nell'elenco a prescindere dalla spesa. Le alternative sono una **prima lista da verificare** nel lavoro su ciascun documento.

<div class="table-responsive" markdown="1">

| n. | soluzione | acquisti (M€) | CIG | alternative open source da valutare |
|---:|---|---:|---:|---|
{% for s in site.data.riferimenti.soluzioni %}| {{ s.n }} | **{{ s.nome }}**{% if s.richiesta %} · R{% endif %}{% if s.nota != "" %}<br><small>{{ s.nota }}</small>{% endif %} | {{ s.euro_m }} | {{ s.cig }} | {{ s.alternative | join: ", " }} |
{% endfor %}

</div>

{{ site.data.riferimenti.nota_ea }}

**Fuori dall'elenco, per ora:**
{% for f in site.data.riferimenti.fuori %}
- {{ f.voci }} ({{ f.euro_m }} M€): {{ f.motivo }}.{% endfor %}

### Come è fatta la classifica

- **Fonte:** dati aperti ANAC dei CIG pubblicati dal 1/1/2024, dalla copia completa dell'[Osservatorio sulla spesa ICT](https://analisi-spesa-ict.mxmap.it/), usata senza modificarla.
- **Prodotti:** un dizionario di 48 prodotti proprietari, con le espressioni cercate nell'oggetto della gara e del lotto (`strumenti/riferimenti/prodotti.yaml`).
- **Acquisti e massimali:** si contano gli acquisti, compresi i contratti derivati da convenzioni e accordi quadro. I CIG di Consip, CRUI e degli altri aggregatori che istituiscono una convenzione o un accordo quadro sono **massimali**, cioè tetti e non spesa, e restano a parte. La formazione è a parte.
- **Importi corretti** con la tavola dei tetti e degli errori d'importo dell'Osservatorio sulla spesa ICT. Due importi non plausibili sono corretti a mano, con il motivo scritto.
- **Limiti:** è una ricerca di testo, non una certificazione.
  - Un oggetto che comprende altro (per esempio un intero datacenter con licenze Esri) conta per intero.
  - Un CIG che cita più prodotti conta per ciascuno.
  - L'oggetto spesso non dice il prodotto («licenze Oracle», «accordo Microsoft»).
  - I CIG oltre 50 M€ sono elencati per un controllo sugli atti.
- **Dati:** `dati/riferimenti/classifica.csv` e `dati/riferimenti/soluzioni.yaml` (CC BY-SA 4.0); programmi `strumenti/riferimenti/classifica.py` e `soluzioni.py`.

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

Il metodo definitivo è in [#75]({{ site.repo }}/issues/75).
