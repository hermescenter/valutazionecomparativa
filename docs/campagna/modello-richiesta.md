---
title: Modello di richiesta di accesso civico
description: "Bozza del testo della richiesta di accesso civico generalizzato per ottenere da ogni ente due documenti di valutazione comparativa del software (art. 68 CAD), in tono collaborativo, con le novità del CAD, la giurisprudenza sulla preferenza per il software libero e gli scopi del progetto, nel corpo e in allegato."
---

# Modello di richiesta di accesso civico

**Stato: bozza 0.3 del 10/12/2026, in attesa di revisione legale. Nessuna richiesta è stata inviata.**

**Quando si invia.** Solo **dopo che il decreto di riordino del CAD sarà definitivo e pubblicato** (oggi è lo schema Atto del Governo n. 476; decisione di Fabio del 10/12/2026). Prima dell'invio il paragrafo sulle novità del CAD va riscritto con gli estremi della Gazzetta Ufficiale e con il testo definitivo dell'art. 68.

L'invio passerà da [Accesso Civico Online](https://github.com/hermescenter/accessociviconline), la piattaforma di Hermes Center per le campagne di accesso civico, con le sue regole (una richiesta per ente, limiti di frequenza, distribuzione nel tempo, dialogo con l'ente). Prima del primo invio servono: la revisione legale di questo testo, una **prova a secco** (richieste generate ma non spedite, controllate a mano) e il **via libera di Fabio**.

Il testo riusa la struttura e i segnaposti `{...}` del [modello generico di Accesso Civico Online](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/modello-richiesta.md) (versione 0.4 del 2/12/2026). Le fonti di ogni affermazione sono nella [tabella in fondo](#fonti) e in [Fonti e quadro normativo](../ricerca/fonti.html).

## Le scelte di Fabio (10/12/2026)

| tema | scelta |
|---|---|
| oggetto | **solo per CIG**, **2 CIG per richiesta**, una richiesta per ente |
| scelta dei CIG | **uno** con fornitore Microsoft, Google o Amazon; **uno** per un software gestionale (vedi [Selezione dei CIG](#selezione-dei-cig)) |
| contenuti informativi | novità del CAD, orientamento giurisprudenziale sulla preferenza per il software libero, scopi del progetto: **sia nel corpo della richiesta** (in breve) **sia in un allegato** (per esteso) |
| valutazione non redatta | si può chiedere all'ente di dirlo, **mai con tono inquisitorio**: sempre collaborativo e rivolto alla conformità futura |
| tempi | invii **solo dopo** il decreto definitivo e approvato |

## Selezione dei CIG

Per ogni ente si scelgono **al massimo 2 CIG**, dalla Banca dati nazionale dei contratti pubblici di ANAC (BDNCP) incrociata con i dati di spesa ICT dell'Osservatorio:

1. **CIG «grandi piattaforme»**: un acquisto di software o servizi cloud il cui fornitore (o produttore, se l'acquisto passa da un rivenditore) è **Microsoft, Google o Amazon** (es. licenze Microsoft 365, Google Workspace, servizi AWS o Azure).
2. **CIG «gestionale»**: un acquisto di software gestionale (es. contabilità, protocollo e gestione documentale, tributi, anagrafe, personale, gestione delle pratiche).

Criteri comuni: contratti degli ultimi 3 anni, con l'importo più alto per l'ente in quella categoria; se l'ente non ha CIG in una categoria, la richiesta contiene un solo CIG; se non ne ha in nessuna, l'ente non riceve la richiesta. La regola di classificazione (fornitore, produttore, categoria) e l'elenco dei CIG scelti si pubblicano insieme alla campagna. **[da fare: regola di classificazione, #3 e #4]**

## Parametri

| parametro | cosa contiene | esempio |
|---|---|---|
| `{ente}`, `{ufficio}`, `{pec_destinatario}` | destinatario da IndicePA o ufficio indicato in Amministrazione trasparente | Comune di Esempio, URP |
| `{richiedente}`, `{qualita}` | persona fisica che firma e suo ruolo | Mario Rossi, legale rappresentante dell'Associazione Hermes |
| `{pec_ricezione}` | domicilio digitale per le risposte (come nel modello 0.4 di Accesso Civico Online) | risposte@pec.esempio.it |
| `{cig_1}`, `{oggetto_1}` | CIG «grandi piattaforme» e oggetto del contratto come risulta nella BDNCP | B1234567AB, «Licenze Microsoft 365 per 3 anni» |
| `{cig_2}`, `{oggetto_2}` | CIG «gestionale» e oggetto del contratto | B7654321CD, «Software di gestione del protocollo» |
| `{codice_pratica}`, `{impronta}` | identificativo univoco e sha256 del testo | VC-2027-000123 |
| `{gu_decreto}` | estremi del decreto di riordino del CAD in Gazzetta Ufficiale | d.lgs. … n. …, GU n. … del … |
| `{luogo_data}`, `{firma}` | luogo, data e firma | Milano, … |

## Testo della richiesta

---

**A:** {ente} — {ufficio}
**PEC:** {pec_destinatario}
**Oggetto:** Istanza di accesso civico generalizzato (art. 5 c. 2 d.lgs. 33/2013) — valutazione comparativa del software (art. 68 d.lgs. 82/2005, CAD) per i CIG {cig_1} e {cig_2} — rif. {codice_pratica}

Il sottoscritto {richiedente}, {qualita}, **domicilio digitale per ogni comunicazione relativa alla presente istanza: {pec_ricezione}**, chiede ai sensi dell'art. 5 c. 2 del d.lgs. 33/2013 l'accesso ai seguenti documenti, già detenuti da codesta amministrazione.

**1. Documenti richiesti.** Per ciascuna delle due acquisizioni:

- CIG **{cig_1}** — {oggetto_1}
- CIG **{cig_2}** — {oggetto_2}

1. la **valutazione comparativa tecnica ed economica** prevista dall'art. 68 c. 1 e 1-bis CAD;
2. il **documento descrittivo delle esigenze** e gli eventuali documenti sulla ricerca di soluzioni a riuso od open source (Linee guida AgID su acquisizione e riuso di software, determinazione n. 115/2019, cap. 2);
3. l'atto che motiva la scelta ai sensi dell'art. 68 c. 1-ter CAD, se diverso dalla decisione di contrarre.

Se un documento è già pubblicato, basta indicarne il link. Se l'acquisizione è avvenuta per adesione a una convenzione o a un accordo quadro, basta indicarlo.

Sappiamo che la valutazione comparativa è un adempimento spesso nuovo per gli uffici e che le prassi sono molto diverse da ente a ente. **Se per una delle due acquisizioni il documento non è stato redatto in forma autonoma, saremo grati se vorrete semplicemente indicarlo nella risposta**: è un'informazione preziosa per capire quali strumenti servono alle amministrazioni in vista dei nuovi obblighi. La richiesta non comporta la formazione di documenti nuovi né elaborazioni di dati.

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

**5. Trasparenza del software pubblico.** La Commissione per l'accesso ai documenti amministrativi ha riconosciuto più volte l'accesso agli algoritmi e ai codici sorgente dei programmi usati dalle amministrazioni (plenum del 16/12/2021 e del 16/2/2022), in linea con il Consiglio di Stato (sez. VI, sent. n. 2270/2019: l'algoritmo deve essere «conoscibile»). Il codice dei contratti pubblici chiede di «assicurare la disponibilità del codice sorgente» delle soluzioni automatizzate (art. 30 c. 2 lett. a d.lgs. 36/2023).

**6. Gli scopi del progetto e gli strumenti gratuiti.** «Valutazione Comparativa» è un'iniziativa aperta e senza scopo di lucro promossa da Hermes Center. Vuole aiutare le amministrazioni a fare valutazioni comparative serie, nella linea del riuso e del software libero, dell'efficienza e della sovranità digitale:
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

1. **Oggetto chiuso: 2 CIG.** Ogni richiesta individua due contratti precisi, con il loro oggetto: nessuna ricerca o elaborazione per l'ufficio, nessun rischio di richiesta esplorativa.
2. **Oggetto separato e in testa.** I documenti richiesti sono nel § 1, numerati, con nomi presi dalla norma e dalle Linee guida AgID. Il § 3 è dichiarato «informazioni per l'ufficio» che «non modificano l'oggetto»; il dettaglio sta nell'allegato, che non contiene richieste.
3. **Tono collaborativo.** La mancata redazione si chiede come informazione utile, riconoscendo che l'adempimento è spesso nuovo e guardando alla conformità futura; nessun giudizio, nessuna minaccia di segnalazione.
4. **Dialogo e ripiego.** Disponibilità a chiarire o ridefinire l'oggetto (Circolare FOIA 2/2017, § 3.1 e § 7 lett. d); richiesta di accesso parziale.
5. **Motivazione utile, non necessaria.** Il § 3 e l'allegato aiutano l'ufficio a valutare la rilevanza dell'interesse conoscitivo (Circolare FOIA 2/2017, § 7 lett. d) e a capire che cosa cambierà con la riforma.
6. **Tempi.** Si invia solo con il decreto definitivo: si citano norme in vigore, non uno schema.
7. **Carico per ente.** Ogni ente riceve una sola richiesta con 2 CIG; i limiti di frequenza e la distribuzione nel tempo sono quelli di Accesso Civico Online ([analisi legale](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/analisi.md), § 3).

### Domande aperte per la revisione legale

1. **Contenuti informativi nel corpo e in allegato** (scelta di Fabio): la forma breve nel § 3 e la nota allegata sono adeguate? Il tono dell'allegato può sembrare promozionale?
2. **Valutazione non redatta.** La formula collaborativa («saremo grati se vorrete indicarlo») è corretta, senza che sembri la richiesta di una dichiarazione nuova? Che valore ha una risposta di questo tipo se la usiamo nel cruscotto di conformità?
3. **Selezione dei CIG per fornitore.** Scegliere un CIG con fornitore Microsoft, Google o Amazon può essere letto come un giudizio sui fornitori? Conviene non nominarli nella richiesta (oggi non sono nominati: compare solo l'oggetto del contratto)?
4. **Citazione di Cons. Stato 4857/2025.** La sentenza riguarda un accesso difensivo al codice sorgente di una piattaforma di gara; il passaggio sugli artt. 68-69 CAD è nella motivazione. Va bene citarla così? La stessa sentenza legge nell'art. 30 d.lgs. 36/2023 una «chiara preferenza per gli algoritmi open source», mentre il testo dell'art. 30 c. 2 parla di «disponibilità del codice sorgente»: per questo non usiamo quella frase.
5. **Campagna su molti enti.** L'Ad. plen. 10/2020 (§ 36.6) parla di richieste massive plurime da richiedenti riconducibili allo stesso centro di interessi. Si applica a richieste uguali inviate a enti **diversi**, una per ente con 2 CIG? (Stessa domanda dell'analisi di Accesso Civico Online, § 3.)
6. **Pubblicazione.** La frase sulla pubblicazione dei documenti ricevuti, con oscuramento dei dati personali, è sufficiente come informativa all'ente?
7. **Firmatario.** Associazione Hermes nella persona del legale rappresentante: servono altri dati (codice fiscale dell'associazione, sede) o un atto che provi la rappresentanza?

## Cosa abbiamo verificato

- **Verificati sul testo integrale** (fonte ufficiale aperta il 10/12/2026): Ad. plen. 10/2020 (principio di diritto lett. c, § 22.2, § 30.3, § 36.6); Cons. Stato, sez. IV, 4857/2025 (passaggi su artt. 68-69 CAD e art. 30 d.lgs. 36/2023); art. 5 d.lgs. 33/2013; artt. 30, 35 e 36 d.lgs. 36/2023; Linee guida ANAC 1309/2016 § 4.2 e § 8.3; Circolare FOIA 2/2017 § 3.1, § 7 lett. d, § 8; Relazione CADA per il 2022. Corte cost. 122/2010 e AG 476 sono verificati in [Fonti e quadro normativo](../ricerca/fonti.html).
- **CADA e software libero (verifica del 10/12/2026).** Lette le relazioni al Parlamento 2009-2022 e i 165 verbali dei plenum 2010-2023 su commissioneaccesso.it: la CADA **non tratta mai** la preferenza per il software libero, l'art. 68 CAD o la valutazione comparativa. Ha invece riconosciuto l'accesso ad algoritmi e codici sorgente: [16/12/2021](https://www.commissioneaccesso.it/media/57004/plenum-16-dicembre-2021.pdf) (software per le supplenze), [16/2/2022](https://www.commissioneaccesso.it/media/57006/plenum-16-febbraio-2022.pdf) (software di una prova Formez), [27/10/2016](https://www.commissioneaccesso.it/media/56670/plenum-27-ottobre-2016.pdf) (algoritmo della mobilità docenti). **Precedente sfavorevole:** il [19/3/2019](https://www.commissioneaccesso.it/media/56721/plenum-19-marzo-2019.pdf) ha respinto come «controllo generalizzato» (accesso documentale) una richiesta sui costi di un software e sull'opportunità di uno senza canoni: per questo la richiesta chiede solo documenti esistenti, non informazioni o giudizi. La CADA non è competente sull'accesso civico (plenum del 30/6/2015 e 16/2/2018): rimedi = riesame del RPCT e TAR.
- **Cons. Stato, sez. VI, 8/4/2019 n. 2270**: verificata su giustizia-amministrativa.it (algoritmo «conoscibile»). TAR Lazio 3769/2017, 3742/2017 e 13692/2020: **[da verificare]** sul sito ufficiale. Nella Relazione per il 2022 la Commissione dichiara inammissibili per incompetenza i ricorsi contro i dinieghi di accesso civico, «che esulano dalla competenza della Commissione per l'accesso, per espressa previsione di legge», e in un parere del 22/9/2022 premette «di non essere competente per le istanze di accesso civico – semplice e generalizzato». Ricorda anche che il divieto di «controllo generalizzato» è dell'art. 24 c. 3 l. 241/1990.
- **Circolare FOIA 1/2019** (Ministro Bongiorno): letta in una copia pubblicata dalla Regione Abruzzo, non sul sito della Funzione pubblica. Utile il § 3 (l'accesso generalizzato è un diritto fondamentale; i regolamenti interni non possono escludere categorie di atti) e il § 4 (gratuità). Data esatta della firma **[da verificare]**.
- **Pareri CADA specifici su atti di gara o documenti tecnici di acquisto**: **non trovati**. Le relazioni pubblicate sul sito della Commissione si fermano al 2022; quelle che abbiamo visto citate su gare riguardano l'accesso dei consiglieri comunali alle offerte tecniche (art. 43 TUEL), che non è il nostro caso. **[da verificare]**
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
| [Relazione CADA per l'anno 2022](https://www.commissioneaccesso.it/media/hwja5qt3/relazione_2022.pdf) | Commissione per l'accesso ai documenti amministrativi (PCM) | incompetenza sull'accesso civico; art. 24 c. 3 l. 241/1990; parere del 22/9/2022 | verificata |
| [CADA, relazioni al Parlamento](https://www.commissioneaccesso.it/it/attivita/relazioni-al-parlamento/) | CADA | elenco: l'ultima pubblicata è quella del 2022 | verificata; relazioni 2023-2025 **[da verificare]** |
| [Linee guida ANAC, delibera 1309/2016](https://www.anticorruzione.it/documents/91439/120369/Del.1309.2016.det.LNfoia.pdf/5246e916-b809-2ffe-ace7-5c111a542369?t=1587760024893) | ANAC | § 4.2 richieste esplorative, nessun obbligo di elaborare, richieste irragionevoli; § 8.3 interessi economici e commerciali | verificata |
| [Circolare FOIA n. 2/2017 (30/5/2017)](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/index.html): [§ 3](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/_docs/modalita.html), [§ 7](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/_docs/dinieghi.html), [§ 8](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/it/stabile/_docs/dialogo.html) | Ministro per la PA – Funzione pubblica | identificazione dell'oggetto e chiarimenti prima dell'inammissibilità; richieste massive e dialogo cooperativo; società civile | verificata |
| [Circolare FOIA n. 1/2019](https://trasparenza.regione.abruzzo.it/system/files/allegati/882/2025-01-24/circolarefunzionepubblican12019.pdf) (copia Regione Abruzzo) | Ministro per la PA | § 3 diritto fondamentale e limiti dei regolamenti; § 4 gratuità | letta in copia; fonte ufficiale e data **[da verificare]** |
| [Guida «Confrontare le soluzioni software»](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software) | Developers Italia | strumento ufficiale citato nella richiesta | verificata (in [Fonti](../ricerca/fonti.html)) |
| [Modello di richiesta](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/modello-richiesta.md) e [analisi legale](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/analisi.md) di Accesso Civico Online | Hermes Center | struttura, segnaposti, regole su richieste massive | documenti interni (versioni 0.4) |

## Registro delle revisioni

| versione | data | cambiamento |
|---|---|---|
| 0.1 | 10/12/2026 | prima bozza: testo con varianti A (CIG) e B (periodo), tre paragrafi informativi (decisione di Fabio del 10/12/2026), «Perché questa forma», domande per la revisione legale, fonti |
| 0.3 | 10/12/2026 | CADA: nessun riferimento alla preferenza per il software libero; aggiunto all'allegato il § 5 sulla trasparenza del software (CADA 2021-2022, Cons. Stato 2270/2019, art. 30 d.lgs. 36/2023) |
| 0.2 | 10/12/2026 | scelte di Fabio: solo CIG, 2 per richiesta (uno Microsoft/Google/Amazon, uno gestionale); informazioni nel corpo e in allegato (nuovo Allegato 1); tono collaborativo sulla valutazione non redatta; invio solo dopo il decreto definitivo; CADA tolta dal testo in attesa di chiarimento |
