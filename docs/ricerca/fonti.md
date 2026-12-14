---
title: Fonti e quadro normativo
description: "Le norme, le linee guida, gli strumenti e le sentenze sulla valutazione comparativa del software nelle PA (art. 68 CAD), con le fonti primarie verificate."
---

# Fonti e quadro normativo

Data di consultazione di tutte le fonti: **10/12/2026**.

Regola del documento: ogni affermazione ha il link a una fonte primaria che abbiamo aperto. Quando non siamo riusciti a verificare qualcosa, accanto c'è **[da verificare]**.

---

Letture di terzi (articoli, studi, corsi, progetti), che non sono fonti normative: [Approfondimenti](../approfondimenti.html).

## 1. Art. 68, 69 e 70 del CAD

### Art. 68: analisi comparativa delle soluzioni

Il testo vigente è in vigore dal 27/1/2018 ([Normattiva, art. 68 CAD](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68)). In sintesi:

**Comma 1.** Prima di acquisire un software (o parti di esso), le PA devono fare una **valutazione comparativa di tipo tecnico ed economico** tra queste soluzioni:

- a) software sviluppato per conto della PA;
- b) riutilizzo di software (o parti) sviluppato per conto della PA;
- c) software libero o a codice sorgente aperto;
- d) software fruibile in modalità cloud computing;
- e) software proprietario con licenza d'uso;
- f) combinazione delle soluzioni precedenti.

La scelta deve rispettare i principi di economicità, efficienza, tutela degli investimenti, riuso e neutralità tecnologica.

**Comma 1-bis.** La valutazione si fa prima di acquistare secondo il codice dei contratti. Il testo cita ancora il d.lgs. 50/2016. Contiene tre criteri:
- a) **costo complessivo** (acquisto, implementazione, manutenzione, supporto);
- b) livello di uso di **formati di dati aperti**, interfacce aperte e standard di interoperabilità;
- c) **garanzie del fornitore** su sicurezza, protezione dei dati personali e livelli di servizio.

**Comma 1-ter.** Il software proprietario con licenza d'uso si può acquistare **solo se la valutazione dimostra, con una motivazione, che non si può usare** una soluzione già disponibile nella PA o un software libero adatto. Modalità e criteri li definisce AgID.

I commi 2, 2-bis, 3 e 4 sono abrogati.

### Art. 69: riuso delle soluzioni e standard aperti

Fonte: [Normattiva, art. 69 CAD](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art69).

- **Comma 1.** Le PA titolari di software realizzato su loro indicazione **devono rendere disponibile il codice sorgente** con la documentazione, in un repertorio pubblico e **con licenza aperta**, in uso gratuito. Fanno eccezione le «motivate ragioni di ordine e sicurezza pubblica, difesa nazionale e consultazioni elettorali».
- **Comma 2.** Nei capitolati la PA deve prevedere di **diventare titolare dei diritti** sul software sviluppato per lei. Fa eccezione il caso in cui questo sia «eccessivamente oneroso per comprovate ragioni di carattere tecnico-economico».
- **Comma 2-bis.** Codice e documentazione vanno pubblicati sulle piattaforme indicate da AgID nelle Linee guida (oggi Developers Italia, vedi sez. 3).

### Art. 70: banca dati dei programmi riutilizzabili

È **abrogato** dal d.lgs. 217/2017 ([Normattiva, art. 70 CAD](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art70)). La sua funzione oggi è svolta dal catalogo di Developers Italia previsto dalle Linee guida (sez. 2 e 3).

---

## 2. Linee guida AgID su acquisizione e riuso di software per le PA

### Estremi

- Titolo: *Linee guida su acquisizione e riuso di software per le pubbliche amministrazioni*. Data del documento: **9 maggio 2019** ([PDF AgID](https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf); [Docs Italia, versione "stabile"](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html)).
- Sono state adottate con **determinazione AgID n. 115 del 9 maggio 2019**. Lo conferma la relazione del Governo allo schema di riforma del CAD ([relazione AG 476, Camera](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf)). La relazione dice anche che lo schema **non modifica** queste Linee guida.
- Pubblicazione in Gazzetta Ufficiale, serie generale n. 119 del 23/5/2019: l'abbiamo vista nel comunicato AgID del 13/5/2019 trovato con la ricerca, ma non abbiamo aperto la GU. **[da verificare]**
- Sostituiscono la **circolare AgID 63/2013** sulla valutazione comparativa e i suoi allegati (PDF AgID, Premessa).
- Non abbiamo trovato una versione più recente con un numero di versione diverso. **[da verificare]** La pagina AgID delle Linee guida risponde con errore 403.

### Il capitolo sulla valutazione comparativa (cap. 2)

**Quando si applica (§2.2).** Si applica a ogni acquisizione di «programmi informatici o parti di essi». Non si applica all'acquisto di solo hardware. Le Linee guida indicano come casi in cui il percorso può non applicarsi:
- adesione obbligatoria a contratti quadro;
- accordi quadro;
- completamento di progetti già valutati;
- outsourcing completo dei sistemi informativi.

**Le soluzioni (§2.3.1).** Sono le sei dell'art. 68. Per AgID il cloud (lettera d) è una **modalità di erogazione**: va ricondotto di volta in volta alle categorie A, B, C o E.

**I criteri (§2.3.2).**
- costo complessivo, inteso come **TCO**, compreso il costo per migrare in futuro a un'altra soluzione;
- formati di dati aperti;
- interfacce aperte (API);
- standard per l'interoperabilità;
- livelli di sicurezza;
- conformità alla normativa sulla protezione dei dati personali;
- livelli di servizio del fornitore (SLA).

**Le tre macro-fasi (§2.3.3–2.6):**

1. **Esigenze.** Si analizzano il fabbisogno e i vincoli (bilancio, tempi, norme tecniche come accessibilità, interoperabilità e sicurezza). Si chiude con un **documento descrittivo delle esigenze**, senza vincoli di forma.
2. **Riuso e open source.** Si cercano prima le soluzioni a **riuso delle PA su Developers Italia**, poi il **software open source di terzi**. La ricerca va fatta almeno su Developers Italia e si può estendere ad altri cataloghi. Ogni candidato si valuta con questi parametri:
   - conformità dichiarata (interoperabilità, privacy, sicurezza, accessibilità);
   - quanti requisiti copre;
   - se c'è un manutentore;
   - accordi di supporto già esistenti;
   - dipendenze proprietarie;
   - competenze interne;
   - numero di PA che lo usano;
   - **vitalità del progetto** (attività del codice, rilasci, comunità, longevità);
   - TCO e tempi.

   Se c'è una soluzione adatta, la valutazione finisce qui. Se non c'è, si scrive un documento (senza vincoli di forma) che **motiva l'impossibilità**. Il documento va «conservato agli atti del procedimento» (Fase 2.7).
3. **Soluzioni proprietarie ed ex novo.** Una soluzione proprietaria viene esclusa se manca anche uno solo di questi requisiti:
   - interoperabilità;
   - privacy;
   - sicurezza;
   - accessibilità;
   - **esportazione gratuita e in qualsiasi momento dell'intera base dati** in formato aperto (contro il lock-in).

   Poi si confronta il «make or buy» con il TCO (§2.6–2.7).

**Allegato E.** Contiene una tabella che riassume, per ciascuna soluzione, gli obblighi previsti dagli art. 68 e 69.

### Cosa le Linee guida **non** dicono

- **Pubblicazione.** Le Linee guida non chiedono di pubblicare la valutazione comparativa. Parlano solo di conservare agli atti il documento della Fase 2.7 (PDF AgID, §2.5.7).
- **Firma.** Non dicono chi la firma. Precisano che il percorso resta «sotto la piena responsabilità delle amministrazioni» (Premessa).
- **Modello obbligatorio.** Non c'è un modello obbligatorio. Per il TCO AgID «potrà, in futuro, pubblicare dei modelli facoltativi» (§2.7).

### Strumenti e modelli ufficiali (facoltativi)

- **Tool per la Valutazione Comparativa** del Centro di competenza Riuso e Open Source di AgID, fatto con il Nexa Center del Politecnico di Torino e alcune Regioni. Sono due fogli di calcolo più una guida alla compilazione. Coprono requisiti, criteri (interoperabilità, privacy, sicurezza, accessibilità, manutentore, supporto, dipendenze, competenze, numero di PA, vitalità), TCO, confronto e metodo TOPSIS. Licenza AGPL-3.0, documentazione CC BY 4.0 ([scheda sul catalogo UE](https://interoperable-europe.ec.europa.eu/eu-oss-catalogue/solutions/tool-la-valutazione-comparativa-nellacquisizione-e-riuso-di-software); [repository AgID](https://github.com/AgID/ccros-valcomp)). Ultimo aggiornamento del repository: luglio 2021.
- **Guida di Developers Italia «Confrontare le soluzioni software»** ([IT](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software); [EN](https://developers.italia.it/en/guides/compare-software-solutions)). Indica sei passi: esigenze, ricognizione, metodo con pesi, confronto, decisione con approvazione interna, monitoraggio. Chiede di **giustificare l'esclusione delle soluzioni aperte** e consiglia report chiari e pubblici. Non dice dove pubblicarli né chi li firma.
- La relazione allo schema di riforma del CAD conferma che esistono già «metodologie e strumenti di supporto» sviluppati da AgID con il Nexa Center ([relazione AG 476](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf)).

---

## 3. Developers Italia: catalogo, publiccode.yml, API

### Catalogo

- Il catalogo del software a riuso e open source ([catalogo-software.developers.italia.it](https://catalogo-software.developers.italia.it/)) raccoglie il software messo a riuso ai sensi dell'art. 69 e anche software open source di terzi utile alle PA ([Developers Italia, Riuso](https://developers.italia.it/it/riuso)).
- Le Linee guida chiedono di cercare **qui per primo** (Fase 2.1 e 2.4).

### publiccode.yml

- È il file di metadati che ogni progetto mette nel proprio repository. Il catalogo lo legge per creare la scheda del software. Contiene nome, descrizione, stato di sviluppo, ente titolare, manutenzione, licenza, dipendenze ed estensioni nazionali italiane ([Docs Italia, standard publiccode.yml](https://docs.italia.it/italia/developers-italia/publiccodeyml/it/master/)).
- **Versione.** L'ultima release dello standard è la **v0.8.0 del 19/10/2026** ([release su GitHub](https://github.com/publiccodeyml/publiccode.yml/releases/tag/v0.8.0)). Nel catalogo convivono versioni da 0.2 a 0.7: la maggior parte delle voci usa ancora la 0.2 (dato estratto dall'API il 10/12/2026). La pagina Docs Italia non indica il numero di versione. **[da verificare: allineamento di Docs Italia alla 0.8]**

### API del catalogo (pubblica, senza autenticazione in lettura)

- Base URL: `https://api.developers.italia.it/v1`. È un'istanza di **Open Catalog API**. La specifica OpenAPI si trova nel [repository del progetto](https://github.com/publiccodeyml/open-catalog-api), dove `api.developers.italia.it` compare come server ufficiale italiano.
- Endpoint utili in lettura (verificati il 10/12/2026):
  - `GET /software`: lista paginata. Ogni elemento ha `id`, `url` (repository), `aliases`, `publiccodeYml` (il file YAML completo, come testo), `active`, `vitality`, `createdAt` e `updatedAt`. Parametri: `page[size]`, `page[after]`/`page[before]` (paginazione a cursore tramite `links.next`), `from`/`to` (date), `url` (filtro per repository), `all` (include i software non attivi).
  - `GET /software/{id}`, `GET /software/{id}/logs`, `GET /software/{id}/analysis`.
  - `GET /publishers` (enti e organizzazioni, con email e code hosting) e `GET /publishers/{id}`.
  - `GET /catalogs`, `GET /bundles`, `GET /logs`, `GET /events`.
- **Non c'è una ricerca full-text.** Per proporre alternative bisogna scaricare tutto il catalogo (circa **613 software attivi** al 10/12/2026, con `page[size]=100`), leggere il `publiccodeYml` di ciascuno e indicizzarlo in locale (categorie, descrizione, `usedBy`, licenza, `developmentStatus`).

---

## 4. Obblighi di pubblicazione

**Oggi la valutazione comparativa va pubblicata?** Nessuna norma vigente che abbiamo letto lo chiede in modo esplicito.

- L'art. 68 CAD vigente non parla di pubblicazione ([Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68)). Le Linee guida chiedono solo di conservare gli atti (sez. 2).
- **Codice dei contratti (d.lgs. 36/2023).**
  - Art. 17: la **decisione di contrarre** indica gli elementi essenziali del contratto. Nell'affidamento diretto indica anche oggetto, importo, contraente e **«ragioni della scelta»** ([Normattiva, art. 17](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art17)). È il posto naturale per citare la valutazione comparativa o allegarla.
  - Art. 28: i dati sui contratti vanno alla **Banca dati nazionale dei contratti pubblici (BDNCP)** dell'ANAC. «Amministrazione trasparente» deve avere un collegamento alla BDNCP ([Normattiva, art. 28](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art28)).
- **d.lgs. 33/2013.**
  - Art. 37: rinvia all'art. 28 del codice dei contratti. Gli obblighi si considerano assolti con l'invio alla BDNCP ([Normattiva, art. 37](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art37)).
  - Art. 9: ogni sito istituzionale deve avere la sezione «Amministrazione trasparente», che deve essere indicizzabile dai motori di ricerca ([Normattiva, art. 9](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art9)).
- **ANAC.** Quello che non va alla BDNCP si pubblica in «Amministrazione trasparente – Bandi di gara e contratti», secondo l'Allegato 1 alla delibera 264/2023 (sostituito dalla delibera 601/2023). Per gli **affidamenti diretti** l'unico atto da pubblicare è la **delibera/determina a contrarre** (FAQ ANAC, pagina aggiornata il 16/2/2026: [ANAC, obblighi art. 37](https://www.anticorruzione.it/en/-/pubblicazione-dei-dati-relativi-ai-contratti-pubblici-di-lavori-servizi-e-forniture-art.-37-)). Non abbiamo letto per intero il testo consolidato dell'Allegato 1. **[da verificare]**
- **FOIA.** L'accesso civico generalizzato (art. 5, c. 2, d.lgs. 33/2013) permette a chiunque, senza motivare, di chiedere documenti non pubblicati. La risposta deve arrivare entro **30 giorni** ed è gratuita, salvo i costi di riproduzione ([Normattiva, art. 5](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art5)). La valutazione comparativa è un atto istruttorio: si può chiedere con il FOIA.

**Cosa cambia se passa la riforma.** Lo schema di decreto AG 476 (sez. 6) aggiunge all'art. 68 che la valutazione comparativa va **«redatta, secondo un modello standard definito da AgID e pubblicata dall'amministrazione procedente nel proprio sito internet istituzionale ai sensi dell'articolo 9 del decreto legislativo 14 marzo 2013, n. 33»** ([testo AG 476, art. 6](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf)). In pratica: pubblicazione obbligatoria in Amministrazione trasparente, con un formato standard.

---

## 5. Giurisprudenza

| Pronuncia | Fonte | Principio in una riga | Stato |
|---|---|---|---|
| **Corte costituzionale, sent. n. 122/2010** (decisa il 22/3/2010, depositata il 26/3/2010, GU n. 13 del 31/3/2010). Legge Regione Piemonte 26/3/2009 n. 9 sul pluralismo informatico | [cortecostituzionale.it](https://www.cortecostituzionale.it/scheda-pronuncia/2010/122) | Software libero e codice aperto non sono «una determinata tecnologia, marca o prodotto» ma una caratteristica giuridica (la licenza). Una preferenza «tendenziale» per il software libero, che presuppone la valutazione comparativa (art. 68 CAD), non viola la concorrenza. Illegittime solo le norme regionali che derogavano al diritto d'autore (artt. 1 c. 3 e 3) | **verificata** |
| **Consiglio di Stato, sez. IV, sent. 4 giugno 2025 n. 4857** (Teknoservice c. società pubblica rifiuti; conferma TAR Piemonte ord. 1269/2024) | Letta nella [Rivista della Corte dei conti n. 3/2025, parte IV](https://www.corteconti.it/Download?id=43f37f6b-3226-4d95-87eb-4782f7f2aa61) | Gli artt. 68–69 CAD lasciano «una certa discrezionalità» tra open source e proprietario. Quando possibile la PA deve acquisire la titolarità del software (art. 69 c. 2). L'art. 30 del d.lgs. 36/2023 esprime una «chiara preferenza» per gli algoritmi open source | **[da verificare]** su giustizia-amministrativa.it (testo non aperto sul sito ufficiale) |
| **Corte di giustizia UE, 28 maggio 2020, causa C-796/18** (Informatikgesellschaft für Software-Entwicklung) | Citata nella [relazione AG 476](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf) | La cessione gratuita di software tra PA, legata a un obbligo di condividere gli adattamenti futuri, può essere un appalto pubblico. La cooperazione tra PA resta fuori dalla direttiva se non avvantaggia imprese private: conta che il codice sorgente sia disponibile e comunicato ai futuri offerenti | **[da verificare]** su eur-lex/curia (siti non raggiungibili dal nostro strumento) |
| **Consiglio di Stato, sez. V, n. 4520/2026** (concorso AgID con piattaforma esterna) | Vista citata da Agenda Digitale | Codice sorgente e documentazione tecnica devono restare nella disponibilità della PA | **[da verificare]**, tema collegato ma non sull'art. 68 |

**TAR sull'art. 68 CAD.** Abbiamo fatto diverse ricerche, ma **non abbiamo trovato** sentenze TAR che annullino un acquisto per mancata valutazione comparativa. Le sentenze che escono con «art. 68» riguardano quasi sempre l'art. 68 del vecchio codice appalti (specifiche tecniche ed equivalenza). Un esempio è [Cons. Stato, sez. III, n. 6212/2019](https://mdp.giustizia-amministrativa.it/visualizza/?nodeRef=&schema=cds&nrg=201901871&nomeFile=201906212_11.html&subDir=Provvedimenti), che **non** riguarda il CAD. **[da verificare con una ricerca nella banca dati di giustizia-amministrativa.it]**

---

## 6. La modifica del CAD attesa a gennaio 2027

**Cosa è confermato da fonti ufficiali**

1. **Legge delega.** È la legge 10 novembre 2025 n. 167, art. 11. Delega il Governo a «semplificare, aggiornare e riordinare» il CAD **entro 12 mesi** dall'entrata in vigore, avvenuta il 29/11/2025 ([Normattiva, L. 167/2025 art. 11](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-11-10;167~art11)). I criteri specifici riguardano identità digitale e servizi fiduciari (lett. a) e interoperabilità/PDND (lett. b). Non nominano riuso né open source.
2. **Procedura** (art. 2 c. 2 della stessa legge). Serve il parere delle Commissioni parlamentari entro 45 giorni. **Se il termine per il parere scade nei 30 giorni prima della scadenza della delega, o dopo, la delega è prorogata di 60 giorni.** Entro 24 mesi si possono poi adottare decreti correttivi (c. 3) ([Normattiva, L. 167/2025 art. 2](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-11-10;167~art2)).
3. **Schema di decreto: Atto del Governo n. 476**, «disposizioni in materia di semplificazione, aggiornamento e riassetto del codice dell'amministrazione digitale». È stato trasmesso alla Camera il **27/11/2026**. **Il termine per il parere scade l'11/1/2027** (I Commissione e Commissione per la semplificazione) e il 20/12/2026 per la Commissione Bilancio. Stato: in corso di esame ([scheda Camera AG 476](https://www.camera.it/leg19/682?atto=476&tipoAtto=atto&idLegislatura=19&tab=); dossier del Servizio studi del 7/12/2026 indicato nella scheda).
4. **Calcolo nostro.** Il parere scade dopo il 29/11/2026, quindi scatta la proroga di 60 giorni: la delega dovrebbe scadere intorno al **28/1/2027**. Per questo il decreto definitivo è atteso a gennaio 2027. **[da verificare: data esatta e adozione definitiva in GU]**

**Cosa cambia per artt. 68–69** (art. 6 dello schema, [testo AG 476](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf)):

- **Art. 68 c. 1.** La valutazione comparativa va **redatta secondo un modello standard AgID e pubblicata sul sito istituzionale ai sensi dell'art. 9 d.lgs. 33/2013** (Amministrazione trasparente).
- **Abrogata la lettera d)** (cloud). Secondo la relazione, il cloud «è una modalità di erogazione» già compresa nelle altre categorie. «Software» diventa «soluzioni».
- **Art. 68 c. 1-bis.**
  - Il rinvio passa al **d.lgs. 36/2023**.
  - Viene tolta la «cooperazione applicativa».
  - La sicurezza diventa «sicurezza informatica».
  - Si aggiunge il richiamo al nuovo **art. 51-bis** (CED, infrastrutture e cloud qualificati secondo un regolamento).
- **Art. 69, nuovo c. 2-ter.** Quando la stessa soluzione è adottata da **almeno tre amministrazioni**, queste devono garantire un **modello di riuso collaborativo** per evoluzione e manutenzione, secondo le Linee guida.
- **Art. 71.** Cambia la procedura per adottare le Linee guida AgID: intesa con ACN, consultazione pubblica di 15 giorni, termini fissi. Le Linee guida sul software già in vigore (det. 115/2019) restano valide ([relazione AG 476](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf)).
- **Clausola di invarianza finanziaria.** Non ci sono risorse nuove (art. 10 dello schema).

**Cosa NON è confermato**

- **Testo finale.** Il testo potrà cambiare dopo i pareri di Parlamento, Conferenza unificata e (per i codici) Consiglio di Stato. **[da verificare]**
- **Il «modello standard» AgID.** Non esiste ancora e non abbiamo trovato una data per adottarlo. **[da verificare]**
- **Il comunicato del CdM.** Il Consiglio dei ministri n. 200 del 25/11/2026 ha approvato lo schema in esame preliminare: lo abbiamo visto solo su siti di stampa. La pagina governo.it non è risultata raggiungibile. **[da verificare]**

---

## 7. Altre fonti utili

- **Piano triennale per l'informatica nella PA 2024–2026, Aggiornamento 2026.** È stato approvato con DPCM (fonte: [DPCM, sito AgID](https://www.agid.gov.it/sites/agid/files/2025-10/DPCM_di_approvazione_del_Piano_Triennale_2024-2026_Aggiornamento_2026.pdf)). Il PDF che abbiamo letto non riporta in chiaro la data di firma. **[da verificare]**
  - Principio guida n. 9 **«apertura come prima opzione»**: prevenire il lock-in e preferire codice aperto. Richiama gli artt. 68–69 CAD e l'art. 30 del d.lgs. 36/2023.
  - Risultato atteso **RA3.2.1** sul riuso. Monitoraggio 2024: 135 PA rilasciano software su Developers Italia e 8.045 soggetti lo riusano. Obiettivo 2026: 150 PA e 8.500 soggetti ([Piano triennale, Aggiornamento 2026](https://www.agid.gov.it/sites/agid/files/2025-10/Piano_Triennale_2024-2026_Aggiornamento_2026.pdf)).
  - Non abbiamo trovato un Piano 2026–2028 già pubblicato. **[da verificare]**
- **Cloud e ACN.**
  - Il **Regolamento unico per infrastrutture e servizi cloud per la PA** è stato adottato con **decreto direttoriale ACN n. 21007/24 del 27/6/2024** e si applica dal 1/8/2024. Le qualifiche durano 36 mesi. I servizi qualificati sono nel catalogo ACN ([ACN, Regolamento cloud](https://www.acn.gov.it/portale/en/cloud/regolamento-cloud-per-la-pa)).
  - Il Piano triennale ha come principio guida il «cloud first», con servizi qualificati secondo i criteri ACN.
  - Lo schema AG 476 sposta queste regole nel nuovo art. 51-bis CAD.
  - Per il progetto conta questo: molta spesa software oggi è SaaS. Con la riforma il cloud non sarà più un'opzione a parte, ma una modalità da valutare dentro le altre categorie.
- **Interoperable Europe Act (Reg. UE 2024/903).** È stato pubblicato nella GUUE il 22/3/2024.
  - Art. 4: le PA devono condividere su richiesta le soluzioni di interoperabilità, codice compreso. Nella scelta devono **dare priorità a soluzioni senza licenze restrittive, come l'open source**, a parità di funzionalità, costo totale, cybersicurezza e altri criteri.
  - Art. 3: valutazioni di interoperabilità obbligatorie per i servizi pubblici digitali transeuropei.

  Fonte: [portale Interoperable Europe, testo del regolamento](https://interoperable-europe.ec.europa.eu/Interoperable-Europe-Act-Regulation). EUR-Lex non era raggiungibile dal nostro strumento. **[da verificare la data esatta di applicazione dell'art. 3]**
- **Strategia UE per gli ecosistemi digitali aperti** («Open Source Strategy»). La Commissione l'ha adottata il 3/6/2026 dentro il pacchetto sulla sovranità tecnologica. Chiede di promuovere negli appalti standard e modelli aperti per evitare il vincolo ai sistemi proprietari, e il riuso del software pubblico ([Commissione europea, notizia del 3/6/2026](https://commission.europa.eu/news-and-media/news/commission-boosts-open-and-interoperable-digital-ecosystems-public-administrations-2026-06-03_en)). Numero COM e testo integrale: **[da verificare]**
- **Rapporti di AgID o della Corte dei conti sull'applicazione dell'art. 68.** **Non ne abbiamo trovati.** La Corte dei conti cita gli artt. 68–69 solo come nota alla sentenza CdS 4857/2025 (sez. 5). **[da verificare]**

---

## 8. Cosa ne deriva per il progetto

1. **Prepararsi al nuovo obbligo.** Se l'AG 476 passa così com'è, ogni valutazione comparativa dovrà essere pubblicata in Amministrazione trasparente con il modello AgID. Il monitoraggio può misurare il «prima» (adesso) e il «dopo» (2027). Conviene salvare già ora una fotografia di partenza.
2. **Campi della base dati dei documenti:**
   - ente (codice IPA);
   - atto (tipo, numero, data, URL, hash del file);
   - oggetto e CIG;
   - importo;
   - procedura (affidamento diretto, adesione a convenzione o accordo quadro, gara);
   - soluzione scelta, con categoria art. 68 (a/b/c/e/f) e modalità di erogazione (on premise / SaaS);
   - presenza della valutazione comparativa (sì / no / solo citata);
   - alternative considerate, con eventuali link a Developers Italia;
   - criteri usati e TCO;
   - motivazione ex c. 1-ter;
   - firmatario e responsabile (RUP);
   - fonte (Amministrazione trasparente / albo / FOIA) e data di raccolta.
3. **Dove cercare sui siti degli enti:**
   - Amministrazione trasparente → «Bandi di gara e contratti» (determine a contrarre, specie negli affidamenti diretti);
   - «Provvedimenti dirigenti»;
   - albo pretorio.

   Per incrociare: CIG e dati della **BDNCP/ANAC** (art. 28 d.lgs. 36/2023), filtrando gli acquisti ICT.
4. **Segnali testuali da cercare nelle determine:** «art. 68», «valutazione comparativa», «analisi comparativa», «Developers Italia», «riuso», «licenza d'uso», «1-ter», «TCO». Se l'acquisto riguarda software ma la determina non cita nulla di questo, è un buon indicatore di valutazione mancante.
5. **Esclusioni da gestire.** Le Linee guida (§2.2) escludono alcuni casi: adesioni obbligatorie a convenzioni, accordi quadro, completamenti, outsourcing totale. Questi vanno classificati a parte, altrimenti gonfiano il numero delle «mancanze».
6. **Criteri per lo skill LLM di valutazione.** Usare **esattamente** quelli normativi:
   - i tre del c. 1-bis;
   - i sette di §2.3.2 (TCO con costo di uscita, formati aperti, API aperte, interoperabilità, sicurezza, privacy, SLA);
   - per i candidati open source, i parametri della Fase 2.2 (copertura requisiti, manutentore, dipendenze, numero di PA, vitalità);
   - per i proprietari, i requisiti di esclusione della Fase 3.1, in particolare l'export completo dei dati.
7. **Ordine obbligato del ragionamento.** Prima il riuso PA, poi l'open source di terzi, poi proprietario o ex novo. Lo skill deve controllare che la motivazione del c. 1-ter spieghi perché le alternative aperte sono state scartate.
8. **Proporre alternative.** Scaricare ogni giorno l'intero catalogo con l'API `api.developers.italia.it/v1/software`: non c'è ricerca full-text. Indicizzare il `publiccodeYml` (categorie, descrizione, `usedBy`, licenza, stato di sviluppo, `vitality`). Integrare con il catalogo UE dei software open source.
9. **Formato di uscita compatibile.** Lo skill dovrebbe produrre un documento con la struttura delle tre macro-fasi e dei fogli del tool AgID/Nexa (requisiti, criteri, TCO, confronto). Quando AgID pubblicherà il «modello standard», adeguarsi a quello.
10. **Campagna FOIA.** Base giuridica: art. 5 c. 2 d.lgs. 33/2013, risposta entro 30 giorni. Chiedere «la valutazione comparativa ex art. 68 CAD e il documento descrittivo delle esigenze» relativi a una determina precisa (con CIG). Chiedere anche, se esiste, il documento di «accertata impossibilità» (Fase 2.7).
11. **Riuso collaborativo (nuovo art. 69 c. 2-ter).** Il campo `usedBy` del publiccode.yml permette di trovare le soluzioni usate da almeno tre PA, per le quali scatterebbe l'obbligo di un modello collaborativo.
12. **Seguire l'iter.** Tenere d'occhio la scheda Camera AG 476, la Gazzetta Ufficiale di fine gennaio 2027 e le future Linee guida/modello AgID (nuovo art. 71). Aggiornare questo documento quando escono.

---

## Fonti

| Titolo | Ente | Data | URL |
|---|---|---|---|
| D.lgs. 82/2005 (CAD), art. 68 | Normattiva | vigente dal 27/1/2018 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68 |
| CAD, art. 69 | Normattiva | vigente dal 27/1/2018 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art69 |
| CAD, art. 70 (abrogato) | Normattiva | 27/1/2018 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art70 |
| Linee guida su acquisizione e riuso di software per le PA (PDF) | AgID | 9/5/2019 | https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf |
| Linee guida (versione web) | Docs Italia | stabile | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html |
| Tool per la valutazione comparativa | AgID – CCROS / Nexa | 2021 | https://github.com/AgID/ccros-valcomp |
| Scheda del tool nel catalogo UE OSS | Commissione europea – Interoperable Europe | 2021 | https://interoperable-europe.ec.europa.eu/eu-oss-catalogue/solutions/tool-la-valutazione-comparativa-nellacquisizione-e-riuso-di-software |
| Guida «Confrontare le soluzioni software» | Developers Italia | n.d. | https://developers.italia.it/it/guide/confrontare-le-soluzioni-software |
| Riuso | Developers Italia | n.d. | https://developers.italia.it/it/riuso |
| Catalogo software | Developers Italia | consultato 10/12/2026 | https://catalogo-software.developers.italia.it/ |
| API del catalogo | Developers Italia | consultata 10/12/2026 | https://api.developers.italia.it/v1/software |
| Specifica Open Catalog API | publiccodeyml (Developers Italia) | 2026 | https://github.com/publiccodeyml/open-catalog-api |
| Standard publiccode.yml | Docs Italia | master | https://docs.italia.it/italia/developers-italia/publiccodeyml/it/master/ |
| publiccode.yml v0.8.0 | publiccodeyml | 19/10/2026 | https://github.com/publiccodeyml/publiccode.yml/releases/tag/v0.8.0 |
| D.lgs. 33/2013, art. 5 | Normattiva | vigente | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art5 |
| D.lgs. 33/2013, art. 9 | Normattiva | vigente dal 23/6/2016 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art9 |
| D.lgs. 33/2013, art. 37 | Normattiva | vigente | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art37 |
| D.lgs. 36/2023, art. 17 | Normattiva | vigente | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art17 |
| D.lgs. 36/2023, art. 28 | Normattiva | vigente | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art28 |
| Obblighi di pubblicazione contratti (art. 37) – FAQ | ANAC | agg. 16/2/2026 | https://www.anticorruzione.it/en/-/pubblicazione-dei-dati-relativi-ai-contratti-pubblici-di-lavori-servizi-e-forniture-art.-37- |
| Sentenza n. 122/2010 | Corte costituzionale | 26/3/2010 | https://www.cortecostituzionale.it/scheda-pronuncia/2010/122 |
| Rivista Corte dei conti n. 3/2025 (CdS IV n. 4857/2025) | Corte dei conti | 2025 | https://www.corteconti.it/Download?id=43f37f6b-3226-4d95-87eb-4782f7f2aa61 |
| CdS sez. III n. 6212/2019 (non pertinente al CAD) | Giustizia amministrativa | 18/9/2019 | https://mdp.giustizia-amministrativa.it/visualizza/?nodeRef=&schema=cds&nrg=201901871&nomeFile=201906212_11.html&subDir=Provvedimenti |
| L. 167/2025, art. 11 (delega CAD) | Normattiva | 10/11/2025 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-11-10;167~art11 |
| L. 167/2025, art. 2 (procedura, proroga) | Normattiva | 10/11/2025 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-11-10;167~art2 |
| Atto del Governo n. 476 – scheda | Camera dei deputati | 27/11/2026 | https://www.camera.it/leg19/682?atto=476&tipoAtto=atto&idLegislatura=19&tab= |
| AG 476 – testo dello schema | Camera dei deputati | 27/11/2026 | https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf |
| AG 476 – relazione illustrativa, tecnica, ATN | Camera dei deputati | 27/11/2026 | https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476_F001.pdf |
| Piano triennale 2024–2026, Aggiornamento 2026 | AgID | 2025 | https://www.agid.gov.it/sites/agid/files/2025-10/Piano_Triennale_2024-2026_Aggiornamento_2026.pdf |
| DPCM di approvazione Aggiornamento 2026 | AgID / PCM | 2025 | https://www.agid.gov.it/sites/agid/files/2025-10/DPCM_di_approvazione_del_Piano_Triennale_2024-2026_Aggiornamento_2026.pdf |
| Regolamento cloud per la PA (DD 21007/24) | ACN | 27/6/2024 | https://www.acn.gov.it/portale/en/cloud/regolamento-cloud-per-la-pa |
| Interoperable Europe Act (Reg. UE 2024/903) | Commissione europea | 13/3/2024 | https://interoperable-europe.ec.europa.eu/Interoperable-Europe-Act-Regulation |
| Strategia UE per ecosistemi digitali aperti | Commissione europea | 3/6/2026 | https://commission.europa.eu/news-and-media/news/commission-boosts-open-and-interoperable-digital-ecosystems-public-administrations-2026-06-03_en |
