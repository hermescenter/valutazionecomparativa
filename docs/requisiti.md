---
title: Requisiti per un documento di valutazione comparativa
description: "Requisiti per i documenti di valutazione comparativa del software (art. 68 CAD): riuso, preferenza per il software libero, ricerca documentata nei cataloghi, motivazione dell'acquisto proprietario, costo complessivo con costo di uscita, scala di qualità 0-3. Base degli skill per LLM."
---

# Requisiti per un documento di valutazione comparativa

**Versione 0.6 del 14/12/2026 · bozza da rivedere.** Questi requisiti servono a due cose: **valutare** i documenti che le PA pubblicano (skill di analisi) e **scriverne** di nuovi (skill di produzione). Chiedono che riuso, software libero e ricerche siano **documentati**, così che un terzo possa verificarli. Dove il progetto chiede più della legge, lo dice.

Fonti: art. 68 e 69 CAD, [Linee guida AgID su acquisizione e riuso di software](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html) (det. 115/2019, «LG»), schema di riordino del CAD (AG 476, non ancora in vigore), Regolamento cloud ACN 21007/2024 e fonti europee. L'analisi completa è in [Linee guida AgID e modelli](ricerca/linee-guida-e-modelli.html) e [Fonti e quadro normativo](ricerca/fonti.html).

## Come leggere i requisiti

| livello | significato |
|---|---|
| **OBBLIGO** | lo chiede il CAD o lo chiedono le LG («deve», «si richiede»). La colonna «fonte» dice quale. |
| **PROGETTO** | lo chiede **questo progetto**, non la legge: serve a rendere la valutazione verificabile. Mancare un requisito PROGETTO **non** vuol dire violare la legge. |

- ⛔ **essenziale**: se il requisito si applica e ha qualità 0, il merito non può essere alto (vedi «Tre risposte»).
- **Si applica se**: molti requisiti valgono solo per un certo percorso. Un documento che sceglie il **riuso** non deve dimostrare l'impossibilità del proprietario.
- Le norme si leggono **alla data del documento**: un requisito che si fonda solo su una fonte successiva (per esempio il Regolamento ACN 2024 per un atto del 2022) non si applica.

## Requisiti

| id | requisito | livello | si applica se | fonte |
|---|---|---|---|---|
| **A1** | Identifica amministrazione, procedimento (oggetto, CIG se c'è), data, e chi ha redatto e approvato il documento (ruolo). | PROGETTO | sempre | tracciabilità; art. 17 c. 1 lett. j-bis CAD (RTD) |
| **A3** ⛔ | Contiene una **valutazione vera**: confronta soluzioni o spiega con fatti del caso perché non ci sono alternative. La formula di rito o la copia della norma non bastano. La forma è libera. | OBBLIGO | sempre | art. 68 c. 1-bis e 1-ter («motivatamente»); LG § 2.4 («senza vincoli di forma») |
| **A5** | Dice dove è pubblicato (Amministrazione trasparente) o lo prevede. | PROGETTO (diventerà OBBLIGO se l'AG 476 sarà approvato) | sempre | AG 476 art. 6 |
| **B1** | Descrive le **esigenze**: fabbisogno, requisiti **indispensabili** e non, vincoli di budget e di tempo, norme tecniche da rispettare. | OBBLIGO | sempre | LG Fasi 1.1-1.2 |
| **B4** ⛔ | **Neutralità, niente marchi:** le esigenze descrivono funzioni, non un prodotto o un marchio. Un marchio, un brevetto o un'origine specifica si possono citare solo in via eccezionale, se l'oggetto non si può descrivere altrimenti, motivando e con «o equivalente». Per il rinnovo o l'estensione dello stesso prodotto il documento spiega perché non si cambia. | OBBLIGO | sempre | d.lgs. 36/2023, art. 79 e [allegato II.5](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36), parte II, A, punto 6 (divieto di marchi, «o equivalente»); prima del 1/7/2023 d.lgs. 50/2016, art. 68 c. 6 [da verificare]; art. 68 c. 1 CAD (neutralità tecnologica) |
| **B5** | Continuità con l'esistente e abitudini degli utenti non bastano da sole: se pesano, il loro costo (migrazione, formazione) è stimato per tutte le soluzioni. | PROGETTO | si invoca la continuità | LG § 2.3.2, § 2.7 |
| **C2** ⛔ | Si cercano **prima** soluzioni a riuso di altre PA sul catalogo **Developers Italia**, prima della scelta. La qualità dipende da quanto la ricerca è documentata (data, parole chiave, risultati con link). | OBBLIGO (ricerca) · PROGETTO (documentazione) | sempre | LG § 2.5, Fase 2.1 |
| **C3** | Ogni candidato a riuso o open source è valutato come chiedono le LG: conformità almeno dichiarata (interoperabilità, protezione dei dati, sicurezza, accessibilità) e parametri di qualità (copertura dei requisiti, manutentore, dipendenze, competenze, PA che lo usano, vitalità). Un candidato che copre la maggior parte dei requisiti ed è adattabile resta in gara: l'adattamento entra nei costi e nei tempi. | OBBLIGO | c'è almeno un candidato | LG Fasi 2.2, 2.5 |
| **C4** ⛔ | Ogni soluzione a riuso od open source scartata ha una **motivazione specifica**: quale requisito indispensabile non copre e perché adattarla costa troppo o richiede troppo tempo. | PROGETTO | si scarta almeno un candidato o una categoria (una ricerca documentata senza risultati non è uno scarto: conta in C2 e D1) | art. 68 c. 1-ter; LG Fase 2.7 |
| **D1** ⛔ | Se il riuso non basta, si cercano soluzioni **open source** almeno su Developers Italia, con la stessa documentazione di C2. | OBBLIGO | il riuso non è scelto | LG Fase 2.4 («DEVE») |
| **D3** | La ricerca open source comprende anche il **catalogo europeo** ([EU OSS Catalogue](https://interoperable-europe.ec.europa.eu/eu-oss-catalogue)). | PROGETTO | il riuso non è scelto; percorso completo | LG Fase 2.4 (facoltà); [guida Developers Italia](https://developers.italia.it/it/guide/confrontare-le-soluzioni-software) |
| **D4** | Per ogni candidato open source si verifica la **licenza** (approvata OSI) e la compatibilità con l'uso previsto. | OBBLIGO | c'è un candidato open source | LG § 2.3.1, Fase 2.4 |
| **D6** | La mancanza di competenze interne non basta a scartare l'open source: si considera anche l'erogazione come servizio o da un fornitore. | PROGETTO | si invocano le competenze | LG § 2.3.1, § 2.8 |
| **E1** ⛔ | Il proprietario è scelto solo con una **motivazione dell'impossibilità**: perché nessuna soluzione a riuso od open source soddisfa le esigenze almeno in larga misura. La decisione la richiama. | OBBLIGO | si sceglie il proprietario | art. 68 c. 1-ter; LG Fase 2.7 |
| **E2** | Si confrontano proprietario e **sviluppo ex novo** («make or buy»). Per acquisti piccoli basta spiegare perché lo sviluppo non è proporzionato. | OBBLIGO | si sceglie il proprietario | LG § 2.6, Fasi 3.2-3.3 |
| **E3** ⛔ | La soluzione proprietaria rispetta i **5 requisiti di ammissione**: interoperabilità, protezione dei dati, sicurezza, accessibilità, **esportazione gratuita e completa dei dati in formato aperto**. | OBBLIGO | si sceglie il proprietario | LG Fase 3.1 |
| **F1** | Le soluzioni sono confrontate con i **criteri** del c. 1-bis: costo complessivo, formati e interfacce aperti, interoperabilità, sicurezza, protezione dei dati, livelli di servizio. | OBBLIGO | sempre | art. 68 c. 1-bis; LG § 2.3.2 |
| **F2** | Il **costo complessivo (TCO)** copre il ciclo di vita, con lo stesso perimetro per tutte le soluzioni, voci separate e fonte dei prezzi. Se c'è la scelta fra installazione propria e servizio cloud, la decide il TCO. Precisione proporzionata all'importo. | OBBLIGO (ciclo di vita, cloud) · PROGETTO (perimetro, voci, fonti) | sempre | LG § 2.7, § 2.8 |
| **F3** ⛔ | Il TCO comprende il **costo di uscita** (migrazione verso un'altra soluzione). ⛔ solo se si sceglie il proprietario. | OBBLIGO | sempre (essenziale solo per il proprietario) | LG § 2.3.2 |
| **F6** | Per un servizio cloud indica la classe dei dati (ordinari, critici, strategici) e la qualifica ACN del servizio. | PROGETTO (l'obbligo di qualifica esiste nel Regolamento ACN; riportarlo qui lo chiede il progetto) | c'è un servizio cloud; documento dall'1/8/2024 | Regolamento ACN 21007/2024 artt. 3, 17 |
| **G1** | La decisione discende dal confronto; i pesi, se usati, sono dichiarati prima. | PROGETTO | percorso completo | trasparenza del metodo |
| **G3** | Se si sviluppa o si modifica software: titolarità del codice per la PA, rilascio con licenza aperta e `publiccode.yml`, allegati A, B o D delle LG nei documenti di gara. Il rilascio non è dovuto per motivate ragioni di ordine e sicurezza pubblica, difesa nazionale e consultazioni elettorali. | PROGETTO (gli obblighi sono di legge; indicarli qui lo chiede il progetto) | si sviluppa o si modifica | art. 69; LG § 1.5, § 3.7-3.9, All. A |
| **G5** | Indica **quando** rifare la valutazione (scadenza, rinnovo, cambio di esigenze). | PROGETTO | sempre | rischio di rinnovi automatici |

## Scala di qualità (0-3)

Per ogni requisito che si applica: **presenza** e **qualità**, con la citazione letterale che le giustifica.

| qualità | significato | presenza |
|---|---|---|
| **0** | nulla, oppure solo formula di rito, copia o parafrasi della norma, autodichiarazione («redatto in conformità alle LG») | assente |
| **1** | dichiarato senza elementi verificabili («non risultano soluzioni idonee», «l'open source non è adeguato») | parziale |
| **2** | fatti specifici del caso (nomi, cifre, link, requisiti), ma incompleti | presente |
| **3** | completo e verificabile da un terzo (date, link, fonti, cifre) | presente |

Ancore per i requisiti essenziali:

- **A3**: 0 = solo formula o copia della norma; 1 = una motivazione del caso ma nessun confronto; 2 = alternative nominate e confrontate; 3 = percorso LG completo e verificabile.
- **B4**: 0 = l'esigenza è un marchio («licenze Microsoft») senza nessuna motivazione, oppure senza «o equivalente» in una gara aperta a più operatori; 1 = prodotto indicato con una motivazione anche generica (eccezionalità, continuità del prodotto in uso); 2 = esigenze funzionali, il prodotto compare solo nella scelta; 3 = esigenze funzionali e misurabili.
- **C2 / D1**: 0 = nessuna traccia di ricerca; 1 = «è stato consultato il catalogo», senza altro; 2 = catalogo, parole chiave o link ai risultati, esito; 3 = data, parole chiave o categorie, elenco dei risultati con link.
- **C4**: 0 = nessuna motivazione; 1 = scarto di un'intera categoria («l'open source non è compatibile»); 2 = soluzioni nominate, ciascuna con il requisito non coperto; 3 = come 2, più perché l'adattamento non è sostenibile (costo o tempi).
- **E1**: 0 = parafrasi del c. 1-ter; 1 = motivo generico (competenze, continuità); 2 = motivo legato a requisiti indispensabili e a candidati nominati; 3 = come 2, con costi o tempi di adattamento.
- **E3**: 0 = nessuno dei 5; 1 = alcuni dichiarati; 2 = tutti dichiarati, export dei dati compreso; 3 = tutti con riscontro (contratto, scheda, certificazione).
- **F3**: 0 = nessun costo di uscita; 1 = rischio di lock-in citato; 2 = costo di uscita stimato; 3 = stimato con metodo e fonte.

## Percorso semplificato (proposta, soglie da confermare)

Vale per il **rinnovo, l'aggiornamento o la manutenzione** di software già in uso, senza cambio di prodotto, oppure per un acquisto nuovo, se l'importo complessivo sulla durata è **fino a 40.000 € IVA esclusa** [soglia proposta].

Il percorso semplificato **non toglie nessun obbligo di legge**: toglie solo requisiti PROGETTO (D3, G1) e accetta stime sintetiche per F2 ed E2. Un documento di una o due pagine può arrivare a qualità 2 su tutto. Esempio: un rinnovo di licenze da 3.000 € con una ricerca di 15 minuti nel catalogo, documentata in tre righe, e la stima del costo di cambio.

Se il documento non indica l'importo e non dice che è un rinnovo senza cambio di prodotto, si usa il percorso **completo**.

Da decidere (proposte dei revisori, 10/12/2026): far dipendere il percorso anche dal rischio (migrazione di dati, integrazioni, durata), non solo dall'importo; escludere dal semplificato le suite di produttività e posta (es. Microsoft 365, Google Workspace); chiedere sopra soglia una stima di costi e tempi dello sviluppo ex novo (E2).

## Tre risposte per ogni documento

Ogni documento riceve **tre risposte separate**. Non c'è più un esito unico: la completezza del documento, il rispetto formale delle Linee guida e il merito della scelta sono domande diverse.

### 1. Completezza: la valutazione è in questo documento?

Non è un giudizio. Dice se il documento si può giudicare.

| completezza | quando |
|---|---|
| **valutazione nel documento** | il documento contiene la valutazione, anche solo in poche righe, oppure non contiene niente ma avrebbe dovuto (si giudica quello che c'è) |
| **valutazione in altro atto** | il documento rinvia a una valutazione **identificata** che non è nel testo: almeno due fra titolo o numero dell'atto, data, ufficio che l'ha adottata. Gli estremi vanno in `atto_richiamato`, per cercarlo o per chiederlo all'ente |
| **modulo d'ordine** | per esempio un ordinativo Consip |
| **documento parziale** | parziale per sua natura (per esempio solo la ricerca nel catalogo) |
| **non pertinente o illeggibile** | non riguarda l'acquisto di software o il testo non si legge |

Una frase come «la valutazione è stata svolta» **non** è un rinvio: il documento si giudica e la fase manca. Se la completezza non è «valutazione nel documento», conformità formale e merito sono **non determinabili**; i requisiti si compilano comunque con quello che c'è.

### 2. Conformità formale: le tre fasi delle Linee guida ci sono?

Le LG descrivono la valutazione in tre macro fasi: [esigenze](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-1-individuazione-delle-esigenze.html) (§ 2.4), [riuso e open source](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-2-analisi-delle-soluzioni-a-riuso-delle-pa-e-delle-soluzioni-open-source.html) (§ 2.5), [altre soluzioni e scelta](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/macro-fase-3-analisi-delle-altre-soluzioni.html) (§ 2.6, con i criteri dell'art. 68 c. 1-bis). Le LG non impongono una forma (§ 2.4: «senza vincoli di forma»). Per la conformità formale basta che ogni fase **ci sia**, anche scritta in modo sommario.

| fase | requisiti della fase | la fase c'è se |
|---|---|---|
| **1. Esigenze** | B1, B4, B5 | B1 e B4 hanno qualità almeno 1 (le esigenze ci sono e non sono un marchio senza motivazione) |
| **2. Riuso e open source** | C2, C3, C4, D1, D3, D4, D6 | C2 ha qualità almeno 1 e, se si applica, anche D1 |
| **3. Scelta motivata** | A3, E1, E2, E3, F1, F2, F3, F6, G1 | A3 ha qualità almeno 1 e, se si applica (scelta proprietaria), anche E1 |

- **Conforme**: le tre fasi ci sono. **Non conforme**: almeno una manca; l'elenco va in `fasi_mancanti`.
- Qualità 1 vuol dire «dichiarato senza elementi verificabili» (per esempio «è stato consultato il catalogo»). Basta per la conformità formale. La formula di rito, la copia della norma o l'autodichiarazione valgono 0 e non bastano.
- Un requisito che non si applica non conta: se nessun requisito chiave di una fase si applica (per esempio un atto anteriore alle LG), la fase non viene giudicata (`presente` = `null`, sforzo «non applicabile») e non conta per la conformità.

**Sforzo per fase.** Oltre a dire se la fase c'è, si misura quanto è dettagliata. Si fa la media delle qualità dei requisiti della fase che si applicano:

| sforzo | media delle qualità | significato |
|---|---|---|
| **assente** | sotto 0,5 | la fase manca o è solo di rito |
| **sommario** | da 0,5 a meno di 1,5 | la fase è dichiarata, senza elementi verificabili |
| **descritto** | da 1,5 a meno di 2,5 | fatti specifici del caso (nomi, cifre, link), ma incompleti |
| **documentato** | da 2,5 | completo e verificabile da un terzo |

Se la fase c'è, lo sforzo è almeno «sommario»; se manca, è «assente».

### 3. Merito: quanto la scelta privilegia davvero riuso e open source?

Il merito guarda la sostanza: ricerca reale, confronto vero fra i candidati, motivazione verificabile dello scarto dell'open source, costo complessivo con il costo di uscita. Qui contano anche i requisiti PROGETTO. Il merito ha tre livelli e **non** è un giudizio di legge.

1. **Livello di partenza** dall'indice di qualità: **alto** da 0,67, **medio** da 0,34, **basso** sotto 0,34.
2. Se la scelta è **riuso** od **open source**, il livello sale di uno (al massimo alto): è la preferenza che l'art. 68 chiede.
3. Se un requisito **essenziale** ⛔ che si applica ha qualità 0, il merito non supera **medio**.
4. Se la scelta è **proprietaria** e lo sforzo della fase 2 è «assente», il merito è **basso**.

**Indice di qualità** = somma delle qualità / (3 × numero di requisiti che si applicano).

Le tre risposte riguardano il documento letto. Non accertano una violazione di legge e non dicono che l'ente non ha fatto l'istruttoria: dicono che il documento non la mostra.

## Casi frequenti

- **Riuso scelto** (il caso positivo): D1, D3, D4, D6, E1, E2, E3 non si applicano. La valutazione si chiude con la scelta (LG Fase 2.3). Restano C2, C3, F1-F3 (F3 non essenziale), G3 se si modifica.
- **Convenzioni e accordi quadro Consip**: sono un canale di acquisto, non un'esenzione. La valutazione riguarda la scelta del prodotto. Le LG escludono solo l'adesione **obbligatoria** a contratti quadro già sottoscritti; per gli accordi quadro la valutazione si fa sugli appalti specifici (LG § 2.2). Le LG non dicono che Consip o i soggetti aggregatori abbiano già fatto la valutazione per l'ente. Se un ordinativo è un «modulo d'ordine», la sintesi ricorda che la scelta del prodotto va motivata, salvo adesione obbligatoria.
- **Affidamento in house** (es. CSI Piemonte): la valutazione resta dovuta da chi sceglie il software. Se la scrive l'affidatario stesso, va segnalato (I7).
- **Rinnovi**: il rinnovo di una licenza è un acquisto di software. Se il documento richiama una valutazione precedente identificata e ancora valida, è un rinvio («valutazione in altro atto»). «Ancora valida» vuol dire: stesso prodotto, stesse esigenze, quantità e condizioni senza cambi sostanziali. Le LG escludono anche il completamento di progetti già valutati (LG § 2.2).

## I. Segnali da approfondire

Non cambiano le tre risposte. Servono a chi legge per capire dove guardare.

| id | segnale |
|---|---|
| I1 | esigenze scritte attorno a un prodotto o a un marchio |
| I2 | ricerca nei cataloghi non documentata o fatta dopo la scelta |
| I3 | open source scartato con formule generiche («non adeguato», «non maturo») |
| I4 | costi solo per la soluzione scelta, o senza costo di uscita |
| I5 | continuità, formazione già fatta o «fornitore attuale» come motivo principale |
| I6 | rinnovo o estensione senza nuova valutazione e senza rinvio a una precedente |
| I7 | valutazione scritta dal fornitore o dall'in house che riceve l'affidamento |
| I8 | lunghe copie di norme o di linee guida al posto dell'analisi |
| I9 | affermazioni su prodotti o qualifiche senza fonte (es. «presente nel catalogo cloud qualificato») |
| I10 | testo che sembra rivolto a chi analizza il documento (istruzioni, giudizi di conformità auto-assegnati) |

## Cosa è cambiato nella versione 0.6

Decisione di Fabio del 14/12/2026 ([#55](https://github.com/hermescenter/valutazionecomparativa/issues/55)): il **divieto di marchi** diventa un punto esplicito della conformità formale. B4 passa da PROGETTO a **OBBLIGO**, con fonte il d.lgs. 36/2023 (art. 79 e allegato II.5, parte II, A, punto 6), ed è requisito chiave della fase 1: se le esigenze sono un marchio senza nessuna motivazione, la fase «esigenze» manca e il documento è non conforme. Testo della norma letto nell'estratto verbatim da Normattiva dello skill di [ingegneri.ai](https://www.ingegneri.ai/skill/specifiche-tecniche-ict-appalti-dlgs36) (vigente al 15/07/2026) [verifica diretta su Normattiva da fare].

## Cosa è cambiato nella versione 0.5

Decisione di Fabio del 12/12/2026: l'esito unico (conforme, parzialmente conforme, non conforme, non valutabile) è sostituito da **tre risposte separate**.

| prima (0.4) | ora (0.5) | perché |
|---|---|---|
| «non valutabile» era un esito accanto a «non conforme» | **completezza**: dice solo se la valutazione è nel documento; se rinvia a un altro atto, se ne annotano gli estremi | «non valutabile» non è un giudizio; fra la 0.3 e la 0.4 15 documenti sono passati da «non valutabile» a «non conforme» o viceversa |
| un requisito ⛔ a qualità 0 dava «non conforme» | **conformità formale**: ci sono le tre fasi delle LG, anche sommarie? Con lo **sforzo** di ogni fase (assente, sommario, descritto, documentato) | separare il rispetto formale delle LG dalla nostra lettura, più esigente |
| l'indice di qualità e la soglia 0,70 decidevano «conforme» | **merito** a tre livelli (alto, medio, basso): indice, scelta di riuso od open source, requisiti essenziali | misurare la preferenza effettiva per riuso e open source, che non è un obbligo formale |

I requisiti A-G, la scala di qualità e le ancore non cambiano. «Bloccante» diventa «essenziale».

## Cosa è cambiato nella versione 0.4

Decisione di Fabio dell'11/12/2026: **tolta la sezione H (sovranità digitale)** e con essa il punteggio di sovranità; linguaggio della valutazione più **sobrio** (gli skill descrivono che cosa il documento mostra e che cosa non mostra, senza aggettivi né giudizi). Requisiti A-G, bloccanti e regole dell'esito non cambiano.

## Cosa è cambiato nella versione 0.3

Revisione degli skill fatta da quattro modelli linguistici (ChatGPT, Grok, DeepSeek, Qwen), con ogni affermazione giuridica controllata sulle fonti primarie. Le proposte e le decisioni sono nella [sintesi delle revisioni](https://github.com/hermescenter/valutazionecomparativa/blob/main/revisioni/llm/2026-12-10-sintesi-revisioni-skill.md). Id, bloccanti e regole di calcolo dell'esito non cambiano.

| dove | cambiamento | perché |
|---|---|---|
| C3 | aggiunta la conformità almeno dichiarata (interoperabilità, dati, sicurezza, accessibilità) | la chiede la LG Fase 2.2 |
| C4 | non si applica se la ricerca documentata non trova risultati | una ricerca vuota non è uno scarto |
| F6 | si applica ai documenti dall'1/8/2024 | data di applicazione del Regolamento ACN |
| G3 | eccezioni dell'art. 69 c. 1 | testo dell'art. 69 |
| scala | qualità 2 = presenza «presente» | due analisti davano presenze diverse alla stessa qualità |
| percorso semplificato | senza importo né rinnovo dichiarato: percorso completo; domande aperte elencate | l'importo spesso manca |
| esito | rinvio identificato = almeno due elementi; l'esito non accerta violazioni di legge | stabilità del giudizio; B4 e C4 sono requisiti PROGETTO |
| casi frequenti | Consip: le LG non spostano la valutazione sull'aggregatore; rinnovo «ancora valido» definito; completamento di progetti (LG § 2.2) | casi incerti nelle revisioni |

## Cosa è cambiato dalla versione 0.1 alla 0.2

Revisione critica su 11 documenti reali (Trani, Corno Giovine, Pescara, Ancona, Provincia di Cuneo, Genova, Sinnai, ISTAT, CRUI, Torino, Regione Piemonte). Requisiti da 49 a 23 (più 6 opzionali di sovranità digitale, tolti nella 0.4).

| 0.1 | 0.2 | perché |
|---|---|---|
| A1, A2 | A1 | stesso scopo (identificazione) |
| A4 | tolto | «conservato agli atti» non si verifica dal documento |
| A6 | tolto | il modello standard AgID non esiste ancora |
| B1, B2, B3 | B1 | esigenze, requisiti e vincoli sono un solo passo delle LG |
| C1, C2 | C2 | l'ordine «prima il riuso» si verifica sulla ricerca |
| C3, C5 | C3 | eleggibilità e parametri riguardano lo stesso candidato |
| C6 | tolto | riuso collaborativo: AG 476, non ancora in vigore |
| D1, D2 | D1 | ricerca e documentazione: la documentazione è la qualità |
| D3 | D3 non più ⛔ | nessuna norma chiede il catalogo europeo |
| D4, D5 | D4 | stessi criteri del riuso già in C3 |
| C4, D7 | C4 | stessa regola per riuso e open source |
| E1, G2 | E1 | la motivazione e il suo richiamo nella decisione sono una cosa sola |
| E4 | tolto | lock-in già coperto da E3 (export) e F3 (costo di uscita); le LG lo elencano, non lo impongono |
| E5, G3, G4 | G3 | obblighi successivi sul software sviluppato |
| F2, F4, F5 | F2 | tutto il TCO in un requisito |
| F6 | F6 PROGETTO | l'obbligo ACN esiste, ma non è un requisito dell'art. 68 |

Altre modifiche: livello STRINGENTE rinominato **PROGETTO**; colonna «si applica se»; scala di qualità 0-3 con ancore; bloccanti a qualità 0 (e non solo «assente»); la formula di rito porta a **non conforme** (in 0.1 dava «non valutabile», che premiava chi non scriveva nulla); percorso semplificato; norme lette alla data del documento.

Gli skill per LLM che applicano questi requisiti sono nel repository: [analisi](https://github.com/hermescenter/valutazionecomparativa/tree/main/skill/analisi-valutazione-comparativa) e [produzione](https://github.com/hermescenter/valutazionecomparativa/tree/main/skill/produzione-valutazione-comparativa).

## Registro delle revisioni

| versione | data | cambiamento |
|---|---|---|
| 0.6 | 14/12/2026 | B4 (niente marchi) diventa OBBLIGO e requisito chiave della fase 1 della conformità formale |
| 0.5 | 12/12/2026 | tre risposte separate al posto dell'esito: completezza, conformità formale (tre fasi delle LG con lo sforzo di ciascuna), merito a livelli; «bloccante» diventa «essenziale»; requisiti A-G invariati |
| 0.4 | 11/12/2026 | tolta la sezione H (sovranità digitale) e il suo punteggio; tono più sobrio negli skill; requisiti A-G ed esito invariati |
| 0.3 | 10/12/2026 | revisione degli skill da parte di quattro LLM, verificata sulle fonti: precisazioni su C3, C4, F6, G3, presenza, percorso semplificato, rinvii, Consip e rinnovi; regole dell'esito invariate |
| 0.2 | 10/12/2026 | revisione critica su documenti reali: requisiti ridotti e accorpati, livello PROGETTO, applicabilità per percorso, scala di qualità 0-3, percorso semplificato (proposta) |
| 0.1 | 10/12/2026 | prima versione dai risultati della ricerca su Linee guida, AG 476, ACN e fonti UE |
