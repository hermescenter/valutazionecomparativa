---
title: Requisiti per un documento di valutazione comparativa
description: "Requisiti stringenti per i documenti di valutazione comparativa del software (art. 68 CAD): riuso, preferenza per il software libero, consultazione dei cataloghi italiano ed europeo, motivazione dell'acquisto proprietario, TCO con costo di uscita e, come opzione, sovranità digitale. Base degli skill per LLM."
---

# Requisiti per un documento di valutazione comparativa

**Versione 0.1 del 10/12/2026 · bozza da rivedere.** Questi requisiti servono a due cose: **valutare** i documenti che le PA pubblicano (skill di analisi) e **scriverne** di nuovi (skill di produzione e procedura guidata). Sono volutamente **stringenti** su riuso, software libero e consultazione dei cataloghi.

Fonti: art. 68 e 69 CAD, [Linee guida AgID su acquisizione e riuso di software](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html) (det. 115/2019, «LG»), schema di riordino del CAD (AG 476), Regolamento cloud ACN 21007/2024 e fonti europee. L'analisi completa è in [Linee guida AgID e modelli](ricerca/linee-guida-e-modelli.html) e [Fonti e quadro normativo](ricerca/fonti.html).

## Come leggere i requisiti

| livello | significato | da dove viene |
|---|---|---|
| **OBBLIGO** | richiesto da legge o dalle LG («deve», «MUST», «si richiede») | CAD, LG |
| **STRINGENTE** | richiesto da questo progetto, più severo delle LG, per rendere la valutazione verificabile e dare vera precedenza a riuso e software libero | interpretazione rigorosa di CAD e LG, guida Developers Italia, fonti UE |
| **OPZIONALE** | benvenuto, non richiesto: in particolare la sovranità digitale | ACN, fonti UE |

Un requisito **bloccante** (⛔) rende la valutazione **non conforme** se manca, qualunque sia il resto.

---

## A. Identificazione e forma

| id | requisito | livello | fonte |
|---|---|---|---|
| A1 | Il documento indica l'**amministrazione**, l'ufficio, il **procedimento** di acquisto e, quando esistono, **CIG** e atto che lo approva (determina, decreto). | STRINGENTE | tracciabilità; d.lgs. 36/2023 |
| A2 | Indica **data**, **versione** e **chi lo ha redatto e approvato** (ruolo). Le LG non dicono chi firma: il progetto chiede che sia indicato, con il coinvolgimento del Responsabile per la transizione al digitale (art. 17 c. 1 lett. j-bis CAD). | STRINGENTE | LG silenti; art. 17 CAD |
| A3 | È un **documento autonomo** o una sezione riconoscibile della determina, non una frase di stile («effettuata la valutazione comparativa…») senza contenuto. | STRINGENTE ⛔ | art. 68 c. 1-ter («motivatamente») |
| A4 | È **conservato agli atti** del procedimento. | OBBLIGO | LG Fase 2.7 |
| A5 | È **pubblicato** sul sito istituzionale, in Amministrazione trasparente. Oggi è raccomandato; diventerà obbligatorio, **secondo il modello standard AgID**, se lo schema AG 476 sarà approvato così. | STRINGENTE (oggi) · OBBLIGO (dopo la riforma) | AG 476 art. 6 |
| A6 | Usa il **modello standard AgID** quando sarà adottato. Fino ad allora segue la struttura delle 3 macro-fasi delle LG. | OBBLIGO futuro | AG 476 art. 6 |

## B. Esigenze (Macro fase 1)

| id | requisito | livello | fonte |
|---|---|---|---|
| B1 | Descrive il **fabbisogno**: contesto, processi, obiettivi. | OBBLIGO | LG Fase 1.1 |
| B2 | Elenca i **requisiti** distinguendo **indispensabili** e **non indispensabili**. | OBBLIGO | LG Fase 1.1 |
| B3 | Indica i **vincoli**: budget (Tbilancio), tempi (Ttempi), norme tecniche (accessibilità, interoperabilità, sicurezza). | OBBLIGO | LG Fase 1.2 |
| B4 | **Neutralità tecnologica:** i requisiti descrivono funzioni e risultati, **non un prodotto o un marchio**; nessun requisito indispensabile è soddisfatto da una sola soluzione commerciale senza una motivazione esplicita. | STRINGENTE ⛔ | art. 68 c. 1 (neutralità tecnologica); COM(2026) 503 § 4.3 |
| B5 | La «**continuità con il sistema esistente**» o la familiarità degli utenti non è da sola un requisito indispensabile: se pesa, va quantificata nel TCO (costi di migrazione e formazione) per **tutte** le soluzioni. | STRINGENTE | LG § 2.3.2, § 2.7 |

## C. Riuso di soluzioni di altre PA (Macro fase 2, prima parte)

| id | requisito | livello | fonte |
|---|---|---|---|
| C1 | L'esame del **riuso viene prima** di ogni altra soluzione. | OBBLIGO ⛔ | LG § 2.5 («deve prima») |
| C2 | La ricerca è fatta sul **catalogo di Developers Italia** ed è **documentata**: data, parole chiave e categorie usate, elenco dei risultati (nome e link). «Non ci sono soluzioni» senza traccia della ricerca non è accettabile. | OBBLIGO (ricerca) · STRINGENTE (documentazione) ⛔ | LG Fase 2.1 |
| C3 | Ogni soluzione a riuso trovata è valutata con i **7 parametri** delle LG: copertura dei requisiti, manutentore, accordi esistenti, dipendenze, competenze interne, PA che la usano, **vitalità**; con verifica della conformità dichiarata (interoperabilità, privacy, sicurezza, accessibilità). | OBBLIGO | LG Fase 2.2 |
| C4 | Per ogni soluzione scartata c'è una **motivazione specifica** (quale requisito indispensabile non copre e perché un adattamento non è sostenibile per costo o tempi). | STRINGENTE ⛔ | LG § 2.5.2 («maggior parte dei requisiti») |
| C5 | Una soluzione che copre **la maggior parte dei requisiti** ed è adattabile resta **eleggibile**: il costo dell'adattamento entra nel TCO (STCO) e nei tempi (Stempi). | OBBLIGO | LG Fase 2.2 |
| C6 | Se la soluzione è usata da **almeno tre PA**, il documento considera il **riuso collaborativo** (manutenzione ed evoluzione condivise). | OBBLIGO futuro | AG 476, nuovo art. 69 c. 2-ter |

## D. Software libero e open source (Macro fase 2, seconda parte)

| id | requisito | livello | fonte |
|---|---|---|---|
| D1 | Se il riuso non basta, la ricerca **deve** estendersi alle soluzioni open source di terzi, **almeno** su Developers Italia. | OBBLIGO ⛔ | LG Fase 2.4 («DEVE») |
| D2 | La ricerca open source è **documentata** come in C2 (data, chiavi di ricerca, risultati, link). | STRINGENTE ⛔ | LG Fase 2.4 |
| D3 | La ricerca comprende il **catalogo europeo** del software open source per le PA ([EU OSS Catalogue](https://interoperable-europe.ec.europa.eu/eu-oss-catalogue), portale Interoperable Europe) e almeno un'altra fonte pertinente (repository pubblici, comunità del settore). | STRINGENTE ⛔ | facoltà delle LG Fase 2.4 resa obbligatoria dal progetto; [guida Developers Italia](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software) («consultare… quello europeo»); Reg. UE 2024/903 art. 4 e 8; proposta COM(2026) 502 artt. 41-43 |
| D4 | Per ogni soluzione open source si verifica la **licenza** (certificata OSI) e la compatibilità con l'uso previsto. | OBBLIGO | LG § 2.3.1, Fase 2.4 |
| D5 | Le soluzioni open source sono valutate con gli **stessi criteri** del riuso (C3) e con la stessa regola di eleggibilità (C5). | OBBLIGO | LG Fase 2.5 |
| D6 | Si valuta **anche l'erogazione** dell'open source come servizio (SaaS o gestione da parte di un fornitore qualificato), non solo l'installazione interna: la mancanza di competenze interne non basta a scartarlo. | STRINGENTE | LG § 2.3.1 (cloud come modalità), § 2.8 |
| D7 | Per ogni soluzione open source scartata c'è una **motivazione specifica** come in C4. | STRINGENTE ⛔ | art. 68 c. 1-ter |

## E. Accertamento dell'impossibilità e soluzioni proprietarie (Macro fase 3)

| id | requisito | livello | fonte |
|---|---|---|---|
| E1 | Si passa al proprietario **solo** dopo un **documento di accertata impossibilità** che spiega perché nessuna soluzione a riuso od open source soddisfa le esigenze almeno in larga misura. | OBBLIGO ⛔ | art. 68 c. 1-ter; LG Fase 2.7 |
| E2 | Si esaminano **insieme** soluzioni proprietarie e **sviluppo ex novo** (con studio di fattibilità e confronto «make or buy»). | OBBLIGO | LG § 2.6, Fasi 3.2-3.3 |
| E3 | Ogni soluzione proprietaria rispetta i **5 requisiti di ammissione**: interoperabilità (art. 73 CAD), protezione dei dati, misure minime di sicurezza, accessibilità, **esportazione gratuita e in ogni momento dell'intera base dati in formato aperto e documentato**. Ne manca uno: la soluzione è esclusa. | OBBLIGO ⛔ | LG Fase 3.1 |
| E4 | Il documento esamina il **rischio di lock-in** e la stabilità del fornitore. | OBBLIGO | LG Fase 3.3 |
| E5 | Per il software sviluppato o personalizzato per la PA si prevede la **titolarità** del codice; una titolarità ceduta per un prezzo più basso non è ammessa. | OBBLIGO | art. 69; LG § 1.5, Fase 3.4 |

## F. Criteri e costo complessivo (TCO)

| id | requisito | livello | fonte |
|---|---|---|---|
| F1 | Tutte le soluzioni sono confrontate con i **criteri** dell'art. 68 c. 1-bis come declinati dalle LG: costo complessivo, formati aperti, interfacce aperte, standard di interoperabilità, sicurezza, protezione dei dati, livelli di servizio. | OBBLIGO | art. 68 c. 1-bis; LG § 2.3.2 |
| F2 | Il **TCO** copre **tutto il ciclo di vita** su una finestra temporale dichiarata (almeno 5 anni per sistemi stabili) ed è calcolato con lo **stesso perimetro** per tutte le soluzioni. | OBBLIGO (ciclo di vita) · STRINGENTE (finestra e perimetro) | LG § 2.7 |
| F3 | Il TCO comprende il **costo di migrazione verso un'altra soluzione** (costo di uscita) e quello di ingresso (migrazione dei dati, formazione). | OBBLIGO ⛔ | LG § 2.3.2 |
| F4 | Il TCO separa licenze o canoni, servizi (personalizzazione, installazione, assistenza), infrastruttura, formazione, uscita; indica le **fonti dei prezzi** (listini, convenzioni, preventivi). | STRINGENTE | LG § 2.7 |
| F5 | La scelta fra installazione propria e SaaS è motivata **con il TCO**. | OBBLIGO | LG § 2.8 |
| F6 | Per i servizi cloud si indica la **classificazione** dei dati (ordinari, critici, strategici) e il **livello di qualifica ACN** richiesto e posseduto (QC1-QC4). | OBBLIGO | Regolamento ACN 21007/2024 artt. 3 e 17 |

## G. Decisione e obblighi successivi

| id | requisito | livello | fonte |
|---|---|---|---|
| G1 | La **decisione** discende dal confronto ed è coerente con i punteggi e il TCO; i pesi dei criteri, se usati, sono dichiarati **prima** del confronto. | STRINGENTE | trasparenza del metodo (tool AgID/Nexa) |
| G2 | Se si sceglie software proprietario, la motivazione ai sensi del **c. 1-ter** è esplicita e rimanda al documento E1. | OBBLIGO ⛔ | art. 68 c. 1-ter |
| G3 | Se si sviluppa o modifica software, si prevedono il **rilascio con licenza aperta**, il repository pubblico e il **`publiccode.yml`** su Developers Italia (entro 15 giorni dal rilascio). | OBBLIGO | art. 69; LG § 3.4, All. A |
| G4 | La gara richiama gli **allegati delle LG** pertinenti (A sviluppo, B manutenzione, D riuso). | OBBLIGO | LG § 3.7-3.9 |
| G5 | Il documento indica **quando** la valutazione va rifatta (scadenza del contratto, rinnovo, cambio di esigenze). | STRINGENTE | buona pratica; rischio di rinnovi automatici |

## H. Sovranità digitale (facoltativa, benvenuta)

Nessuna norma italiana fa della sovranità digitale un criterio autonomo della valutazione comparativa. Questi requisiti si inseriscono nei criteri del c. 1-bis (sicurezza, garanzie del fornitore, formati aperti) e premiano le valutazioni che li considerano.

| id | requisito | livello | fonte |
|---|---|---|---|
| H1 | **Localizzazione dei dati e dei metadati** in UE. | OPZIONALE (obbligo ACN per i servizi cloud qualificati) | ACN All. 3 PR.DS-01 |
| H2 | **Giurisdizione:** esposizione del fornitore a leggi extra-UE con effetti extraterritoriali (es. CLOUD Act statunitense) e relative garanzie contrattuali. | OPZIONALE | EU Cloud Sovereignty Framework SOV-2 |
| H3 | **Accessi da autorità extra-UE:** obbligo del fornitore di segnalarli e di chiedere autorizzazione. | OPZIONALE (obbligo ACN per dati strategici) | ACN All. 3 15_S |
| H4 | **Chiavi crittografiche** gestite dall'amministrazione. | OPZIONALE | ACN All. 3 6_O; EU CSF SOV-3 |
| H5 | **Portabilità ed exit:** procedure, tempi e costi di uscita documentati e provati. | OPZIONALE | ACN IP.PO-01; LG Fase 3.1 |
| H6 | **Apertura del codice e degli standard:** licenza aperta, diritto di audit e modifica, API non proprietarie. | OPZIONALE | EU CSF SOV-6; Reg. UE 2024/903 art. 4 par. 6 |
| H7 | **Filiera e dipendenze** critiche da fornitori extra-UE. | OPZIONALE | EU CSF SOV-5 |
| H8 | **Continuità operativa** se il fornitore ritira il prodotto o il supporto; competenze interne o in UE. | OPZIONALE | EU CSF SOV-1, SOV-4 |
| H9 | Livello di sovranità dichiarato secondo i **livelli SEAL** del framework UE (SEAL-0 … SEAL-4). | OPZIONALE | EU Cloud Sovereignty Framework v1.2.1 |

## I. Segnali d'allarme

Non sono requisiti, ma nell'analisi abbassano la valutazione e vanno segnalati:

- requisiti scritti attorno a un prodotto o che citano un marchio;
- ricerca nei cataloghi non documentata o fatta dopo la scelta;
- soluzioni open source scartate con formule generiche («non adeguate», «non mature») senza dati;
- TCO solo per la soluzione scelta, o senza costo di uscita;
- «continuità», «formazione già fatta» o «integrazione con l'esistente» come unico motivo;
- rinnovo o estensione di un contratto senza nuova valutazione;
- adesione a convenzioni o accordi quadro usata per saltare la valutazione quando non è obbligatoria;
- valutazione datata dopo l'aggiudicazione.

## Esito dell'analisi

Per ogni requisito: **soddisfatto**, **parziale**, **assente** o **non applicabile**, con la citazione del passo del documento. Esito complessivo:

| esito | regola |
|---|---|
| **Conforme** | nessun requisito bloccante assente e almeno l'80% dei requisiti OBBLIGO e STRINGENTE applicabili soddisfatto |
| **Parzialmente conforme** | nessun requisito bloccante assente, ma meno dell'80% soddisfatto |
| **Non conforme** | almeno un requisito bloccante (⛔) assente |
| **Non valutabile** | il documento non contiene una valutazione comparativa (solo la frase di rito) |

La sovranità digitale (H) dà un punteggio separato, da 0 a 9, che non cambia l'esito.

Gli skill per LLM che applicano questi requisiti sono nel repository: [analisi](https://github.com/hermescenter/valutazionecomparativa/tree/main/skill/analisi-valutazione-comparativa) e [produzione](https://github.com/hermescenter/valutazionecomparativa/tree/main/skill/produzione-valutazione-comparativa).

## Registro delle revisioni

| versione | data | cambiamento |
|---|---|---|
| 0.1 | 10/12/2026 | prima versione dai risultati della ricerca su Linee guida, AG 476, ACN e fonti UE |
