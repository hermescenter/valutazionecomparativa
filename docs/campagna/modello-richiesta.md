---
title: Modello di richiesta di accesso civico
description: "Bozza del testo parametrico della richiesta di accesso civico generalizzato per ottenere da ogni ente i documenti di valutazione comparativa del software (art. 68 CAD), con le novità del CAD, la giurisprudenza su CAD e accesso e gli scopi del progetto."
---

# Modello di richiesta di accesso civico

**Stato: bozza 0.1 del 10/12/2026, in attesa di revisione legale. Nessuna richiesta è stata inviata.**

L'invio passerà da [Accesso Civico Online](https://github.com/hermescenter/accessociviconline), la piattaforma di Hermes Center per le campagne di accesso civico, con le sue regole (una richiesta per ente, limiti di frequenza, distribuzione nel tempo, dialogo con l'ente). Prima del primo invio servono: la revisione legale di questo testo, una **prova a secco** (richieste generate ma non spedite, controllate a mano) e il **via libera di Fabio**.

Il testo riusa la struttura e i segnaposti `{...}` del [modello generico di Accesso Civico Online](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/modello-richiesta.md) (versione 0.4 del 2/12/2026). Decisione di Fabio del 10/12/2026: la richiesta porta con sé, in breve, le novità del CAD, l'orientamento della giurisprudenza e gli scopi del progetto. Le fonti di ogni affermazione sono nella [tabella in fondo](#fonti) e in [Fonti e quadro normativo](../ricerca/fonti.html).

## Parametri

| parametro | cosa contiene | esempio |
|---|---|---|
| `{ente}`, `{ufficio}`, `{pec_destinatario}` | destinatario da IndicePA o ufficio indicato in Amministrazione trasparente | Comune di Esempio, URP |
| `{richiedente}`, `{qualita}` | persona fisica che firma e suo ruolo | Mario Rossi, legale rappresentante dell'Associazione Hermes |
| `{pec_ricezione}` | domicilio digitale per le risposte (come nel modello 0.4 di Accesso Civico Online) | risposte@pec.esempio.it |
| `{data_inizio}`, `{data_fine}` | periodo delle acquisizioni, sempre limitato (proposta: 12 mesi) | 1/1/2025 – 31/12/2025 |
| `{elenco_cig}` | facoltativo: fino a 10 CIG di acquisti di software dello stesso ente, presi dalla BDNCP di ANAC | B1234567AB, B7654321CD |
| `{codice_pratica}`, `{impronta}` | identificativo univoco e sha256 del testo | VC-2027-000123 |
| `{luogo_data}`, `{firma}` | luogo, data e firma | Milano, … |

Se `{elenco_cig}` è presente, il software usa la **variante A** dell'oggetto (contratti individuati); altrimenti la **variante B** (periodo). La variante A è preferibile: vedi [Perché questa forma](#perché-questa-forma).

## Testo della richiesta

---

**A:** {ente} — {ufficio}
**PEC:** {pec_destinatario}
**Oggetto:** Istanza di accesso civico generalizzato (art. 5 c. 2 d.lgs. 33/2013) — documenti di valutazione comparativa del software (art. 68 d.lgs. 82/2005, CAD) — rif. {codice_pratica}

Il sottoscritto {richiedente}, {qualita}, **domicilio digitale per ogni comunicazione relativa alla presente istanza: {pec_ricezione}**, chiede ai sensi dell'art. 5 c. 2 del d.lgs. 33/2013 l'accesso ai seguenti documenti, già detenuti da codesta amministrazione.

**1. Documenti richiesti.**

*[Variante A]* Per ciascuna delle acquisizioni di software identificate dai CIG {elenco_cig}:
*[Variante B]* Per le acquisizioni di programmi informatici o parti di essi disposte da codesta amministrazione dal {data_inizio} al {data_fine}:

1. la **valutazione comparativa tecnica ed economica** prevista dall'art. 68 c. 1 e 1-bis CAD;
2. il **documento descrittivo delle esigenze** e gli eventuali documenti sulla ricerca di soluzioni a riuso od open source (Linee guida AgID su acquisizione e riuso di software, determinazione n. 115/2019, cap. 2);
3. l'atto che motiva la scelta ai sensi dell'art. 68 c. 1-ter CAD, se diverso dalla decisione di contrarre.

Se un documento è già pubblicato, basta indicarne il link. Se l'acquisizione è avvenuta per adesione a una convenzione o a un accordo quadro, basta indicarlo. **Se per un'acquisizione la valutazione comparativa non è stata redatta, si chiede di indicarlo nel provvedimento di risposta**: la richiesta non comporta la formazione di documenti nuovi né elaborazioni di dati.

**Non si chiedono** offerte tecniche o economiche degli operatori, codice sorgente, configurazioni o dati personali. Dove presenti, si accetta l'oscuramento.

**2. Modalità.** Copia in formato elettronico, nel formato in cui i documenti sono detenuti, via PEC al domicilio digitale sopra indicato. Se la richiesta appare onerosa, il sottoscritto è disponibile a ridefinirne l'oggetto o a ricevere i documenti in più invii (Circolare FOIA n. 2/2017, § 7 lett. d). Se ricorrono limiti dell'art. 5-bis, si chiede l'accesso parziale (art. 5-bis c. 4) con indicazione, per ciascun documento, del limite applicato.

**3. Informazioni per l'ufficio** (non modificano l'oggetto della richiesta).

*a) Le novità del CAD.* Lo schema di decreto legislativo di riordino del CAD, oggi all'esame del Parlamento (Atto del Governo n. 476), prevede che la valutazione comparativa sia redatta secondo un modello standard definito da AgID e pubblicata sul sito istituzionale ai sensi dell'art. 9 del d.lgs. 33/2013, cioè in «Amministrazione trasparente». I documenti già prodotti oggi saranno un utile punto di partenza.

*b) L'orientamento della giurisprudenza.* La Corte costituzionale (sent. n. 122/2010) ha chiarito che la preferenza per il software libero non riguarda un marchio o un prodotto e presuppone la valutazione comparativa dell'art. 68 CAD. Il Consiglio di Stato (sez. IV, sent. n. 4857/2025) ha ricordato che la scelta del software spetta all'amministrazione «secondo i criteri di valutazione indicati negli artt. 68 e 69 CAD». Sull'accesso, l'Adunanza plenaria del Consiglio di Stato (sent. n. 10/2020) ha stabilito che l'accesso civico generalizzato si applica anche agli atti delle procedure di gara e dell'esecuzione dei contratti pubblici, materia in cui l'esigenza di «un controllo diffuso» della collettività è «particolarmente avvertita»; l'art. 35 c. 1 del d.lgs. 36/2023 richiama a sua volta gli artt. 5 e 5-bis del d.lgs. 33/2013. La Commissione per l'accesso ai documenti amministrativi ricorda che il divieto di istanze «preordinate ad un controllo generalizzato» (art. 24 c. 3 l. 241/1990) riguarda l'accesso documentale, mentre l'accesso civico generalizzato ha proprio lo scopo di favorire «forme diffuse di controllo» (art. 5 c. 2 d.lgs. 33/2013).

*c) Lo scopo.* La richiesta fa parte del progetto senza scopo di lucro «Valutazione Comparativa» di Hermes Center (https://valutazionecomparativa.it), che raccoglie in un archivio aperto le valutazioni comparative delle amministrazioni per misurare come è applicato l'art. 68 CAD e per mettere a disposizione degli uffici esempi, istruzioni e strumenti gratuiti, oltre agli strumenti ufficiali di AgID e Developers Italia (https://developers.italia.it/it/guide/confrontare-le-soluzioni-software). I documenti ricevuti potranno essere pubblicati, previo oscuramento dei dati personali.

Si ricordano il termine di 30 giorni (art. 5 c. 6) e, in caso di diniego o mancata risposta, la facoltà di riesame presso il RPCT (art. 5 c. 7). Si allega copia del documento d'identità del richiedente (art. 65 c. 1 lett. c CAD), salvo invio dal suo domicilio digitale.

{luogo_data} — {firma}

Identificativo della richiesta: {codice_pratica} · impronta {impronta}

---

Lunghezza indicativa: circa 700 parole, una pagina e mezza in PDF.

## Perché questa forma

**Il rischio.** Una richiesta di accesso civico «identifica i dati, le informazioni o i documenti richiesti e non richiede motivazione» (art. 5 c. 3 d.lgs. 33/2013). Aggiungere paragrafi informativi può far sembrare la richiesta:

- **non pertinente o confusa**: l'ufficio potrebbe non capire che cosa deve consegnare, o leggerla come una segnalazione o una diffida;
- **generica o esplorativa**: le Linee guida ANAC (delibera 1309/2016, § 4.2) escludono le richieste «meramente esplorative» e quelle che non consentono di individuare i documenti almeno per natura e oggetto;
- **massiva**: l'Adunanza plenaria (sent. 10/2020, § 36.6) e la Circolare FOIA 2/2017 (§ 7 lett. d) consentono di respingere richieste che comportano un carico irragionevole e le «richieste massive plurime» che arrivano in un periodo limitato da richiedenti riconducibili «ad uno stesso centro di interessi»;
- **pretestuosa o di pressione**: un tono promozionale o accusatorio può far pensare a un intento diverso dalla conoscenza.

**Come il testo lo mitiga.**

1. **Oggetto separato e in testa.** I documenti richiesti sono nel § 1, numerati, con nomi presi dalla norma e dalle Linee guida AgID. Il § 3 è dichiarato «informazioni per l'ufficio» che «non modificano l'oggetto»: se l'ufficio lo salta, la richiesta resta completa.
2. **Nessuna elaborazione.** Si chiedono solo documenti esistenti; per quelli non redatti basta dirlo nel provvedimento di risposta, che l'ente deve comunque adottare (art. 5 c. 6). Le Linee guida ANAC (§ 4.2) escludono l'obbligo di «formare o raccogliere» informazioni nuove.
3. **Perimetro chiuso.** Tre tipi di documento, un periodo limitato o fino a 10 CIG, esclusioni esplicite (offerte, codice sorgente, dati personali). Questo tiene la richiesta lontana dai limiti dell'art. 35 c. 4 d.lgs. 36/2023 (segreti tecnici o commerciali nelle offerte, piattaforme coperte da privativa) e dall'art. 5-bis c. 2 lett. c d.lgs. 33/2013.
4. **Dialogo e ripiego.** Disponibilità a ridefinire l'oggetto e a ricevere i documenti in più invii, come chiede la Circolare FOIA 2/2017 (§ 3.1 e § 7 lett. d); richiesta di accesso parziale.
5. **Motivazione utile, non necessaria.** Il § 3 non è richiesto dalla legge, ma aiuta l'ufficio a valutare la «rilevanza dell'interesse conoscitivo», uno dei criteri per le richieste onerose (Circolare FOIA 2/2017, § 7 lett. d), e anticipa un diniego basato sul «controllo generalizzato», che vale per l'accesso documentale e non per quello civico (Ad. plen. 10/2020, § 22.2; Relazione CADA 2022). La Circolare 2/2017 (§ 8.1) chiede particolare attenzione per le richieste delle organizzazioni della società civile.
6. **Aiuto all'ente.** Il § 3 a) e c) spiega che cosa cambierà con la riforma e dove trovare strumenti gratuiti: l'ufficio ha un motivo concreto per rispondere e per pubblicare.
7. **Tono sobrio.** Nessun giudizio sull'ente, nessuna minaccia di segnalazione, niente aggettivi sul progetto. Le citazioni sono poche e verificate sul testo integrale.
8. **Carico per ente.** Ogni ente riceve una sola richiesta; i limiti di frequenza e la distribuzione nel tempo sono quelli di Accesso Civico Online ([analisi legale](https://github.com/hermescenter/accessociviconline/blob/main/docs/legale/analisi.md), § 3).

### Domande aperte per la revisione legale

1. **Paragrafi informativi nel corpo o in allegato?** Il § 3 nel corpo della richiesta è una decisione di Fabio. Va bene così, o è più prudente spostarlo in una nota informativa allegata, lasciando nel corpo solo una riga con il link?
2. **Variante B (periodo senza CIG).** Chiedere i documenti per «le acquisizioni di software» di un periodo obbliga l'ente a individuare quali acquisti sono software. È ancora una richiesta che identifica i documenti (art. 5 c. 3; Linee guida ANAC § 4.2), o rischia di essere vista come esplorativa o come elaborazione? Conviene usare solo la variante A, con i CIG presi dalla BDNCP?
3. **«Indicare che non è stata redatta».** È corretto chiedere all'ente di indicare nel provvedimento che la valutazione non esiste, senza che sembri la richiesta di una dichiarazione nuova? Che valore ha una risposta di questo tipo se poi la pubblichiamo nel cruscotto di conformità?
4. **Citare uno schema di decreto.** È opportuno citare l'Atto del Governo n. 476 prima dell'approvazione definitiva? Se il decreto viene adottato prima dell'invio, il § 3 a) va riscritto con gli estremi della Gazzetta Ufficiale.
5. **Citazione di Cons. Stato 4857/2025.** La sentenza riguarda un accesso difensivo al codice sorgente di una piattaforma di gara; il passaggio sugli artt. 68-69 CAD è un passaggio della motivazione, non il principio della decisione. Va bene citarla così, o è meglio toglierla? La stessa sentenza legge nell'art. 30 d.lgs. 36/2023 una «chiara preferenza per gli algoritmi open source», mentre il testo dell'art. 30 c. 2 parla di «disponibilità del codice sorgente»: per questo nella richiesta non usiamo quella frase.
6. **CADA.** La Commissione per l'accesso non è competente sull'accesso civico (Relazione 2022). È corretto citarla solo per la distinzione fra accesso documentale e civico, o la citazione rischia di confondere l'ufficio sul rimedio (riesame al RPCT, non ricorso alla CADA)?
7. **Campagna su molti enti.** L'Ad. plen. 10/2020 (§ 36.6) parla di richieste massive plurime da richiedenti riconducibili allo stesso centro di interessi. Si applica a richieste uguali inviate a enti **diversi**, una per ente? (Stessa domanda dell'analisi di Accesso Civico Online, § 3.)
8. **Pubblicazione.** La frase sulla pubblicazione dei documenti ricevuti, con oscuramento dei dati personali, è sufficiente come informativa all'ente?
9. **Firmatario.** Associazione Hermes nella persona del legale rappresentante: servono altri dati (codice fiscale dell'associazione, sede) o un atto che provi la rappresentanza?

## Cosa abbiamo verificato

- **Verificati sul testo integrale** (fonte ufficiale aperta il 10/12/2026): Ad. plen. 10/2020 (principio di diritto lett. c, § 22.2, § 30.3, § 36.6); Cons. Stato, sez. IV, 4857/2025 (passaggi su artt. 68-69 CAD e art. 30 d.lgs. 36/2023); art. 5 d.lgs. 33/2013; artt. 30, 35 e 36 d.lgs. 36/2023; Linee guida ANAC 1309/2016 § 4.2 e § 8.3; Circolare FOIA 2/2017 § 3.1, § 7 lett. d, § 8; Relazione CADA per il 2022. Corte cost. 122/2010 e AG 476 sono verificati in [Fonti e quadro normativo](../ricerca/fonti.html).
- **CADA, che cosa dice.** Nella Relazione per il 2022 la Commissione dichiara inammissibili per incompetenza i ricorsi contro i dinieghi di accesso civico, «che esulano dalla competenza della Commissione per l'accesso, per espressa previsione di legge», e in un parere del 22/9/2022 premette «di non essere competente per le istanze di accesso civico – semplice e generalizzato». Ricorda anche che il divieto di «controllo generalizzato» è dell'art. 24 c. 3 l. 241/1990.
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
