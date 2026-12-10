---
title: Linee guida AgID e modelli per la valutazione comparativa
description: "Cosa chiedono davvero le Linee guida AgID sulla valutazione comparativa (art. 68 CAD), quali modelli e strumenti esistono, cosa dice lo schema di riforma AG 476 su un catalogo europeo e quali criteri ufficiali esistono per la sovranità digitale."
---

# Linee guida AgID e modelli per la valutazione comparativa

Data di consultazione di tutte le fonti: **10/12/2026**. Questo documento completa [Fonti e quadro normativo](fonti.html).

Regola del documento: ogni affermazione ha il link a una fonte primaria che abbiamo aperto. Se non siamo riusciti a verificarla, accanto c'è **[da verificare]**.

Abbreviazioni:
- **LG** = *Linee guida su acquisizione e riuso di software per le pubbliche amministrazioni* (AgID, 9/5/2019). Per comodità, i link usano la [versione web «stabile» su Docs Italia](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html).
- **AG 476** = schema di decreto legislativo di riforma del CAD ([testo](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf); [relazione](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf)).

---

## 1. Cosa offre AgID come modelli e strumenti

### In breve

- **Non esiste un modello obbligatorio di valutazione comparativa.** Le LG descrivono un percorso, non un modulo. Il documento delle esigenze e quello che motiva l'impossibilità di usare riuso od open source sono «senza vincoli di forma» ([§2.4](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-1-individuazione-delle-esigenze.html); [§2.5.7](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-7-accertamento-impossibilita)).
- **Il «modello standard AgID» previsto dall'AG 476 non esiste ancora.** Lo schema lo prevede: la valutazione va «redatta, secondo un modello standard definito da AgID» (AG 476, art. 6, c. 1, lett. a), n. 1). Non abbiamo trovato alcun modello pubblicato da AgID: né sulla pagina [Linee guida AgID](https://agid.gov.it/it/linee-guida), né su Developers Italia, né nei repository AgID. La relazione all'AG 476 fa riferimento solo a «metodologie e strumenti di supporto» già esistenti, sviluppati con il Nexa Center ([relazione, commento all'art. 6](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf)). Lo schema, poi, non è ancora legge. **[da verificare dopo l'adozione definitiva del decreto]**
- Quello che esiste (tutto **facoltativo**) è elencato qui sotto.

### 1.1 Gli allegati delle Linee guida

Le LG hanno cinque allegati. Nessuno è un modulo da compilare per la valutazione comparativa. Quattro sono guide tecniche sul riuso. L'Allegato E è una tabella riassuntiva.

| Allegato | Contenuto | Utile per la valutazione comparativa? |
|---|---|---|
| [A – Guida alla pubblicazione di software come open source](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-a-guida-alla-pubblicazione-open-source-di-software-realizzato-per-la-pa.html) | Come rilasciare il codice: code hosting, licenza, README, documentazione, tempi di rilascio, sicurezza, registrazione su Developers Italia con `publiccode.yml`. Usa le parole chiave MUST/SHOULD/MAY | Sì, per gli obblighi **dopo** la scelta (sez. 2.7). Le LG chiedono di allegarla al capitolato ([§3.7.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/sviluppo-di-software-ex-novo.html#rilascio-di-nuovo-software-sotto-licenza-aperta)) |
| [B – Guida alla manutenzione di software open source](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-b-guida-alla-manutenzione-di-software-open-source.html) | Come rilasciare le modifiche fatte durante la manutenzione | Indiretto. Va allegata ai capitolati di manutenzione ([§3.8.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/manutenzione-di-un-software-da-parte-dell-amministrazione-titolare.html#rilascio-sotto-licenza-aperta-delle-modifiche)) |
| [C – Guida alle licenze Open Source](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-c-guida-alle-licenze-open-source.html) | Tipi di licenza (permissive, copyleft, Creative Commons) e compatibilità | Sì, per la Fase 2.4 (verifica della licenza) |
| [D – Guida alla presa in riuso di software open source](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-d-guida-alla-modifica-di-software-open-source-preso-a-riuso-o-di-terzi.html) | Come modificare software preso a riuso, come interagire con il manutentore | Sì, dopo una scelta di riuso. Va allegata al capitolato ([§3.9.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/riuso-di-un-software-o-utilizzo-di-un-software-open-source.html#modifiche-ad-un-software-a-riuso-o-open-source)) |
| [E – Tabella sinottica degli elementi necessari al percorso decisionale](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-e-tabella-sinottica-degli-elementi-necessari-al-percorso-decisionale.html) | Per ognuna delle 6 soluzioni dell'art. 68 dice quali obblighi scattano (vedi sotto) | Sì: è la cosa più vicina a una «check-list» |

**Cosa dice l'Allegato E.** Ci sono 6 righe (le soluzioni a–f dell'art. 68) e 8 colonne di obblighi. Ecco gli obblighi da applicare a ogni soluzione:

| Soluzione (art. 68 c. 1) | Mettere a riuso (art. 69 c. 1) | Acquisire la titolarità (art. 69 c. 2) | Valutazione economica TCO (art. 68 c. 1-bis) | Valutazione tecnica, interoperabilità, sicurezza, privacy, livelli di servizio |
|---|---|---|---|---|
| a) sviluppato per conto della PA | Sì | Sì | Sì, «con l'esclusione dell'acquisto» | Sì |
| b) riuso di software della PA | Sì, «solo in caso di modifica» | Sì | Sì, «con l'esclusione dell'acquisto» | Sì |
| c) software libero / open source | Sì, «solo in caso di modifica» | No | Sì, «con l'esclusione dell'acquisto» | Sì |
| d) cloud | Sì, «solo per il software già di proprietà o implementato ad hoc per la PA» | idem | Sì | Sì |
| e) proprietario con licenza d'uso | No, «ad eccezione del software creato per rendere possibile l'interoperabilità applicativa (ad esempio API)» | idem | Sì | Sì |
| f) combinazione | Sì, solo per il software di proprietà o fatto ad hoc | idem | Sì | Sì |

L'intestazione dell'Allegato E collega la «valutazione tecnica» al comma 1-ter. Le altre colonne le collega al comma 1-bis.

- **Licenza:** il repository sorgente delle LG ([italia/lg-acquisizione-e-riuso-software-per-pa-docs](https://github.com/italia/lg-acquisizione-e-riuso-software-per-pa-docs)) dichiara la licenza **CC0-1.0**. L'ultimo push risale al 3/11/2020 (dato da API GitHub).
- **Data:** 9/5/2019 ([PDF AgID](https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf), frontespizio).

### 1.2 Il tool AgID/Nexa (fogli di calcolo) – repository `AgID/ccros-valcomp`

Fonte: [github.com/AgID/ccros-valcomp](https://github.com/AgID/ccros-valcomp). L'abbiamo scaricato con `git clone --depth 1` e letto file per file.

- **Autori:** Centro di Competenza Riuso e Open Source (CCROS) di AgID con il Nexa Center del Politecnico di Torino. Hanno contribuito le Regioni Piemonte, Veneto, Emilia-Romagna, Marche e Molise e il Comune di Firenze (README).
- **Licenza:** AGPL-3.0 per i fogli di calcolo, CC BY 4.0 per la documentazione (README; file `LICENSE` e `documentation/LICENSE`).
- **Date:**
  - guida alla compilazione: «Data rilascio: 14/04/2020, Versione 1.0» (PDF);
  - `releaseDate` nel `publiccode.yml`: 11/2/2021, anche data dell'ultimo commit;
  - ultimo push sul repository: 1/7/2021 (API GitHub).
- **Stato:** `developmentStatus: stable`. Il repository non è archiviato.

**Struttura del repository**

```
tool/SPCL4-AgID-CCROS-Valutazione comparativa tecnico-economica-vers V1.0.ods
tool/SPCL4-AgID-CCROS-Pesi criteri di valutazione V1.0.ods
documentation/manual.md   (guida alla compilazione, anche in PDF)
images/Tab01..Tab15.png    (schermate dei fogli)
publiccode.yml, AUTHORS.md, CREDITS.md, LICENSE
```

**Foglio 1 – «Valutazione comparativa tecnico-economica».** È pensato per tre software (A, B, C), ma si possono aggiungere colonne. Le schede sono sei:

1. **Prodotti_selezionati:** nome, titolarità, manutentore, sito.
2. **Requisiti_funzionali_e_non:** elenco dei requisiti (RF, RNF) con un peso e la «% copertura» per ogni software. Il totale è una media pesata. La guida dice: «È lasciato alla Pubblica Amministrazione valutante decidere la percentuale di copertura dei requisiti al di sotto della quale è inutile proseguire» ([manual.md, §3](https://github.com/AgID/ccros-valcomp/blob/master/documentation/manual.md)).
3. **Criteri:** dieci gruppi. Quelli con l'asterisco sono obbligatori «in quanto corrispondono ai requisiti imposti dalla normativa vigente» (manual.md, §1).
   - *Interoperabilità** (4 voci sì/no): protocolli del Modello di interoperabilità (ModI, §2.3–2.4); open data nei formati del ModI (§2.7.2); semantica e ontologie della PA; interoperabilità con gli ecosistemi della PA.
   - *Protezione dati** (3 voci sì/no): anonimizzazione o pseudonimizzazione; crittografia; cancellazione definitiva dei dati.
   - *Sicurezza** (2 voci sì/no): protocolli di autenticazione e autorizzazione del ModI (§2.2.3); integrità e confidenzialità (§2.2.4).
   - *Accessibilità** (scelta unica): non conforme / parzialmente conforme / del tutto conforme (punteggio 0-1-2).
   - *Manutentore* (scelta unica): nessun manutentore esterno (0), manutentori sul mercato (1), manutentore in-house o nella PA (2).
   - *Supporto* (sì/no): accordi con terzi per installazione e personalizzazione; soggetti in grado di dare supporto. Se il supporto non serve si scrive «nonec» e il punteggio vale 3.
   - *Dipendenze:* numero di dipendenze proprietarie e open source. Formula: `2 × proprietarie + open source`. Più è alto, peggio è.
   - *Competenze PA* (scelta unica): nessuna / limitata / eccellente (0-1-2).
   - *Numero PA:* PA che usano il software più PA interessate.
   - *Vitalità:* giorni dall'ultimo commit, commit, contributori e release negli ultimi 3 anni. Pesi fissi: 0,3 / 0,4 / 0,15 / 0,15.
4. **TCO:** voci in euro.
   - *Capex:* sviluppo, integrazione, hardware (con sotto-voci), adeguamento alle specifiche, verifica di conformità, progettazione, installazione, migrazione dati, formazione.
   - *Opex annuali:* canone SaaS, licenze, consulenza, manutenzione, danni e mancato servizio, servizi di interoperabilità, di rete e di sicurezza.
   - *Parametri:* durata (default 5 anni) e «numero di PA che dividono i costi».
   - Formula del totale: `(capex + durata × opex) / numero PA`. La guida dice che il TCO «è da compilare obbligatoriamente per l'articolo 68 comma 1 bis del CAD», ma non tutte le voci sono obbligatorie (manual.md, §5).
5. **Comparazione:** riga dei pesi (12 criteri: TCO, Interoperabilità, Protezione dati, Sicurezza, Accessibilità, Copertura requisiti, Manutentore, Supporto, Dipendenze, Competenze PA, Numero PA, Vitalità) e classifica finale.
6. **TOPSISCalc:** il metodo multicriterio **TOPSIS**, in 4 passi:
   - normalizzazione vettoriale;
   - norma pesata;
   - soluzione ideale migliore e peggiore;
   - punteggio = distanza dal peggiore / (distanza dal migliore + distanza dal peggiore).

   **TCO e Dipendenze** sono criteri di «costo»: il migliore è il valore minimo. Tutti gli altri sono di «beneficio». Lo abbiamo verificato leggendo le formule MIN/MAX del file ODS.

**Foglio 2 – «Pesi criteri di valutazione».** Ha due schede.
- *Legenda:* 9 macro-categorie di software (Gestione progetti, Comunicazione, Ufficio e contabilità, Sviluppo software, Applicazioni scientifiche e di ingegneria, Multimedia, Ludicizzazione, Sicurezza, Altro). Per ognuna dà i pesi dei 12 criteri.
- *Categorie e pesi:* collega le categorie del catalogo Developers Italia (`accounting`, `crm`, `document-management`, ecc.) a una macro-categoria.

Come funzionano i pesi:
- i sei criteri di «conformità alla normativa» (TCO, interoperabilità, protezione dati, sicurezza, accessibilità, copertura requisiti) pesano sempre **1**;
- i criteri di «qualità» pesano da 0,5 a 1, secondo la categoria. Per esempio, per «Gestione progetti»: manutentore 0,7, supporto 0,7, dipendenze 0,5, competenze 0,7, numero PA 0,6, vitalità 0,8.

Le categorie `mobile-payment` e `office` non hanno pesi completi (dato letto dal file).

**Limiti che abbiamo notato leggendo le formule** (nostra analisi, non di AgID):
- nelle schede Interoperabilità, Protezione dati e Sicurezza una cella **vuota conta come «sì»** (`COUNTIF(...;"si")+COUNTIF(...;"")`);
- il tool confronta solo soluzioni a riuso od open source («utile per svolgere una valutazione comparativa tecnica ed economica di software a riuso o open source», manual.md §1). Non copre la Macro fase 3 (proprietario contro sviluppo ex novo);
- non produce un documento testuale con le motivazioni: dà solo punteggi e classifica.

### 1.3 La nuova web app (beta, 2026) – `teamdigitale/devita-ccros-valcomp-software-pa`

È una novità rispetto a [fonti.md](fonti.html). La guida di Developers Italia la indica tra i «materiali e strumenti».

- **Web app:** [teamdigitale.github.io/devita-ccros-valcomp-software-pa](https://teamdigitale.github.io/devita-ccros-valcomp-software-pa/). Codice: [github.com/teamdigitale/devita-ccros-valcomp-software-pa](https://github.com/teamdigitale/devita-ccros-valcomp-software-pa).
- **Chi la pubblica:** il repository è dell'organizzazione `teamdigitale`. L'intestazione della pagina riporta «AgID · Dipartimento per la Trasformazione Digitale».
- **Licenza:** AGPL-3.0 per il codice, CC BY 4.0 per la documentazione (README).
- **Date e stato:**
  - creata il 9/4/2026; ultimo commit il 19/6/2026 (API GitHub e `git log`);
  - `publiccode.yml`: `releaseDate: 2026-04-09`, `developmentStatus: beta`;
  - la pagina mostra «Versione 3.0 beta» e, nella barra, «v3.1 next».
- **Cosa fa:**
  - è un wizard in 4 passi: informazioni sulla PA, requisiti con pesi, soluzioni (da 2 a 8), TOPSIS;
  - importa i metadati da `publiccode.yml`, da una scheda del catalogo Developers Italia o da GitHub;
  - esporta in JSON e consente la stampa;
  - i dati restano nel browser.
- **Configurazione:** i criteri sono in un file JSON ([`criteri-config-v2.0.json`](https://github.com/teamdigitale/devita-ccros-valcomp-software-pa/blob/main/docs/config/criteri-config-v2.0.json)). Sono gli stessi 12 criteri del foglio ODS, con 12 voci di TCO semplificate. Tra queste ci sono «Migrazione dati e dismissione sistemi legacy» e «Costi di sicurezza e compliance».
- **Differenze rispetto al foglio ODS:**
  - i pesi preimpostati per categoria sono diversi: per esempio in «gestione-progetti» `copertura_req`, `competenze_pa` e `numero_pa` pesano 0;
  - la voce «Utilizzo della semantica e delle ontologie della PA» diventa obbligatoria.
  
  Non abbiamo trovato una nota che spieghi queste scelte. **[da verificare con il manutentore]**
- **Formato:** non è un «modello standard» ai sensi dell'AG 476, ma il suo export JSON è il formato strutturato più vicino a un modello che esista oggi.

### 1.4 Le guide di Developers Italia

Indice: [developers.italia.it/it/guide](https://developers.italia.it/it/guide). Licenza dei contenuti: **CC BY-SA 4.0** (piè di pagina di ogni guida).

| Guida | Ultimo aggiornamento | Cosa serve per la valutazione comparativa |
|---|---|---|
| [Confrontare le soluzioni software](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software) | 6/8/2026 | È la guida specifica (dettagli sotto) |
| [Adottare software a riuso](https://developers.italia.it/it/guide/adottare-software-a-riuso) | 1/7/2026 | Come trovare e valutare soluzioni a riuso |
| [Pubblicare software per la PA](https://developers.italia.it/it/guide/pubblicare-software-per-la-pa) | 30/9/2026 | Obblighi successivi: rilascio, `publiccode.yml` |
| [Sviluppare e gestire software con licenza aperta](https://developers.italia.it/it/guide/sviluppare-e-gestire-software-con-licenza-aperta) | 1/7/2026 | Buone pratiche open source |
| [Progettare e integrare servizi interoperabili](https://developers.italia.it/it/guide/progettare-e-integrare-servizi-interoperabili) | 22/5/2026 | Criterio di interoperabilità |
| [Implementare le pratiche DevOps](https://developers.italia.it/it/guide/implementare-le-pratiche-devops) | 1/7/2026 | Marginale |

**«Confrontare le soluzioni software»: i 6 passi**
1. Definizione del fabbisogno.
2. Ricognizione delle soluzioni: «Consultare il Catalogo software di Developers Italia **e quello europeo**, e ricercare software disponibili con licenza open source usando i motori di ricerca o agenti IA».
3. Metodologia comparativa, con pesi e punteggi.
4. Valutazione e confronto: «Giustificare l'eventuale esclusione di soluzioni aperte come richiesto da art. 68».
5. Scelta motivata e approvazione interna.
6. Monitoraggio dopo l'adozione.

**Buone pratiche** indicate dalla guida: «Redigere report chiari e pubblici»; coinvolgere ICT, ufficio legale e privacy; usare «metodi trasparenti e ripetibili»; documentare «chi, cosa, perché, come».

**Materiali collegati:**
- il tool AgID/Nexa e la web app (sez. 1.2 e 1.3);
- le «Linee guida per la valutazione comparativa (AgID, 2013)», cioè la [circolare AgID 63/2013](https://www.agid.gov.it//sites/default/files/repository_files/linee_guida/circolare_agid_63-2013_linee_guida_art_68_del_cad_ver_13_b.pdf). **Attenzione:** questa circolare è stata **sostituita** dalle LG 2019 ([LG §1.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/finalita-e-struttura-del-documento.html)). La guida linka quindi un documento superato.

La guida cita anche l'«art. 70 CAD», che però è abrogato (vedi [fonti.md](fonti.html)).

### 1.5 Modelli di determina e di capitolato

- **Determina a contrarre:** non abbiamo trovato un modello ufficiale (AgID, ANAC, DTD) di determina che contenga la sezione «valutazione comparativa art. 68». **[da verificare]**
- **Capitolato:** le LG chiedono di **allegare al capitolato** le guide tecniche:
  - Allegato A per lo sviluppo ex novo ([§3.7.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/sviluppo-di-software-ex-novo.html#rilascio-di-nuovo-software-sotto-licenza-aperta));
  - Allegato B per la manutenzione ([§3.8.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/manutenzione-di-un-software-da-parte-dell-amministrazione-titolare.html#rilascio-sotto-licenza-aperta-delle-modifiche));
  - Allegato D per la modifica di software preso a riuso ([§3.9.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/riuso-di-un-software-o-utilizzo-di-un-software-open-source.html#modifiche-ad-un-software-a-riuso-o-open-source)).

  Le LG danno anche **clausole contrattuali-tipo** sulla titolarità, per esempio «il committente sarà titolare del software sviluppato» ([§1.5](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/titolarita.html)).
- **Livello UE:** la Commissione annuncia per il futuro **linee guida e buone pratiche** per bandi di gara che permettano all'open source di «competere» con le soluzioni proprietarie ([COM(2026) 503, §4.3](https://www.parlament.gv.at/dokument/XXVIII/EU/75361/imfname_11625703.pdf)). Per ora sono solo annunciate.

### 1.6 Modelli regionali e centri di competenza

- Il tool AgID/Nexa è nato con alcune Regioni (Piemonte, Veneto, Emilia-Romagna, Marche, Molise) e con il Comune di Firenze ([README](https://github.com/AgID/ccros-valcomp)).
- **Non abbiamo trovato modelli regionali propri** pubblicati come schemi di valutazione comparativa art. 68. Le ricerche hanno restituito solo materiale nazionale (LG, tool, slide di formazione FormezPA). **[da verificare con una ricerca mirata sui siti di Regioni e in-house: CSI Piemonte, Lepida, Regione Toscana, ecc.]**
- Le LG «auspicano» accordi tra PA (art. 15 L. 241/1990) per creare «centri di competenza e di supporto al ciclo di vita del software» ([§1.4](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/soggetti-destinatari.html)). È un'indicazione, non un obbligo.

---

## 2. Analisi dettagliata delle Linee guida

### 2.1 Natura giuridica e linguaggio

- Le LG attuano l'art. 68 c. 1-ter: «individuano […] le modalità e i criteri con i quali un'amministrazione **deve** effettuare la valutazione comparativa» ([§1.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/finalita-e-struttura-del-documento.html)). Il c. 1-ter dice infatti: «La valutazione di cui al presente comma è effettuata secondo le modalità e i criteri definiti dall'AgID» ([Normattiva, art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68)).
- Lo stesso §1.1, però, le presenta come «ausilio a un percorso decisionale che rimane sotto la piena responsabilità delle amministrazioni» e «non come mero strumento regolatorio, bensì come suggerimento».
- **Come leggiamo «deve» e «dovrebbe»:**
  - nel capitolo 2 le LG scrivono «DEVE» in maiuscolo in due punti chiave: §2.5.4 e §2.6;
  - negli allegati A, B e D usano le parole chiave **MUST / SHOULD / MAY**;
  - qui sotto marchiamo come **OBBLIGO** ciò che il testo esprime con «deve / è necessario / si richiede / MUST» o che deriva dal CAD; come **RACCOMANDAZIONE** ciò che è espresso con «si suggerisce / è auspicabile / può / SHOULD / MAY».

### 2.2 Ambito: quando si fa

| Regola | Citazione | Tipo |
|---|---|---|
| Si fa ogni volta che si acquisiscono «programmi informatici o parti di essi» | «La valutazione comparativa deve essere svolta quando le pubbliche amministrazioni intendano acquisire "programmi informatici o parti di essi"» ([§2.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/oggetto-della-valutazione.html)) | OBBLIGO |
| «Software» comprende app web, desktop e mobile, framework, librerie, plugin, sistemi operativi, siti web | elenco «non esaustivo» ([§1.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/software-oggetto-di-queste-linee-guida.html)) | definizione |
| Restano fuori: solo hardware; adesione **obbligatoria** a contratti quadro; accordi quadro (la valutazione si sposta sugli appalti specifici); completamento di progetti già valutati; outsourcing completo | «Ulteriori situazioni dove non è applicabile il percorso decisionale […] possono riguardare ad esempio» ([§2.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/oggetto-della-valutazione.html)) | esempi, non un elenco chiuso |
| Anche in questi casi restano gli obblighi di riuso del cap. 3 | «nei casi qui elencati si devono comunque applicare le Linee Guida sul riuso» (§2.2) | OBBLIGO |
| Chi deve applicarle: PA dell'art. 1 c. 2 d.lgs. 165/2001 e autorità indipendenti | ([§1.4](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/soggetti-destinatari.html)) | definizione |

### 2.3 Le soluzioni da confrontare (art. 68 c. 1)

- Sono sei: A sviluppo per conto della PA («make»), B riuso, C open source, D cloud, E proprietario con licenza «on premise», F combinazione ([§2.3.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html#descrizione-delle-soluzioni)).
- **Open source = licenza certificata OSI.** La soluzione C comprende «tutto il software distribuito sotto una licenza certificata da OSI» (§2.3.1).
- **Il cloud non è una categoria a sé.** La D «è da considerarsi una modalità di erogazione di servizi informatici, quindi ascrivibile di volta in volta nelle categorie A), B), C) ed E)» (§2.3.1). L'AG 476 recepisce questa lettura e abroga la lettera d) (art. 6, c. 1, lett. a), n. 5).
- **La combinazione F** è descritta come la tipologia «più comune tra quelle effettivamente in uso» (§2.3.1).

### 2.4 I criteri (art. 68 c. 1-bis)

Testo di legge ([Normattiva, art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68)):
- a) «costo complessivo del programma o soluzione quale costo di acquisto, di implementazione, di mantenimento e supporto»;
- b) «livello di utilizzo di formati di dati e di interfacce di tipo aperto nonché di standard in grado di assicurare l'interoperabilità e la cooperazione applicativa»;
- c) «garanzie del fornitore in materia di livelli di sicurezza, conformità alla normativa in materia di protezione dei dati personali, livelli di servizio».

Le LG li dividono in **7 criteri** ([§2.3.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html#descrizione-dei-criteri-per-la-valutazione)):

| Criterio | Come lo definiscono le LG |
|---|---|
| Costo complessivo | «Total Cost of Ownership (TCO) della soluzione, calcolato su una finestra temporale adeguata […], **comprensivo del costo di migrazione verso altra soluzione**» |
| Formati di dati aperti | «formati standard e aperti […] per la rappresentazione di dati, metadati e documenti» |
| Interfacce aperte | «interfacce pubbliche, documentate e liberamente implementabili/estendibili», API comprese |
| Standard per l'interoperabilità | «adeguatezza della soluzione […] ad assicurare l'interoperabilità» tra sistemi delle PA |
| Livelli di sicurezza | «adeguate garanzie […] indipendentemente dalla natura giuridica del titolare del software e/o dell'erogatore» |
| Protezione dati personali | «conformità dei processi/procedure» alla normativa privacy |
| Livelli di servizio | «capacità del fornitore di erogare i servizi nel rispetto delle metriche […] in un Service Level Agreement (SLA)» |

**L'AG 476 cambia così i criteri:**
- toglie «la cooperazione applicativa» dalla lettera b);
- alla lettera c) scrive «sicurezza informatica» e aggiunge il rinvio al nuovo art. 51-bis (art. 6, c. 1, lett. b) dello [schema](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf)).

### 2.5 Il percorso: 3 macro-fasi, 15 fasi

**Ordine obbligato.** «la verifica di soddisfacimento delle esigenze **deve prima** considerare le "soluzioni a riuso delle PA" e **successivamente** le "soluzioni Open Source"» ([§2.5](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html)). Il proprietario entra in gioco solo «Ove la Macro fase 2 non permetta di rispondere alle esigenze» ([§2.3.3](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html#descrizione-delle-macro-fasi)). **OBBLIGO.**

#### Macro fase 1 – Individuazione delle esigenze ([§2.4](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-1-individuazione-delle-esigenze.html))

| Fase | Cosa si fa | Risultato | Tipo |
|---|---|---|---|
| 1.1 Analisi del fabbisogno ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-1-individuazione-delle-esigenze.html#analisi-del-fabbisogno)) | contesto dell'ente; flussi operativi; ipotesi di ottimizzazione; obiettivi; requisiti, «prevedendo una differenziazione tra requisiti indispensabili e non». Si tiene conto della programmazione degli acquisti | bisogni | attività prevista |
| 1.2 Individuazione dei vincoli ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-1-individuazione-delle-esigenze.html#fase-1-2-individuazione-dei-vincoli)) | budget («Tbilancio»); tempi di messa in esercizio («Ttempi»); norme tecniche da rispettare (Linee guida Design e accessibilità, Interoperabilità, sviluppo di software sicuro) | vincoli | attività prevista |
| 1.3 Documento descrittivo delle esigenze ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-1-individuazione-delle-esigenze.html#fase-1-3-redazione-del-documento-descrittivo-delle-esigenze)) | documento con i risultati di 1.1 e 1.2 | il documento | §2.4: «**si suggerisce** di redigere un documento (senza alcun vincolo di forma)»; §2.4.3: «L'amministrazione redige». Formulazione ambigua: **RACCOMANDAZIONE forte** |

#### Macro fase 2 – Riuso e open source ([§2.5](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html))

| Fase | Regola e citazione | Tipo |
|---|---|---|
| 2.1 Ricerca di soluzioni a riuso ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#ricerca-soluzioni-riusabili)) | «ricerca delle "soluzioni a riuso delle P.P.A.A." presenti all'interno della piattaforma Developers Italia» | OBBLIGO (fa parte del percorso obbligato del §2.5) |
| 2.2 Valutazione delle soluzioni a riuso ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#valutazione-soluzioni-riusabili)) | Prima si verifica la «conformità almeno dichiarata» su interoperabilità (art. 73 CAD), privacy, sicurezza (misure minime) e accessibilità (L. 4/2004). Poi si valuta la qualità con 7 parametri: copertura dei requisiti; manutentore; accordi con terzi già esistenti; dipendenze obbligatorie (anche proprietarie); competenze interne; numero e tipo di PA utenti; **vitalità** (code activity, release history, user community, longevity, sviluppatori unici). Infine si stimano il TCO («STCO») e i tempi («Stempi») | OBBLIGO (attività descritte come necessarie) |
| | Sono ammesse soluzioni che coprono «la maggior parte dei requisiti» e richiedono modifiche | chiarimento |
| | Regola di scelta: si sceglie se «STCO < Tbilancio», «Stempi < Ttempi» e non ci sono altri vincoli che impediscono la scelta | criterio di decisione |
| 2.3 Approvvigionamento della soluzione a riuso ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-3-approvvigionamento-della-soluzione-riusabile-per-la-pa)) | «La valutazione comparativa si considera conclusa». I servizi (personalizzazione, installazione, formazione) si acquistano con il codice dei contratti | regola procedurale |
| 2.4 Ricerca di soluzioni open source ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-4-ricerca-soluzioni-open-source)) | «l'amministrazione **DEVE** ampliare la ricerca […] alle "soluzioni Open Source"» | **OBBLIGO** |
| | Dove cercare: «Tale ricerca **deve almeno** essere effettuata con gli strumenti messi a disposizione su Developers Italia, e **può anche** essere estesa su altre piattaforme internazionali» | OBBLIGO (Developers Italia) + FACOLTÀ (altre piattaforme, compreso il catalogo UE) |
| | Licenza: bisogna verificare che sia tra quelle suggerite o certificata OSI, e che sia compatibile con l'uso previsto | OBBLIGO |
| 2.5 Valutazione delle soluzioni open source ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-5-valutazione-soluzioni-open-source)) | «deve seguire gli stessi criteri di valutazione descritti per la fase 2.2» | OBBLIGO |
| 2.6 Approvvigionamento della soluzione open source ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-6-approvvigionamento-della-soluzione-open-source)) | come la 2.3: la valutazione è conclusa | regola procedurale |
| 2.7 Accertamento dell'impossibilità ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-7-accertamento-impossibilita)) | «si procede alla redazione di un documento (senza vincoli di forma) che motivi le ragioni dell'accertata impossibilità, **da conservare agli atti del procedimento**» | **OBBLIGO** (è la motivazione richiesta dal c. 1-ter) |

#### Macro fase 3 – Proprietario e sviluppo ex novo ([§2.6](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html))

| Fase | Regola e citazione | Tipo |
|---|---|---|
| Principio | «**DEVE** esaminare contestualmente le opportunità offerte dalle soluzioni proprietarie e quelle di una realizzazione ex novo» | **OBBLIGO** |
| 3.1 Ricerca di soluzioni proprietarie ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html#fase-3-1-ricerca-soluzioni-proprietarie)) | Requisiti di ammissione: «la mancanza anche di uno solo di questi rende la soluzione non eleggibile». Sono 5: (1) interoperabilità (art. 73 CAD); (2) protezione dati; (3) misure minime di sicurezza; (4) accessibilità (L. 4/2004); (5) «possibilità di esportare gratuitamente, in ogni momento, l'intera base di dati (inclusi di ogni tipo di indice o metadato […]) in formato standard, aperto e documentato, per scongiurare la possibilità di lock-in» | **OBBLIGO** (requisiti di esclusione) |
| | Tra le soluzioni ammesse si confrontano: copertura dei requisiti; interoperabilità con i sistemi già in uso; costi cloud/SaaS; integrazione; formazione; TCO rispetto al budget | OBBLIGO |
| 3.2 Studio della realizzazione ex novo ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html#fase-3-2-studio-realizzazione-ex-novo)) | «elabora un documento contenente un progetto di fattibilità» con stima di attività, costi e tempi | OBBLIGO (formulazione all'indicativo) |
| 3.3 Confronto «make or buy» ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html#fase-3-3-comparazione-soluzioni-proprietarie-e-realizzazione-ex-novo)) | Elenco di vantaggi e svantaggi. Tra gli svantaggi del proprietario: «possibilità di lock-in» e «stabilità economica del fornitore». Tra i vantaggi dello sviluppo ex novo: «riuso da parte di altre amministrazioni» | elenco di riferimento |
| 3.4 Approvvigionamento ([link](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html#fase-3-4-approvvigionamento-soluzione-proprietaria-o-realizzazione-ex-novo)) | Per il proprietario: «l'Amministrazione deve ove possibile acquisire la titolarità del codice sviluppato» | OBBLIGO |

#### TCO e modalità di erogazione

- **TCO ([§2.7](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/total-cost-of-ownership-tco.html)).**
  - «si richiede che in fase di analisi comparativa l'amministrazione effettui una stima dei costi […] tenendo sempre conto di tutto il ciclo di vita». **OBBLIGO.**
  - Voci di esempio: hardware e licenze necessarie, personalizzazione, manutenzione correttiva ed evolutiva, formazione, migrazione dei dati.
  - Proporzionalità: «tanto più accurata quanto grossa è l'acquisizione».
  - Modelli: «AgID potrà, in futuro, pubblicare dei modelli facoltativi, pronti all'uso, all'interno della piattaforma Developers Italia».
- **On premise o SaaS ([§2.8](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/scelta-della-modalita-di-erogazione-del-software.html)).**
  - La scelta tra SaaS qualificato e installazione su un proprio server «deve avvenire tramite il calcolo del Total Cost of Ownership». **OBBLIGO.**
  - Per installare su server propri: PSN, Cloud SPC o CSP qualificati. I riferimenti alle circolari AgID sulla qualificazione sono **superati** dal Regolamento ACN 2024 (sez. 4).

### 2.6 Contenuti minimi della documentazione (ricostruzione)

Le LG non danno un indice obbligatorio. Mettendo insieme le regole sopra, il fascicolo di una valutazione comparativa conforme dovrebbe contenere:

1. **documento descrittivo delle esigenze**: bisogni, requisiti indispensabili e facoltativi, budget, tempi, norme tecniche da rispettare (Fase 1.3);
2. **esito della ricerca su Developers Italia**: soluzioni a riuso trovate, oppure dichiarazione che non ce ne sono (Fase 2.1);
3. per ogni candidato a riuso od open source: conformità dichiarata, 7 parametri di qualità, STCO, Stempi (Fasi 2.2 e 2.5);
4. **esito della ricerca open source di terzi** (almeno su Developers Italia), con verifica della licenza (Fase 2.4);
5. se si passa alla Macro fase 3: il **documento di accertata impossibilità**, conservato agli atti (Fase 2.7);
6. per il proprietario: verifica dei **5 requisiti di esclusione**, in particolare l'export gratuito e completo dei dati (Fase 3.1);
7. **studio di fattibilità** dello sviluppo ex novo (Fase 3.2) e confronto «make or buy» (Fase 3.3);
8. **TCO** con il costo di migrazione verso un'altra soluzione (§2.3.2, §2.7);
9. scelta finale e clausola di **titolarità** del codice sviluppato (Fase 3.4, §1.5).

Le LG **non dicono**:
- chi firma;
- se il documento va pubblicato (oggi c'è solo l'obbligo di conservarlo agli atti);
- in che formato va redatto.

### 2.7 La motivazione per acquistare software proprietario (c. 1-ter)

- **Legge.** «Ove dalla valutazione comparativa […] risulti **motivatamente** l'impossibilità di accedere a soluzioni già disponibili all'interno della pubblica amministrazione, o a software liberi o a codici sorgente aperto, adeguati alle esigenze da soddisfare, è consentita l'acquisizione di programmi informatici di tipo proprietario» ([art. 68 c. 1-ter](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68)). **OBBLIGO.**
- **LG.** La motivazione coincide con il documento della Fase 2.7: deve spiegare perché nessuna soluzione a riuso od open source soddisfa «almeno in larga misura» le esigenze ([§2.5.7](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-7-accertamento-impossibilita)).
- **Conseguenza pratica.** Una soluzione open source che copre «la maggior parte dei requisiti» ed è adattabile è eleggibile (§2.5.2, §2.5.4). Quindi non basta che manchi una funzione: bisogna motivare perché adattarla non sia sostenibile (per TCO o tempi).

### 2.8 Obblighi successivi alla scelta

| Obbligo | Citazione e fonte | Tipo |
|---|---|---|
| **Titolarità del software sviluppato** per la PA | «Ogni amministrazione deve, in sede di negoziazione […] garantirsi […] la piena ed esclusiva titolarità». Non vale come scusa ottenere un prezzo più basso: «La mancata acquisizione della titolarità […] non può essere utilizzata per ottenere condizioni economiche più vantaggiose» ([§1.5](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/titolarita.html)) | OBBLIGO (art. 69 c. 2) |
| Titolarità anche dei moduli che si integrano con software proprietario | «deve egualmente acquisire la totalità dei diritti […] su eventuali personalizzazioni o moduli» (§1.5) | OBBLIGO |
| **Rilascio con licenza aperta** del software sviluppato o modificato | «le modifiche o personalizzazioni ad un software sotto licenza aperta […] devono essere quindi effettuate acquistando piena titolarità»; il riuso senza modifiche non obbliga al rilascio ([§3.9.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/riuso-di-un-software-o-utilizzo-di-un-software-open-source.html#modifiche-ad-un-software-a-riuso-o-open-source)) | OBBLIGO (art. 69 c. 1) |
| Scelta della licenza | licenza certificata OSI. Di default **EUPL-1.2**; AGPL-3.0-or-later per software usato via rete; BSD-3-Clause per librerie e SDK; CC-BY-4.0 per la documentazione. Una scelta diversa «deve» essere motivata ([§3.5.3](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/licenze-aperte-e-scelta-di-una-licenza.html#scelta-di-una-licenza)) | OBBLIGO di motivazione se si devia |
| Code hosting con requisiti minimi | codice leggibile senza login, issue tracker pubblico, API, ecc. ([§3.4.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/processo-di-messa-a-riuso-del-software-sotto-licenza-aperta.html#scelta-di-uno-strumento-di-code-hosting)) | OBBLIGO |
| **Registrazione su Developers Italia e `publiccode.yml`** | «Il software rilasciato dalla amministrazione deve essere "registrato"» ([§3.4.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/processo-di-messa-a-riuso-del-software-sotto-licenza-aperta.html#registrazione-del-software-aperto-su-developers-italia)). Allegato A: «è necessario (MUST) effettuare la registrazione su Developers Italia» pubblicando «un file publiccode.yml nella directory root del repository» ([All. A](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-a-guida-alla-pubblicazione-open-source-di-software-realizzato-per-la-pa.html#registrazione-del-repository-su-developers-italia)) | **OBBLIGO (MUST)** |
| Tempi di rilascio | sviluppo aperto «suggerito». Altrimenti il rilascio «deve essere effettuato (MUST) entro 15 giorni» dall'acquisizione, dal collaudo o dalla messa in produzione ([All. A, Tempi di rilascio](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-a-guida-alla-pubblicazione-open-source-di-software-realizzato-per-la-pa.html#tempi-di-rilascio)) | OBBLIGO (MUST) |
| Software già esistente | «ogni amministrazione è tenuta a darvi tempestiva attuazione anche con riferimento al software già esistente». Escluso il software fuori uso da oltre 5 anni ([§3.6](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/rilascio-di-software-esistente-sotto-licenza-aperta.html)) | OBBLIGO |
| Manutenzione | le modifiche vanno nel repository originale prima del collaudo (All. B, MUST). Bisogna anche segnalare su Developers Italia che il software è in manutenzione ([§3.8.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/manutenzione-di-un-software-da-parte-dell-amministrazione-titolare.html#rilascio-sotto-licenza-aperta-delle-modifiche)) | OBBLIGO |
| Allegati al capitolato | A (sviluppo), B (manutenzione), D (modifica di software a riuso): «si richiede che le amministrazioni inseriscano sempre» la guida tra i documenti di gara (§3.7.1, §3.8.2, §3.9.2) | OBBLIGO (formulato come «si richiede») |
| Coordinamento con il manutentore originale | «è consigliabile entrare in contatto» ([§3.9.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/riuso-software/riuso-di-un-software-o-utilizzo-di-un-software-open-source.html#utilizzo-di-software-a-riuso-o-open-source)) | RACCOMANDAZIONE |
| *Nuovo (AG 476)* riuso collaborativo | se una soluzione è «registrata da almeno tre amministrazioni», queste «assicurano un modello di riuso collaborativo» (nuovo art. 69 c. 2-ter, AG 476 art. 6 c. 2) | OBBLIGO futuro, se approvato |

### 2.9 Il ruolo del Responsabile per la transizione al digitale (RTD)

- **Le LG non nominano mai l'RTD.** Abbiamo cercato «responsabile», «transizione» e «RTD» in tutto il testo web delle LG, allegati compresi: nessun risultato. Le LG parlano sempre di «amministrazione».
- **Il collegamento passa dal CAD.** L'art. 17 c. 1 affida all'ufficio per la transizione al digitale la «j-bis) pianificazione e coordinamento degli acquisti di soluzioni e sistemi informatici, telematici e di telecomunicazione», da rendere coerenti con il Piano triennale ([Normattiva, art. 17 CAD](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art17)). Lo stesso articolo gli assegna sicurezza (lett. c), accessibilità (lett. d) e interoperabilità (lett. j): sono i criteri della valutazione.
- **Conclusione.** Nessuna norma che abbiamo letto dice espressamente che l'RTD redige o firma la valutazione comparativa. Il suo coinvolgimento si ricava dall'art. 17 c. 1 lett. j-bis. **[da verificare: eventuali circolari o FAQ AgID sull'RTD che lo dicano in modo esplicito]**

---

## 3. Catalogo europeo: cosa dice l'AG 476

**Risposta breve: no.** Lo schema di decreto AG 476 **non prevede** che la valutazione comparativa consulti un catalogo europeo.

**Cosa abbiamo verificato** nel [testo dello schema](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf) (PDF Camera, protocollo del 27/11/2026):

- **Art. 68 e 69 CAD** (AG 476, **art. 6, commi 1 e 2**). Le uniche modifiche sono:
  - modello standard AgID e pubblicazione;
  - lessico («soluzioni» al posto di «software»);
  - abrogazione della lettera d) (cloud);
  - rinvio al d.lgs. 36/2023;
  - «sicurezza informatica» e richiamo all'art. 51-bis;
  - nuovo art. 69 c. 2-ter sul riuso collaborativo.

  Il testo integrale della modifica all'alinea è: «dopo le parole: "valutazione comparativa", sono inserite le seguenti: "redatta, secondo un modello standard definito da AgID e pubblicata dall'amministrazione procedente nel proprio sito internet istituzionale ai sensi dell'articolo 9 del decreto legislativo 14 marzo 2013, n. 33,"» (art. 6, c. 1, lett. a), n. 1). **Nessuna menzione** di cataloghi, né nazionali né europei.
- **Art. 70 CAD:** lo schema non lo tocca. Resta abrogato.
- **Ricerca nel testo:** la parola «catalog*» compare **una sola volta** in tutto lo schema, nell'articolo sul Sistema pubblico di connettività: «cataloghi dei servizi, delle interfacce tecniche e applicative e delle piattaforme abilitanti». Non riguarda il software a riuso. «Developers Italia» e «open source» non compaiono mai.
- **Dove compare il portale europeo.** Il portale «Europa interoperabile» (art. 8 Reg. UE 2024/903) è citato solo nel **nuovo art. 16-bis CAD** (AG 476, **art. 1, comma 21**). L'articolo designa il Dipartimento per la trasformazione digitale come autorità nazionale per l'Interoperable Europe Act. Testo:
  > «c) promuove la condivisione e il riutilizzo delle soluzioni di interoperabilità, anche attraverso il portale «Europa interoperabile», di cui all'articolo 8 del medesimo regolamento (UE) 2024/903;
  > d) assicura il contributo nazionale al portale «Europa interoperabile», di cui all'articolo 8 del medesimo regolamento (UE) 2024/903;»

  È un compito del **Dipartimento**, non un obbligo per le singole PA quando acquistano software. Non è collegato all'art. 68.
- **Relazione** ([0476_F001](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf)). Il commento all'art. 6 parla solo del modello standard e del riuso collaborativo. Il Reg. 2024/903 è citato per l'autorità nazionale e per le valutazioni di interoperabilità (art. 3), non per la ricerca di software.

**Dove invece il catalogo europeo c'è già, o è in arrivo:**
- **LG vigenti.** La ricerca open source «può anche essere estesa su altre piattaforme internazionali» ([§2.5.4](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html#fase-2-4-ricerca-soluzioni-open-source)). È una facoltà.
- **Guida Developers Italia.** Dice di «consultare il Catalogo software di Developers Italia e quello europeo» ([guida](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software)). È una raccomandazione.
- **EU Open Source Solutions Catalogue** ([interoperable-europe.ec.europa.eu/eu-oss-catalogue](https://interoperable-europe.ec.europa.eu/eu-oss-catalogue)). È attivo e **raccoglie già Developers Italia come «Source catalogue»**: per esempio la [scheda del tool AgID](https://interoperable-europe.ec.europa.eu/eu-oss-catalogue/solutions/tool-la-valutazione-comparativa-nellacquisizione-e-riuso-di-software) indica come fonte Developers Italia. Riusa anche lo stesso «indice di vitalità» definito dalle LG AgID, calcolato su 60 giorni.
- **Interoperable Europe Act**, art. 4 par. 3 e art. 8 ([testo sul portale](https://interoperable-europe.ec.europa.eu/Interoperable-Europe-Act-Regulation)). L'obbligo di condividere le soluzioni di interoperabilità si può assolvere pubblicandole sul portale o su «a portal, catalogue or repository connected to the Interoperable Europe portal». L'art. 4 par. 6 chiede di «prioritise» le soluzioni senza licenze restrittive, come l'open source, a parità di funzionalità, costo totale, centralità dell'utente e cybersicurezza. Vale solo per le soluzioni che supportano servizi pubblici digitali **transeuropei**.
- **Proposta di regolamento Cloud and AI Development Act (CADA)**, [COM(2026) 502](https://www.eerstekamer.nl/nonav/bijlage/20260609/com_2026_502_proposal_for_a/document3/f=/vmy8optarooc.pdf) del 3/6/2026 (**solo una proposta**):
  - **Art. 41** («open source first»): incoraggiare l'uso di standard aperti e componenti open source «taking into account functionalities, including security, total cost, and other relevant, duly justified objective criteria»;
  - **Art. 42:** chi mette software a riuso con licenza open source deve farlo «using a catalogue or repository that is connected to, and made accessible through, the EU OSS Catalogue»;
  - **Art. 43:** il catalogo UE è ospitato sul portale Interoperable Europe.

  Se fosse approvata, Developers Italia dovrebbe essere formalmente «connesso» al catalogo UE. Non introduce però un obbligo di *consultazione* in fase di acquisto. **[da verificare: iter della proposta]**

---

## 4. Sovranità digitale: criteri ufficiali utilizzabili

Nessuna norma italiana definisce la «sovranità digitale» come criterio della valutazione comparativa. Le fonti qui sotto danno però **criteri concreti e verificabili** che si possono usare dentro i criteri del c. 1-bis (sicurezza, garanzie del fornitore, formati aperti).

### 4.1 ACN – Regolamento cloud e classificazione di dati e servizi (Italia, vincolante per la PA)

Fonte: Regolamento ACN, decreto direttoriale n. 21007/24 del 27/6/2024, applicabile dall'1/8/2024 ([pagina ACN](https://www.acn.gov.it/portale/cloud/regolamento-cloud-per-la-pa); [PDF del Regolamento](https://www.acn.gov.it/portale/documents/d/guest/regolamentocloud)).

| Criterio | Testo / regola | Riferimento |
|---|---|---|
| Classificazione dei dati e servizi | «ordinari», «critici» (compromissione che pregiudica funzioni rilevanti per società, salute, sicurezza pubblica, benessere economico), «strategici» (compromissione che pregiudica la sicurezza nazionale) | Regolamento, art. 3 c. 2 |
| Livello di qualifica minimo | QC1–QC4. Dati ordinari: QC1 o superiore; critici: **QC2 o superiore**; strategici: **QC3 o superiore** | art. 17 c. 1 e c. 4 |
| Servizio presente nel catalogo ACN | le PA consultano il [catalogo ACN](https://www.acn.gov.it/portale/catalogo-delle-infrastrutture-digitali-e-dei-servizi-cloud) per verificare il livello di qualifica | pagina ACN |
| **Localizzazione UE dei dati** (già per i dati ordinari) | «I dati dell'amministrazione, ivi inclusi quelli deputati alla sicurezza […] sono trattati mediante infrastrutture localizzate sul territorio dell'Unione europea», salvo «motivate e documentate ragioni» | All. 3, PR.DS-01, 1_O |
| Metadati in UE | i metadati relativi all'amministrazione restano in UE, salvo motivazione; per i dati **strategici** «tutte le tipologie di metadata» | All. 3 (ordinari); All. 2, 8_S |
| **Accesso da parte di entità extra-UE** (dati strategici) | il fornitore «segnala all'Agenzia […] e all'amministrazione ogni richiesta di accesso a dati o Metadati da parte di entità extra-UE» e dà accesso «solo a valle di un'autorizzazione esplicita» | All. 3, 15_S; All. 2, 6_S |
| **Chiavi crittografiche** | su richiesta, il fornitore garantisce «la gestione autonoma da parte dell'amministrazione» delle chiavi | All. 3, 6_O |
| **Portabilità / no lock-in** | «Sono disponibili funzionalità e/o API per consentire l'esportazione ed importazione massiva dei dati, garantendo l'utilizzo di formati aperti non proprietari» | All. 3, IP.PO-01, 1_O |

La pagina ACN sulla classificazione aggiunge: la classificazione si fa con il questionario dell'Allegato 1 del Regolamento e va inviata tramite la piattaforma PA digitale 2026 ([ACN, Strategia Cloud Italia](https://www.acn.gov.it/portale/strategia-cloud-italia)).

### 4.2 Strategia Cloud Italia (2021)

- Pubblicata a **settembre 2021** da DTD e ACN ([pagina ACN](https://www.acn.gov.it/portale/strategia-cloud-italia); documento sul [sito DTD](https://innovazione.gov.it/dipartimento/focus/strategia-cloud-italia)).
- Tre obiettivi dichiarati: «assicurare l'autonomia tecnologica del Paese, garantire il controllo sui dati e aumentare la resilienza dei servizi digitali».
- La classificazione strategico / critico / ordinario viene da qui.
- Non contiene criteri per confrontare software. Fornisce il **perché**; i criteri operativi sono nel Regolamento ACN.
- **Nell'AG 476:** il nuovo art. 51-bis CAD riprende l'obiettivo di «tutelare l'autonomia tecnologica del Paese». Affida ad ACN un regolamento su «qualità, sicurezza, performance e scalabilità, interoperabilità, portabilità dei servizi cloud» (AG 476, art. 5, c. 4). Il nuovo art. 68 c. 1-bis lett. c) richiamerà proprio questo articolo.

### 4.3 EU Cloud Sovereignty Framework (Commissione europea, DG DIGIT)

- **Cos'è.** Il [Cloud Sovereignty Framework, versione 1.2.1, ottobre 2025](https://commission.europa.eu/document/download/09579818-64a6-4dd5-9577-446ab6219113_en) è stato usato nella gara Cloud III DPS per il cloud sovrano delle istituzioni UE (aggiudicata ad aprile 2026). C'è anche una [guida all'applicazione](https://commission.europa.eu/document/download/2ad80a48-166f-4c77-a513-80c53ca2a128_en) (PDF del 3/6/2026) con un calcolatore ([notizia della Commissione, 1/6/2026](https://commission.europa.eu/news-and-media/news/sovereign-cloud-framework-explained-2026-06-01_en)).
- **Chi lo può usare.** La Commissione «encourages all organisations, both public and private, to consult and use this framework». **Non è vincolante** per le PA italiane.
- **8 obiettivi** con il loro peso nel punteggio:

| Obiettivo | Peso | Fattori concreti (estratti) |
|---|---|---|
| SOV-1 Strategica | 15% | sede di chi ha il potere decisionale in UE; garanzie in caso di cambio di controllo; finanziamento UE; continuità se il supporto del vendor viene ritirato |
| SOV-2 Legale e giurisdizionale | 10% | esposizione a leggi extra-UE «(e.g., US CLOUD Act, Chinese Cybersecurity Law)»; canali con cui autorità extra-UE possono imporre l'accesso |
| SOV-3 Dati e IA | 10% | solo il cliente controlla le chiavi; tracciabilità degli accessi; cancellazione verificabile; trattamento confinato in UE |
| SOV-4 Operativa | 15% | facilità di migrare «without vendor lock-in»; supporto erogato dall'UE; «Availability of full technical documentation, source code» |
| SOV-5 Filiera | 20% | origine di hardware, firmware e software; dipendenza da vendor extra-UE; diritto di audit sulla filiera |
| SOV-6 Tecnologica | 15% | API e protocolli «non-proprietary»; standard aperti; «software is accessible under open licenses, with rights to audit, modify, and redistribute» |
| SOV-7 Sicurezza e conformità | 10% | certificazioni UE (ENISA), GDPR e NIS2; SOC sotto giurisdizione UE; patch indipendenti da vendor extra-UE |
| SOV-8 Sostenibilità ambientale | 5% | efficienza energetica (PUE), economia circolare, trasparenza sulle emissioni |

- **Livelli SEAL** (Sovereignty Effectiveness Assurance Level):
  - **SEAL-0:** nessuna sovranità;
  - **SEAL-1:** sovranità giurisdizionale (diritto UE solo formale);
  - **SEAL-2:** sovranità dei dati (diritto UE applicabile, ma con dipendenze extra-UE rilevanti);
  - **SEAL-3:** resilienza digitale (controllo extra-UE solo marginale);
  - **SEAL-4:** piena sovranità digitale, «no critical non-EU dependencies».

### 4.4 EUCS (schema europeo di certificazione cloud)

- **Non è stato adottato.** La proposta CADA del 3/6/2026 dice: «In this legislative context, work will resume on the European Cybersecurity Certification Scheme for Cloud Services (EUCS)» ([COM(2026) 502](https://www.eerstekamer.nl/nonav/bijlage/20260609/com_2026_502_proposal_for_a/document3/f=/vmy8optarooc.pdf)). Quindi oggi **non esistono criteri EUCS ufficiali utilizzabili**.
- Il Regolamento ACN tiene già conto «degli schemi di certificazione nazionali ed europei progressivamente adottati» (art. 17 c. 2 lett. c).
- **[da verificare: stato dell'EUCS su ENISA o nella GUUE]**

### 4.5 Interoperable Europe Act (Reg. UE 2024/903)

- In vigore. Si applica dal 12/7/2024; art. 3 e art. 17 dal 12/1/2025 (art. 23 del [testo sul portale](https://interoperable-europe.ec.europa.eu/Interoperable-Europe-Act-Regulation)).
- **Criterio utilizzabile:** a parità di funzionalità, costo totale, centralità dell'utente e cybersicurezza, si dà **priorità** alle soluzioni «that do not carry restrictive licensing terms, such as open source solutions» (art. 4 par. 6). L'ambito è limitato alle soluzioni per servizi pubblici digitali transeuropei.

### 4.6 Strategia UE «Tech Sovereignty» e open source (giugno 2026)

- Documento: [COM(2026) 503 final del 3/6/2026](https://www.parlament.gv.at/dokument/XXVIII/EU/75361/imfname_11625703.pdf), «on European Tech Sovereignty, accompanied by an EU Open Source Strategy». È una comunicazione politica, **non vincolante**.
- **Contenuti utili** (§4.3):
  - denuncia bandi «designed around the characteristics of proprietary vendors» e centrati sui prezzi immediati invece che su «total cost and overall value»;
  - propone un principio **«open source first»** negli acquisti di software delle PA;
  - annuncia linee guida UE per scrivere bandi aperti all'open source e per valutare offerte basate su open source;
  - richiama il Cloud Sovereignty Framework come riferimento.
- La notizia della Commissione è già in [fonti.md](fonti.html) ([notizia 3/6/2026](https://commission.europa.eu/news-and-media/news/commission-boosts-open-and-interoperable-digital-ecosystems-public-administrations-2026-06-03_en)).

### 4.7 Criteri già presenti nelle LG AgID e collegati alla sovranità

Alcuni criteri delle LG funzionano già come indicatori di autonomia tecnologica:
- TCO **con il costo di migrazione verso altra soluzione** ([§2.3.2](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html#descrizione-dei-criteri-per-la-valutazione));
- requisito di esclusione: **export gratuito, in ogni momento, dell'intera base dati** in formato aperto ([Fase 3.1](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html#fase-3-1-ricerca-soluzioni-proprietarie));
- **dipendenze proprietarie** e **vitalità** del progetto (Fase 2.2);
- tra gli svantaggi del proprietario: lock-in e «stabilità economica del fornitore» (Fase 3.3);
- **titolarità** del codice sviluppato ([§1.5](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/premessa/titolarita.html)).

### 4.8 Proposta di griglia per il progetto (nostra sintesi, non una fonte)

| Criterio di sovranità | Domanda verificabile | Fonte |
|---|---|---|
| Localizzazione dei dati | Dati e metadati trattati in UE? | ACN All. 3, PR.DS-01 |
| Giurisdizione | Il fornitore è esposto a leggi extra-UE con effetti extraterritoriali? | EU CSF, SOV-2 |
| Accesso da autorità estere | Il contratto obbliga a segnalare e autorizzare gli accessi extra-UE? | ACN All. 3, 15_S; EU CSF SOV-2 |
| Controllo delle chiavi | La PA può gestire da sola le chiavi? | ACN All. 3, 6_O; EU CSF SOV-3 |
| Portabilità ed exit | Export completo, gratuito, in formati aperti? Costo di uscita nel TCO? | LG Fase 3.1 e §2.3.2; ACN IP.PO-01 |
| Apertura del codice | Licenza OSI? Diritto di audit e modifica? | LG §2.3.1; EU CSF SOV-6; IEA art. 4(6) |
| Standard e API aperte | API documentate e non proprietarie? | LG §2.3.2; EU CSF SOV-6 |
| Qualifica | Servizio nel catalogo ACN al livello QC richiesto dalla classe dei dati? | ACN art. 17 |
| Filiera e dipendenze | Dipendenze proprietarie o extra-UE critiche? | LG Fase 2.2; EU CSF SOV-5 |
| Continuità operativa | Il servizio continua se il vendor ritira il supporto? Ci sono competenze interne o in UE? | EU CSF SOV-1, SOV-4; LG Fase 2.2 (competenze) |

---

## 5. Tabella delle fonti

| Titolo | Ente | Data | Licenza | URL |
|---|---|---|---|---|
| Linee guida su acquisizione e riuso di software per le PA (web, «stabile») | AgID / Docs Italia | 9/5/2019 | CC0-1.0 (repo sorgente) | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html |
| Linee guida (PDF) | AgID | 9/5/2019 | n.d. | https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf |
| Repository sorgente delle LG | AgID / Developers Italia | ultimo push 3/11/2020 | CC0-1.0 | https://github.com/italia/lg-acquisizione-e-riuso-software-per-pa-docs |
| LG – Allegato A (pubblicazione open source) | AgID | 2019 | come LG | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-a-guida-alla-pubblicazione-open-source-di-software-realizzato-per-la-pa.html |
| LG – Allegato B (manutenzione) | AgID | 2019 | come LG | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-b-guida-alla-manutenzione-di-software-open-source.html |
| LG – Allegato C (licenze) | AgID | 2019 | come LG | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-c-guida-alle-licenze-open-source.html |
| LG – Allegato D (presa in riuso) | AgID | 2019 | come LG | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-d-guida-alla-modifica-di-software-open-source-preso-a-riuso-o-di-terzi.html |
| LG – Allegato E (tabella sinottica) | AgID | 2019 | come LG | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/attachments/allegato-e-tabella-sinottica-degli-elementi-necessari-al-percorso-decisionale.html |
| Tool per la valutazione comparativa (ODS + guida) | AgID CCROS / Nexa PoliTo | guida 14/4/2020; release 11/2/2021; ultimo push 1/7/2021 | AGPL-3.0 (fogli), CC BY 4.0 (doc) | https://github.com/AgID/ccros-valcomp |
| Guida alla compilazione (manual.md) | AgID CCROS | v1.0, 14/4/2020 | CC BY 4.0 | https://github.com/AgID/ccros-valcomp/blob/master/documentation/manual.md |
| Web app valutazione comparativa (beta) | Team Digitale / DTD – AgID | 9/4/2026 – 19/6/2026 | AGPL-3.0, CC BY 4.0 | https://teamdigitale.github.io/devita-ccros-valcomp-software-pa/ |
| Repository della web app | teamdigitale | 2026 | AGPL-3.0 | https://github.com/teamdigitale/devita-ccros-valcomp-software-pa |
| Guide Developers Italia (indice) | Developers Italia (DTD/AgID) | consultato 10/12/2026 | CC BY-SA 4.0 | https://developers.italia.it/it/guide |
| Guida «Confrontare le soluzioni software» | Developers Italia | agg. 6/8/2026 | CC BY-SA 4.0 | https://developers.italia.it/it/guide/confrontare-le-soluzioni-software |
| Guida «Adottare software a riuso» | Developers Italia | agg. 1/7/2026 | CC BY-SA 4.0 | https://developers.italia.it/it/guide/adottare-software-a-riuso |
| Guida «Pubblicare software per la PA» | Developers Italia | agg. 30/9/2026 | CC BY-SA 4.0 | https://developers.italia.it/it/guide/pubblicare-software-per-la-pa |
| Circolare AgID 63/2013 (superata) | AgID | 6/12/2013 | n.d. | https://www.agid.gov.it//sites/default/files/repository_files/linee_guida/circolare_agid_63-2013_linee_guida_art_68_del_cad_ver_13_b.pdf |
| CAD, art. 68 | Normattiva | vigente | – | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68 |
| CAD, art. 17 (RTD) | Normattiva | vigente | – | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art17 |
| AG 476 – testo dello schema (artt. 1 c. 21, 5 c. 4, 6) | Camera dei deputati | 27/11/2026 | – | https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf |
| AG 476 – relazione illustrativa, tecnica, ATN | Camera dei deputati | 27/11/2026 | – | https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf |
| EU Open Source Solutions Catalogue | Commissione europea – Interoperable Europe | consultato 10/12/2026 | – | https://interoperable-europe.ec.europa.eu/eu-oss-catalogue |
| Scheda del tool AgID nel catalogo UE | Commissione europea | consultata 10/12/2026 | AGPL-3.0 (tool) | https://interoperable-europe.ec.europa.eu/eu-oss-catalogue/solutions/tool-la-valutazione-comparativa-nellacquisizione-e-riuso-di-software |
| Interoperable Europe Act (Reg. UE 2024/903) | Commissione europea | 13/3/2024 | – | https://interoperable-europe.ec.europa.eu/Interoperable-Europe-Act-Regulation |
| Proposta Cloud and AI Development Act, COM(2026) 502 | Commissione europea (copia Eerste Kamer) | 3/6/2026 | – | https://www.eerstekamer.nl/nonav/bijlage/20260609/com_2026_502_proposal_for_a/document3/f=/vmy8optarooc.pdf |
| Comunicazione Tech Sovereignty + EU Open Source Strategy, COM(2026) 503 | Commissione europea (copia Parlamento austriaco) | 3/6/2026 | – | https://www.parlament.gv.at/dokument/XXVIII/EU/75361/imfname_11625703.pdf |
| Cloud Sovereignty Framework v1.2.1 | Commissione europea – DG DIGIT | ottobre 2025 | – | https://commission.europa.eu/document/download/09579818-64a6-4dd5-9577-446ab6219113_en |
| Cloud Sovereignty Framework – Implementation guidance | Commissione europea – DG DIGIT | giugno 2026 | – | https://commission.europa.eu/document/download/2ad80a48-166f-4c77-a513-80c53ca2a128_en |
| «Sovereign Cloud Framework explained» | Commissione europea – DG DIGIT | 1/6/2026 | – | https://commission.europa.eu/news-and-media/news/sovereign-cloud-framework-explained-2026-06-01_en |
| Regolamento ACN infrastrutture digitali e servizi cloud (DD 21007/24) | ACN | 27/6/2024 (applicabile dall'1/8/2024) | – | https://www.acn.gov.it/portale/documents/d/guest/regolamentocloud |
| Pagina ACN «Regolamento cloud per la PA» | ACN | consultata 10/12/2026 | – | https://www.acn.gov.it/portale/cloud/regolamento-cloud-per-la-pa |
| Catalogo ACN delle infrastrutture e dei servizi cloud | ACN | consultato 10/12/2026 | – | https://www.acn.gov.it/portale/catalogo-delle-infrastrutture-digitali-e-dei-servizi-cloud |
| Strategia Cloud Italia (pagina ACN) | ACN / DTD | settembre 2021 | – | https://www.acn.gov.it/portale/strategia-cloud-italia |
| Strategia Cloud Italia (DTD) | DTD | settembre 2021 | – | https://innovazione.gov.it/dipartimento/focus/strategia-cloud-italia |
