---
title: Modello di richiesta di accesso civico
description: "Bozza del testo della richiesta di accesso civico generalizzato per ottenere da ogni ente che dal 2024 ha acquistato software (anche in cloud) la valutazione comparativa (art. 68 CAD) per al massimo 10 contratti, in tono collaborativo, con le novità del CAD, la giurisprudenza sulla preferenza per il software libero e gli scopi del progetto, nel corpo e in allegato."
---

# Modello di richiesta di accesso civico

**Stato: bozza 0.6 dell'11/12/2026, in attesa di revisione legale. Nessuna richiesta è stata inviata.**

**Quando si invia.** Solo **dopo che il decreto di riordino del CAD sarà definitivo e pubblicato** (oggi è lo schema Atto del Governo n. 476; decisione di Fabio del 10/12/2026). Prima dell'invio il paragrafo sulle novità del CAD va riscritto con gli estremi della Gazzetta Ufficiale e con il testo definitivo dell'art. 68.

L'invio passerà da [Accesso Civico Online](https://github.com/hermescenter/accessociviconline), la piattaforma di Hermes Center per le campagne di accesso civico, con le sue regole (una richiesta per ente, limiti di frequenza, distribuzione nel tempo, dialogo con l'ente). Prima del primo invio servono: la revisione legale di questo testo, una **prova a secco** (richieste generate ma non spedite, controllate a mano) e il **via libera di Fabio**.

Il testo riusa la struttura e i segnaposti `{...}` del [modello generico di Accesso Civico Online](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/modello-richiesta.md) (versione 0.4 del 2/12/2026). Le fonti di ogni affermazione sono nella [tabella in fondo](#fonti) e in [Fonti e quadro normativo](../ricerca/fonti.html).

## Le scelte di Fabio (10 e 11/12/2026)

| tema | scelta |
|---|---|
| destinatari | **tutti gli enti che dal 2024 a oggi hanno acquistato software**, anche in modalità cloud / SaaS (11/12/2026, D-29) |
| oggetto | **solo per CIG**, **al massimo 10 CIG per ente**, una richiesta per ente (11/12/2026, D-29; supera i 2 CIG della D-14) |
| scelta dei CIG | dai dati dell'Osservatorio sulla spesa ICT: uno Microsoft, uno Google, uno per gestionale principale, il resto per importo; il SaaS è software, il cloud senza software no (11/12/2026, D-30; vedi [Selezione dei CIG](#selezione-dei-cig)) |
| contenuti informativi | novità del CAD, orientamento giurisprudenziale sulla preferenza per il software libero, scopi del progetto: **sia nel corpo della richiesta** (in breve) **sia in un allegato** (per esteso) |
| valutazione non redatta | si può chiedere all'ente di dirlo, **mai con tono inquisitorio**: sempre collaborativo e rivolto alla conformità futura |
| tempi | invii **solo dopo** il decreto definitivo e approvato |

## Selezione dei CIG

Decisioni di Fabio dell'11/12/2026 (D-29, D-30): si scrive a **tutti gli enti che dal 2024 a oggi hanno acquistato software**, anche in modalità cloud o SaaS, e per ciascuno si chiede la valutazione comparativa di **al massimo 10 CIG**. La regola è in [`strumenti/campagna_aco/regola.yaml`](https://github.com/hermescenter/valutazionecomparativa/blob/main/strumenti/campagna_aco/regola.yaml) (versione 0.2) e il programma che la applica è `strumenti/campagna_aco/seleziona_cig.py`.

1. **Che cos'è software.** Licenze e pacchetti software (CPV 48, esclusi i server), sviluppo (CPV 7221, 7223, 72262, 72263, 72265), fornitura (72268), servizi connessi e manutenzione del software (72260, 72261, 72264, 72266, 72267), servizi cloud riconosciuti dal marchio dall'[Osservatorio sulla spesa ICT](https://analisi-spesa-ict.mxmap.it/) e CPV 72416. **Un servizio software erogato in cloud (SaaS, per esempio Microsoft 365 o Google Workspace) è software; un server o un'infrastruttura cloud senza software (IaaS: macchine virtuali, storage, hosting, housing) non lo è.** L'art. 68 c. 1 CAD comprende il «software fruibile in modalità cloud computing».
2. **Esclusi** i CIG «padre» di accordi quadro e convenzioni (l'acquisto lo fa l'ente aderente con un CIG derivato) e i CIG cancellati nella Banca dati nazionale dei contratti pubblici (BDNCP) di ANAC.
3. **Ente destinatario** con le stesse regole delle campagne dell'Osservatorio: IndicePA, enti fuori IndicePA, società in controllo pubblico, ambito soggettivo dell'accesso civico (art. 2-bis d.lgs. 33/2013); chi non rientra resta fuori con il motivo.
4. **I 10 CIG dell'ente.** Se l'ente ha acquisti **Microsoft** se ne prende uno, se ha acquisti **Google** se ne prende uno, e se ha acquisti dai **principali fornitori di gestionali della PA** se ne prende uno per ciascuno (sempre il più costoso). Tutti gli altri posti vanno **solo per importo**, ai contratti più costosi. L'elenco dei gestionali è una proposta: sono i fornitori di software con più CIG dal 2024 nei dati dell'Osservatorio (Halley, Maggioli, Spaggiari, Argo, Deda Next, APKappa, Siscom, Zucchetti, GPI, Dedalus e altri: elenco completo nella regola).

L'elenco degli enti e dei CIG scelti si pubblica insieme alla campagna. **[da decidere: PaaS (database o piattaforme gestite) dentro o fuori; soglia minima di importo]**

## Parametri

| parametro | cosa contiene | esempio |
|---|---|---|
| `{ente}`, `{ufficio}`, `{pec_destinatario}` | destinatario da IndicePA o ufficio indicato in Amministrazione trasparente | Comune di Esempio, URP |
| `{richiedente}`, `{qualita}` | persona fisica che firma e suo ruolo | Mario Rossi, legale rappresentante dell'Associazione Hermes |
| `{pec_ricezione}` | domicilio digitale per le risposte (come nel modello 0.4 di Accesso Civico Online) | risposte@pec.esempio.it |
| `{contratti}` | da 1 a 10 CIG dell'ente, ciascuno con anno e oggetto come risulta nella BDNCP | B1234567AB (2025), «Licenze Microsoft 365 per 3 anni»; B7654321CD (2024), «Software di gestione del protocollo» |
| `{codice_pratica}`, `{impronta}` | identificativo univoco e sha256 del testo | VC-2027-000123 |
| `{gu_decreto}` | estremi del decreto di riordino del CAD in Gazzetta Ufficiale | d.lgs. … n. …, GU n. … del … |
| `{luogo_data}`, `{firma}` | luogo, data e firma | Milano, … |

## Testo della richiesta

---

**A:** {ente} — {ufficio}
**PEC:** {pec_destinatario}
**Oggetto:** Istanza di accesso civico generalizzato (art. 5 c. 2 d.lgs. 33/2013) — valutazione comparativa del software (art. 68 d.lgs. 82/2005, CAD) per i CIG indicati — rif. {codice_pratica}

Il sottoscritto {richiedente}, {qualita}, **domicilio digitale per ogni comunicazione relativa alla presente istanza: {pec_ricezione}**, chiede ai sensi dell'art. 5 c. 2 del d.lgs. 33/2013 l'accesso ai seguenti documenti, già detenuti da codesta amministrazione.

**1. Documenti richiesti.** Per ciascuna delle acquisizioni indicate (da 1 a 10):

- CIG **{cig}** ({anno}) — {oggetto}  *(una riga per contratto)*

1. la **valutazione comparativa tecnica ed economica** prevista dall'art. 68 c. 1 e 1-bis CAD;
2. il **documento descrittivo delle esigenze** e gli eventuali documenti sulla ricerca di soluzioni a riuso od open source (Linee guida AgID su acquisizione e riuso di software, determinazione n. 115/2019, cap. 2);
3. l'atto che motiva la scelta ai sensi dell'art. 68 c. 1-ter CAD, se diverso dalla decisione di contrarre.

Se un documento è già pubblicato, basta indicarne il link. Se l'acquisizione è avvenuta per adesione a una convenzione o a un accordo quadro, basta indicarlo.

Sappiamo che la valutazione comparativa è un adempimento spesso nuovo per gli uffici e che le prassi sono molto diverse da ente a ente. **Se per una delle acquisizioni il documento non è stato redatto in forma autonoma, saremo grati se vorrete semplicemente indicarlo nella risposta**: è un'informazione preziosa per capire quali strumenti servono alle amministrazioni in vista dei nuovi obblighi. La richiesta non comporta la formazione di documenti nuovi né elaborazioni di dati.

**Non si chiedono** offerte tecniche o economiche degli operatori, codice sorgente, configurazioni o dati personali. Dove presenti, si accetta l'oscuramento.

**2. Modalità.** Copia in formato elettronico, nel formato in cui i documenti sono detenuti, via PEC al domicilio digitale sopra indicato. Il sottoscritto resta a disposizione per chiarimenti o per ridefinire l'oggetto, se utile all'ufficio (Circolare FOIA n. 2/2017, § 3.1 e § 7 lett. d). Se ricorrono limiti dell'art. 5-bis, si chiede l'accesso parziale (art. 5-bis c. 4) con indicazione, per ciascun documento, del limite applicato.

**3. Informazioni per l'ufficio** (non modificano l'oggetto della richiesta; il dettaglio è nell'allegato).

*a) Le novità del CAD.* Il {gu_decreto}, che riordina il CAD, prevede che la valutazione comparativa sia redatta secondo un modello standard definito da AgID e pubblicata sul sito istituzionale ai sensi dell'art. 9 del d.lgs. 33/2013, cioè in «Amministrazione trasparente». [testo da allineare al decreto definitivo]

*b) L'orientamento della giurisprudenza.* La Corte costituzionale (sent. n. 122/2010) ha chiarito che la preferenza per il software libero è legittima e presuppone la valutazione comparativa dell'art. 68 CAD; il Consiglio di Stato (sez. IV, sent. n. 4857/2025) ha ricordato che la scelta del software spetta all'amministrazione «secondo i criteri di valutazione indicati negli artt. 68 e 69 CAD». Sull'accesso, l'Adunanza plenaria del Consiglio di Stato (sent. n. 10/2020) ha stabilito che l'accesso civico generalizzato si applica anche agli atti dei contratti pubblici.

*c) Lo scopo.* La richiesta fa parte del progetto senza scopo di lucro «Valutazione Comparativa» di Hermes Center (https://valutazionecomparativa.it): raccogliamo esempi di valutazioni comparative per mettere a disposizione degli uffici modelli, istruzioni e strumenti gratuiti, accanto a quelli ufficiali di AgID e Developers Italia, e per accompagnare le amministrazioni verso i nuovi obblighi. I documenti ricevuti potranno essere pubblicati, previo oscuramento dei dati personali. Gli uffici interessati sono benvenuti nella comunità del progetto.

Si ricordano il termine di 30 giorni (art. 5 c. 6) e, in caso di diniego o mancata risposta, la facoltà di riesame presso il RPCT (art. 5 c. 7). Si allegano la nota informativa e copia del documento d'identità del richiedente (art. 65 c. 1 lett. c CAD), salvo invio dal suo domicilio digitale.

Allegati: 1. Nota informativa «Valutazione comparativa del software: novità, giurisprudenza e strumenti per gli uffici»; 2. documento d'identità.

{luogo_data} — {firma}

Identificativo della richiesta: {codice_pratica} · impronta {impronta}

---

Lunghezza indicativa: circa 750 parole, una pagina e mezza in PDF, più l'allegato di due pagine.

## Allegato 1: nota informativa per l'ufficio

Testo per esteso, in PDF allegato a ogni richiesta. Non contiene richieste: spiega e offre aiuto.

---

**Valutazione comparativa del software: novità, giurisprudenza e strumenti per gli uffici**
*Nota informativa allegata alla richiesta {codice_pratica} — Associazione Hermes, progetto «Valutazione Comparativa»*

**1. Che cos'è la valutazione comparativa.** Prima di acquisire un programma informatico, l'amministrazione confronta, sotto il profilo tecnico ed economico, le soluzioni disponibili: software sviluppato per conto della PA, riuso di software di altre amministrazioni, software libero o a codice aperto, servizi cloud, software proprietario o combinazioni di questi (art. 68 c. 1 CAD). Il confronto considera costo complessivo, interoperabilità, sicurezza, protezione dei dati e livelli di servizio (c. 1-bis). Se dal confronto risulta impossibile ricorrere a soluzioni a riuso o open source, si può acquistare software proprietario motivando la scelta (c. 1-ter). Le Linee guida AgID su acquisizione e riuso di software (determinazione n. 115/2019, cap. 2) descrivono le fasi: analisi delle esigenze, ricerca di soluzioni a riuso e open source (catalogo di Developers Italia), confronto e decisione.

**2. Che cosa cambia con il riordino del CAD.** Il {gu_decreto} prevede che la valutazione comparativa sia redatta secondo un **modello standard definito da AgID** e **pubblicata** sul sito istituzionale ai sensi dell'art. 9 del d.lgs. 33/2013, in «Amministrazione trasparente». Introduce inoltre la gestione condivisa dell'evoluzione e della manutenzione delle soluzioni usate da almeno tre amministrazioni (riuso collaborativo, art. 69). [paragrafo da allineare al testo definitivo]

**3. L'orientamento della giurisprudenza sulla preferenza per il software libero.**
- *Corte costituzionale, sent. n. 122/2010*: la preferenza per il software libero non viola la concorrenza, perché «software libero» indica una caratteristica giuridica (la licenza) e non un prodotto o un marchio; la preferenza è legittima in quanto passa per la valutazione comparativa.
- *Consiglio di Stato, sez. IV, sent. n. 4857/2025*: la scelta del software da parte dell'amministrazione segue «i criteri di valutazione indicati negli artt. 68 e 69 CAD».

**4. Perché l'accesso civico.** L'accesso civico generalizzato serve a «favorire forme diffuse di controllo sul perseguimento delle funzioni istituzionali e sull'utilizzo delle risorse pubbliche e di promuovere la partecipazione al dibattito pubblico» (art. 5 c. 2 d.lgs. 33/2013) e si applica anche agli atti dei contratti pubblici (Cons. Stato, Ad. plen., sent. n. 10/2020; art. 35 c. 1 d.lgs. 36/2023).


**5. Gli scopi del progetto e gli strumenti gratuiti.** «Valutazione Comparativa» è un'iniziativa aperta e senza scopo di lucro promossa da Hermes Center. Vuole aiutare le amministrazioni a fare valutazioni comparative serie, nella linea del riuso, del software libero e dell'efficienza:
- una base dati aperta di esempi di valutazioni comparative;
- istruzioni e una procedura guidata, con le alternative open source per le soluzioni più diffuse;
- la misura dell'applicazione dell'art. 68, prima e dopo la riforma;
- una comunità aperta a uffici, fornitori e società civile.

Strumenti ufficiali: [Linee guida AgID](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html), [catalogo del software di Developers Italia](https://developers.italia.it/it/software), [guida «Confrontare le soluzioni software»](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software), [tool di valutazione comparativa AgID-Nexa](https://github.com/AgID/ccros-valcomp).

Contatti: https://valutazionecomparativa.it · canale della comunità indicato sul sito.

---

## Perché questa forma

**Il rischio.** Una richiesta di accesso civico «identifica i dati, le informazioni o i documenti richiesti e non richiede motivazione» (art. 5 c. 3 d.lgs. 33/2013). Aggiungere contenuti informativi può far sembrare la richiesta non pertinente, di pressione o promozionale; una richiesta generica può sembrare esplorativa (Linee guida ANAC 1309/2016, § 4.2); molte richieste uguali possono sembrare massive (Ad. plen. 10/2020, § 36.6; Circolare FOIA 2/2017, § 7 lett. d).

**Come il testo lo mitiga.**

1. **Oggetto chiuso: fino a 10 CIG.** Ogni richiesta individua contratti precisi, con anno e oggetto: nessuna ricerca o elaborazione per l'ufficio, nessun rischio di richiesta esplorativa.
2. **Oggetto separato e in testa.** I documenti richiesti sono nel § 1, numerati, con nomi presi dalla norma e dalle Linee guida AgID. Il § 3 è dichiarato «informazioni per l'ufficio» che «non modificano l'oggetto»; il dettaglio sta nell'allegato, che non contiene richieste.
3. **Tono collaborativo.** La mancata redazione si chiede come informazione utile, riconoscendo che l'adempimento è spesso nuovo e guardando alla conformità futura; nessun giudizio, nessuna minaccia di segnalazione.
4. **Dialogo e ripiego.** Disponibilità a chiarire o ridefinire l'oggetto (Circolare FOIA 2/2017, § 3.1 e § 7 lett. d); richiesta di accesso parziale.
5. **Motivazione utile, non necessaria.** Il § 3 e l'allegato aiutano l'ufficio a valutare la rilevanza dell'interesse conoscitivo (Circolare FOIA 2/2017, § 7 lett. d) e a capire che cosa cambierà con la riforma.
6. **Tempi.** Si invia solo con il decreto definitivo: si citano norme in vigore, non uno schema.
7. **Carico per ente.** Ogni ente riceve una sola richiesta con al massimo 10 CIG; i limiti di frequenza e la distribuzione nel tempo sono quelli di Accesso Civico Online ([analisi legale](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/analisi.md), § 3).

### Domande aperte per la revisione legale

1. **Contenuti informativi nel corpo e in allegato** (scelta di Fabio): la forma breve nel § 3 e la nota allegata sono adeguate? Il tono dell'allegato può sembrare promozionale?
2. **Valutazione non redatta.** La formula collaborativa («saremo grati se vorrete indicarlo») è corretta, senza che sembri la richiesta di una dichiarazione nuova? Che valore ha una risposta di questo tipo se la usiamo nel cruscotto di conformità?
3. **Selezione dei CIG.** Con la D-29 i CIG non si scelgono più per fornitore (Microsoft, Google, Amazon) ma fra tutti gli acquisti di software dell'ente: resta corretto chiedere la valutazione comparativa anche per manutenzioni e rinnovi, o per acquisti piccoli, per cui le Linee guida AgID prevedono un percorso semplificato (A-10)?
4. **Citazione di Cons. Stato 4857/2025.** La sentenza riguarda un accesso difensivo al codice sorgente di una piattaforma di gara; il passaggio sugli artt. 68-69 CAD è nella motivazione. Va bene citarla così? La stessa sentenza legge nell'art. 30 d.lgs. 36/2023 una «chiara preferenza per gli algoritmi open source», mentre il testo dell'art. 30 c. 2 parla di «disponibilità del codice sorgente»: per questo non usiamo quella frase.
5. **Campagna su molti enti.** L'Ad. plen. 10/2020 (§ 36.6) parla di richieste massive plurime da richiedenti riconducibili allo stesso centro di interessi. Si applica a richieste uguali inviate a enti **diversi**, una per ente con fino a 10 CIG? Con 10 CIG e 3 documenti per CIG la richiesta resta proporzionata (Circolare FOIA 2/2017, § 7 lett. d)? (Stessa domanda dell'analisi di Accesso Civico Online, § 3.)
6. **Pubblicazione.** La frase sulla pubblicazione dei documenti ricevuti, con oscuramento dei dati personali, è sufficiente come informativa all'ente?
7. **Firmatario.** Associazione Hermes nella persona del legale rappresentante: servono altri dati (codice fiscale dell'associazione, sede) o un atto che provi la rappresentanza?

## Cosa abbiamo verificato

- **Verificati sul testo integrale** (fonte ufficiale aperta il 10/12/2026): Ad. plen. 10/2020 (principio di diritto lett. c, § 22.2, § 30.3, § 36.6); Cons. Stato, sez. IV, 4857/2025 (passaggi su artt. 68-69 CAD e art. 30 d.lgs. 36/2023); art. 5 d.lgs. 33/2013; artt. 30, 35 e 36 d.lgs. 36/2023; Linee guida ANAC 1309/2016 § 4.2 e § 8.3; Circolare FOIA 2/2017 § 3.1, § 7 lett. d, § 8. Corte cost. 122/2010 e AG 476 sono verificati in [Fonti e quadro normativo](../ricerca/fonti.html).
- **Circolare FOIA 1/2019** (Ministro Bongiorno): letta in una copia pubblicata dalla Regione Abruzzo, non sul sito della Funzione pubblica. Utile il § 3 (l'accesso generalizzato è un diritto fondamentale; i regolamenti interni non possono escludere categorie di atti) e il § 4 (gratuità). Data esatta della firma **[da verificare]**.
- **Sentenze TAR che annullano un acquisto per mancata valutazione comparativa**: non trovate (vedi [Fonti](../ricerca/fonti.html), sez. 5). **[da verificare]**
- **Altre pronunce sulle richieste massive** citate nell'analisi di Accesso Civico Online (Cons. Stato, sez. IV, 9470/2024; TAR Lazio 5801/2023; TAR Campania 2486/2019): non lette nel testo integrale. **[da verificare]** Cons. Stato, sez. VI, 13/8/2019 n. 5702 è citata dalla stessa Ad. plen. 10/2020 (§ 36.6), ma non l'abbiamo letta.

## Fonti

Data di consultazione di tutte le fonti: **10/12/2026**.

| fonte | ente | che cosa usiamo | stato |
|---|---|---|---|
| [d.lgs. 33/2013, art. 5](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art5) | Normattiva | c. 2 «forme diffuse di controllo»; c. 3 nessuna motivazione; c. 6 30 giorni; c. 7 riesame | verificata |
| [d.lgs. 82/2005 (CAD), art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68) | Normattiva | c. 1, 1-bis, 1-ter: valutazione comparativa e motivazione | verificata |
| [Linee guida AgID su acquisizione e riuso di software (det. 115/2019)](https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf) | AgID | cap. 2: documento delle esigenze, ricerca riuso e open source, «accertata impossibilità» | verificata (in [Fonti](../ricerca/fonti.html)) |
| [AG 476, testo dello schema](https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?leg=XIX&file=0476.pdf) e [scheda Camera](https://www.camera.it/leg19/682?atto=476&tipoAtto=atto&idLegislatura=19&tab=) | Camera dei deputati | art. 6: modello standard AgID e pubblicazione ex art. 9 d.lgs. 33/2013 | verificata (in [Fonti](../ricerca/fonti.html)); testo finale **[da verificare]** |
| [Corte cost., sent. 122/2010](https://www.cortecostituzionale.it/scheda-pronuncia/2010/122) | Corte costituzionale | software libero come caratteristica giuridica; preferenza che presuppone la valutazione comparativa | verificata (in [Fonti](../ricerca/fonti.html)); il sito oggi blocca gli accessi automatici |
| [Cons. Stato, sez. IV, 4/6/2025 n. 4857](https://mdp.giustizia-amministrativa.it/visualizza/?nodeRef=&schema=cds&nrg=202500441&nomeFile=202504857_11.html&subDir=Provvedimenti) | Giustizia amministrativa | scelta del software «secondo i criteri di valutazione indicati negli artt. 68 e 69 CAD»; lettura dell'art. 30 d.lgs. 36/2023; appello respinto | verificata sul sito ufficiale |
| [Cons. Stato, Ad. plen., 2/4/2020 n. 10](https://mdp.giustizia-amministrativa.it/visualizza/?nodeRef=&schema=cds&nrg=201904009&nomeFile=202000010_11.html&subDir=Provvedimenti) | Giustizia amministrativa | principio lett. c (accesso civico ad atti di gara ed esecuzione); § 22.2; § 30.3 «controllo diffuso»; § 36.6 richieste massive | verificata sul sito ufficiale |
| [d.lgs. 36/2023, art. 35](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art35) | Normattiva | c. 1 richiamo agli artt. 5 e 5-bis d.lgs. 33/2013; c. 4 segreti tecnici o commerciali, piattaforme coperte da privativa | verificata |
| [d.lgs. 36/2023, art. 36](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art36) | Normattiva | accesso degli offerenti e oscuramenti: non riguarda la nostra richiesta | verificata |
| [d.lgs. 36/2023, art. 30](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art30) | Normattiva | c. 2 lett. a: disponibilità del codice sorgente nelle soluzioni automatizzate | verificata |
| [Linee guida ANAC, delibera 1309/2016](https://www.anticorruzione.it/documents/91439/120369/Del.1309.2016.det.LNfoia.pdf/5246e916-b809-2ffe-ace7-5c111a542369?t=1587760024893) | ANAC | § 4.2 richieste esplorative, nessun obbligo di elaborare, richieste irragionevoli; § 8.3 interessi economici e commerciali | verificata |
| [Circolare FOIA n. 2/2017 (30/5/2017)](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/index.html): [§ 3](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/_docs/modalita.html), [§ 7](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/_docs/dinieghi.html), [§ 8](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/_docs/dialogo.html) | Ministro per la PA – Funzione pubblica | identificazione dell'oggetto e chiarimenti prima dell'inammissibilità; richieste massive e dialogo cooperativo; società civile | verificata |
| [Circolare FOIA n. 1/2019](https://trasparenza.regione.abruzzo.it/system/files/allegati/882/2025-01-24/circolarefunzionepubblican12019.pdf) (copia Regione Abruzzo) | Ministro per la PA | § 3 diritto fondamentale e limiti dei regolamenti; § 4 gratuità | letta in copia; fonte ufficiale e data **[da verificare]** |
| [Guida «Confrontare le soluzioni software»](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software) | Developers Italia | strumento ufficiale citato nella richiesta | verificata (in [Fonti](../ricerca/fonti.html)) |
| [Modello di richiesta](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/modello-richiesta.md) e [analisi legale](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/analisi.md) di Accesso Civico Online | Hermes Center | struttura, segnaposti, regole su richieste massive | documenti interni (versioni 0.4) |

## Registro delle revisioni

| versione | data | cambiamento |
|---|---|---|
| 0.6 | 11/12/2026 | decisione di Fabio D-30: il SaaS è software, il cloud senza software no; nei 10 CIG uno Microsoft, uno Google e uno per ciascun gestionale principale, il resto per importo |
| 0.5 | 11/12/2026 | decisione di Fabio D-29: tutti gli enti che dal 2024 hanno acquistato software (anche cloud / SaaS), fino a 10 CIG per ente; nuova [selezione dei CIG](#selezione-dei-cig) dai dati dell'Osservatorio; categoria e schema di estrazione per Accesso Civico Online in `strumenti/campagna_aco/` |
| 0.1 | 10/12/2026 | prima bozza: testo con varianti A (CIG) e B (periodo), tre paragrafi informativi (decisione di Fabio del 10/12/2026), «Perché questa forma», domande per la revisione legale, fonti |
| 0.4 | 10/12/2026 | allegato semplificato: giurisprudenza solo su CAD, accesso civico e contratti pubblici (decisione di Fabio) |
| 0.3 | 10/12/2026 | allegato: paragrafo sulla trasparenza del software (tolto nella 0.4) |
