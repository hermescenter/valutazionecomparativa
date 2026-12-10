# Decisioni

Ogni voce: data, chi decide, cosa, perché. Una **proposta** resta tale finché Fabio non decide.

## Prese

| id | data | chi | decisione | perché |
|---|---|---|---|---|
| D-01 | 10/12/2026 | Fabio | Il progetto si chiama «Valutazione Comparativa», sta sotto l'organizzazione GitHub `hermescenter`, dominio previsto `valutazionecomparativa.it`. | Richiesta iniziale (BRIEF.md). |
| D-02 | 10/12/2026 | Fabio | Prima pubblicazione su GitHub Pages, poi sul Caddy di Hermes Center con utente dedicato `valutazionecomparativa`. | Richiesta iniziale. |
| D-03 | 10/12/2026 | Fabio | Stile Bootstrap Italia / Developers Italia, **Bootstrap Italia in copia locale** e non da CDN. | Dal CDN il layout saltava (lezione del 10/12/2026 su Accesso Civico Online). |
| D-04 | 10/12/2026 | Fabio | Logo: niente bilancia («ricorda la giustizia»); serve un simbolo che richiami la **valutazione tecnica di software in una procedura di acquisto**. Adottato: documento con `</>` e matrice comparativa con spunte verdi. | Commento di Fabio sulla prima bozza. |
| D-05 | 10/12/2026 | Fabio | Il dominio si registra con l'API reseller Internet.bs (`~/domains.py`), come per eu-china-commons.eu. | Indicazione di Fabio. La registrazione richiede comunque il suo ok su dominio e importo (vedi A-01). |

## Aperte (proposte in attesa di Fabio)

| id | domanda | proposta |
|---|---|---|
| A-01 | Registrare `valutazionecomparativa.it`: intestatario (Hermes Center come associazione? Fabio come persona fisica?), durata e importo. | Libero al 10/12/2026. 5,99 €/anno + rinnovo 7,19 €/anno. Il credito di 9,29 € copre 1 anno. Proposta: 1 anno intestato a Hermes Center, poi i record DNS verso il nostro server (o GitHub Pages in attesa). |
| A-02 | Licenze. | Codice AGPL-3.0; dati e testi CC BY-SA 4.0; kit di identità CC BY 4.0. |
| A-03 | Organizzazioni che sostengono l'iniziativa oltre a Hermes Center. | Segnaposto «in attesa di conferma» nella pagina Chi siamo. |
| A-04 | Canale Telegram (pubblico o gruppo di discussione? nome utente) e bot (username). | Canale pubblico `@valutazionecomparativa` + gruppo di discussione collegato. Bot `@ValutazioneComparativaBot` (da verificare se libero). Testi e avatar pronti nel kit. |
| A-05 | Statistiche GoatCounter: nuovo sito sull'istanza di stats.mxmap.it (come eu-china-commons.eu)? | Sì: `stats.valutazionecomparativa.it` dopo il dominio. Per GitHub Pages si può usare subito un sito collegato su stats.mxmap.it. |
| A-06 | Pubblicazione sul server: blocco Caddy e aggiornamento del sito (cron o webhook). | Configurazione pronta in `deploy/`, non applicata. Serve l'ok su Caddy e sul cron (i cron sono sospesi per la migrazione). |
| A-07 | Campagna FOIA (#4): forma corretta per «informare gli enti della comunità». | L'istanza di accesso civico resta solo una richiesta di accesso. L'eventuale informazione sulla comunità va in una comunicazione separata e non massiva, oppure in una riga neutra con il link al sito. Serve la revisione legale. |
