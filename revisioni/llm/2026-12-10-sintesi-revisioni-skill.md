# Sintesi delle revisioni degli skill da parte di quattro LLM (10/12/2026)

## Che cosa abbiamo chiesto

Il 10/12/2026 abbiamo chiesto a quattro modelli linguistici una revisione critica dei due skill del progetto, nella versione 0.2:

- lo skill di **analisi** (con `schema.json` e i requisiti): errori giuridici, rischi di giudizio instabile, rischi tecnici per un LLM, cosa togliere, 5 modifiche;
- lo skill di **produzione**: se porta a un documento onesto e breve, se lascia aperta una scelta proprietaria motivata, errori giuridici, cosa togliere, 5 modifiche. Casi d'esempio: un comune di 5.000 abitanti che rinnova il gestionale di contabilità, un ministero che sceglie fra Microsoft 365 e una suite open source.

Modelli: **ChatGPT**, **Grok**, **DeepSeek**, **Qwen** (interfacce web). Gemini, Mistral e GLM non erano raggiungibili quel giorno. Le domande e le risposte complete sono in [`2026-12-10-revisione-skill-analisi/`](2026-12-10-revisione-skill-analisi/) e [`2026-12-10-revisione-skill-produzione/`](2026-12-10-revisione-skill-produzione/).

Le risposte dei modelli sono **opinioni di livello D**, non fonti. Ogni affermazione giuridica è stata controllata sul testo delle [Linee guida AgID](https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/index.html) («LG»), sull'[art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68) e sull'[art. 69](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art69) del CAD (Normattiva) e sulla nostra [ricerca sulle Linee guida](../../docs/ricerca/linee-guida-e-modelli.md). Il risultato è la versione **0.3** dei requisiti e degli skill.

## Proposte e decisioni

Legenda: CG = ChatGPT, GR = Grok, DS = DeepSeek, QW = Qwen. «an» = revisione dello skill di analisi, «pr» = di produzione.

### Accettate

| proposta | proposta da | decisione | motivo |
|---|---|---|---|
| La presenza deve dipendere dalla qualità in modo univoco (2 → «presente») | CG an, QW an | accettata | due analisti davano presenze diverse alla stessa qualità; il programma di controllo accetta già questa regola |
| Citazione: solo un pezzo esatto del testo; se non si riesce a copiarlo, citazione vuota e qualità 0 | DS an, QW an, GR an, CG an | accettata | rafforza la regola esistente; il programma verifica le citazioni sul testo |
| Requisito non applicabile: citazione vuota | CG an, GR an | accettata | completa la regola, costa una parola |
| Prompt injection: anche allegati e metadati; una frase normale sulla conformità non è un'istruzione | CG an | accettata | riduce i falsi negativi e i falsi positivi |
| Se il documento non indica l'importo né un rinnovo senza cambio di prodotto, percorso completo | DS an, QW an | accettata | l'importo spesso manca; la regola rende il giudizio stabile |
| Rinvio «identificato» = almeno due fra titolo o numero, data, ufficio | DS an | accettata | rende ripetibile la distinzione fra rinvio e formula di rito |
| Rinnovi: definire «valutazione ancora valida»; ricordare il completamento di progetti già valutati | CG an, DS an, CG pr | accettata in forma breve | il completamento è escluso da LG § 2.2 (verificato); la tassonomia in sei tipi di rinnovo è stata scartata perché troppo lunga |
| L'esito «non conforme» non è un accertamento di violazione di legge, soprattutto se dipende da B4 o C4 (requisiti PROGETTO) | CG an | accettata come testo; il nuovo campo di schema è rinviato | coerenza con la premessa del progetto; le regole di calcolo non cambiano |
| Ordinativo Consip «non valutabile»: la sintesi ricorda che la scelta del prodotto va motivata, salvo adesione obbligatoria | DS an, GR pr | accettata | LG § 2.2 esclude solo l'adesione obbligatoria a contratti quadro già sottoscritti (verificato) |
| «Un ⛔ in dubbio fra 0 e 1» non è operativo: sostituire con «citazione di un ⛔ ambigua o incompleta» | DS an | accettata | criterio osservabile |
| Confidenza definita dalle prove, non dalla sicurezza del modello | CG an | accettata | una riga |
| Togliere regole ripetute («agli atti», «lunghezza non è qualità») | DS an, GR an | accettata | accorpate in una regola; lo skill si accorcia |
| F6: non si applica ai documenti anteriori al Regolamento ACN | DS an | accettata | applicazione dall'1/8/2024; rende esplicita la regola sulla data |
| C3: aggiungere la conformità almeno dichiarata (interoperabilità, dati, sicurezza, accessibilità) | DS an (sull'accessibilità) | accettata in C3, non in F1 | la chiede la LG Fase 2.2; l'art. 68 c. 1-bis non elenca l'accessibilità fra i criteri |
| G3: eccezioni al rilascio (ordine e sicurezza pubblica, difesa, consultazioni elettorali) | CG an | accettata | testo dell'art. 69 c. 1 (verificato) |
| Ricerca senza risultati: come documentarla; non inventare candidati da scartare; C4 non si applica | DS pr, QW pr | accettata | una ricerca vuota e documentata è un esito valido (conta in C2 e D1) |
| Non costruire a posteriori la motivazione di una scelta già fatta; se i fatti mancano, dire che la valutazione è incompleta | CG pr | accettata | protegge l'onestà dell'esito |
| Tipo di ogni cifra: preventivo, listino, stima dell'ufficio | CG pr, DS pr | accettata | un listino non è un prezzo per la PA |
| Un risultato trovato non è un candidato verificato | CG pr | accettata | evita conclusioni dalla sola ricerca |
| Intervista più corta, in un solo messaggio; canale di acquisto; installazione propria o cloud scelta con il TCO | CG pr, GR pr, DS pr, QW pr | accettata | punti 4 e 5 uniti; LG § 2.8 chiede di decidere con il TCO (già in F2) |
| Omettere le sezioni che non aggiungono fatti | GR pr, CG pr, DS pr | accettata | contro il testo di rito |
| Lo skill di analisi come controllo, non come certificazione | CG pr | accettata | il documento resta dell'ufficio |

### Respinte

| proposta | proposta da | decisione | motivo |
|---|---|---|---|
| E3: l'esportazione «gratuita, completa, in formato aperto» non è nelle LG | QW an | respinta | **errata**: la LG Fase 3.1 chiede di «esportare gratuitamente, in ogni momento, l'intera base di dati […] in formato standard, aperto e documentato» |
| D4: «licenza approvata OSI» è troppo restrittivo | CG an | respinta | **errata**: LG § 2.3.1 definisce open source «tutto il software distribuito sotto una licenza certificata da OSI» |
| E2 (make or buy) non è un «deve» delle LG | DS an | respinta | **errata**: LG § 2.6 «DEVE esaminare contestualmente» proprietario e sviluppo ex novo |
| C2/D1: Developers Italia non è un obbligo | GR an, CG an | respinta | **errata**: LG Fase 2.4 «deve almeno essere effettuata con gli strumenti messi a disposizione su Developers Italia» |
| Consip: il rinvio alla valutazione del soggetto aggregatore vale qualità 2 (LG § 2.2) | QW an | respinta | **errata**: LG § 2.2 non parla di Consip né di valutazioni fatte dall'aggregatore |
| Adesione obbligatoria a Consip: la valutazione si sposta sull'appalto specifico | DS pr | respinta | **errata**: per LG § 2.2 si sposta sugli appalti specifici negli accordi quadro; l'adesione obbligatoria è esclusa |
| Categoria «cloud» autonoma in `categoria_scelta` | CG an | respinta | LG § 2.3.1: il cloud è una modalità di erogazione, non una categoria |
| Riferimento al RUP richiesto dall'art. 68 c. 1-ter | QW an | respinta | il comma non lo dice; A1 chiede già chi redige e chi approva |
| F3 non bloccante per piccoli importi, per la giurisprudenza | QW an | respinta | nessuna sentenza citata [da verificare]; F3 è già bloccante solo per il proprietario |
| F3 OBBLIGO solo per il proprietario, PROGETTO negli altri casi | GR an | respinta | LG § 2.3.2 mette il costo di migrazione nel TCO di ogni soluzione |
| Soglia di «conforme» a 0,65 invece di 0,70 | GR an | respinta | nessun dato; si decide dopo il set di prova (#25) |
| Togliere il campo `presenza`; far restituire somma e conteggio invece dell'indice | QW an | respinta | lo schema non deve perdere campi; l'indice lo ricalcola già `strumenti/analisi_llm.py` |
| `minItems`/`maxItems` 29, `uniqueItems` nello schema | CG an, GR an | respinta | il programma controlla già id mancanti e ripetuti; lo schema resta com'è |
| `miglioramenti` come oggetti (id + frase) | GR an | respinta | cambierebbe il tipo di un campo; lo skill chiede già l'id in ogni voce |
| Pagina e paragrafo per ogni citazione | CG an | respinta | nuovo campo; la citazione esatta basta per ritrovarla |
| Ancora di C2/D1 più bassa (qualità 2 con solo catalogo ed esito) | DS an | respinta | «consultato il catalogo, nessun risultato» resta qualità 1; tre righe con parole chiave bastano per il 2 |
| Accessibilità fra i criteri di F1 | DS an | respinta | non è fra i criteri dell'art. 68 c. 1-bis; messa in C3 |
| Vietare allo skill di produzione di fare ricerche | GR pr | respinta | una ricerca reale con data e link è verificabile; il divieto vale per le ricerche inventate |
| Non generare la bozza se un ⛔ ha qualità 0 | QW pr | respinta | la bozza con «Bozza non pronta» e segnaposto aiuta l'ufficio a completarla |
| Limiti di pagine (2 o 6) | GR pr, DS pr | respinta | «breve» basta; ChatGPT chiedeva anzi di toglierli |
| Togliere l'elenco dei segnaposto dal controllo finale | DS pr | respinta | è il controllo più utile per l'ufficio |
| Ripetere in G3 il rilascio delle modifiche a software in riuso | DS pr | respinta | già coperto: G3 si applica se si sviluppa o si modifica (LG § 3.9.2) |
| Tassonomia dettagliata di rinnovi, in house e convenzioni | CG an, CG pr | respinta | troppo lunga; resa con due frasi in «Casi frequenti» |
| Esempio con un candidato valido; sezione decisione più lunga | CG pr | respinta | allunga lo skill; A1 copre chi decide |
| Ruolo del RTD presentato come requisito | CG pr | respinta | A1 è un requisito PROGETTO e lo dice |
| Linee guida AgID 2013 sugli incrementi marginali di licenze | CG an | respinta | la circolare 63/2013 è sostituita dalle LG 2019 |

### Rinviate (decide il responsabile del progetto)

| proposta | proposta da | decisione | motivo |
|---|---|---|---|
| Percorso semplificato deciso anche da rischio e complessità, non solo dall'importo | CG an, CG pr | rinviata | le soglie sono una proposta in attesa di decisione; annotata in `requisiti.md` |
| Escludere dal semplificato le suite di produttività e posta (Microsoft 365, Google Workspace) | DS pr | rinviata | come sopra; annotata |
| E2 sopra soglia: stima di costi e tempi dello sviluppo ex novo | DS pr, QW pr | rinviata | dipende dalla soglia; annotata |
| Due esiti separati: normativo e documentale (nuovo campo nello schema) | CG an | rinviata | tocca schema e cruscotto; per ora una frase nell'esito |
| Togliere «Cosa è cambiato» e il registro dalle copie per gli skill | QW an, QW pr, GR an, DS an | rinviata | richiede di cambiare `strumenti/aggiorna_skill.py` |
| Prova cieca su 15-20 documenti con due modelli, misurando l'accordo | CG an | rinviata | si fa sul set di prova (#25) |
| Revisione umana con soglia 0,60-0,80 da tarare | DS an | rinviata | si tara sul set di prova (#25) |

## Quanto sono affidabili i modelli

Le revisioni hanno trovato problemi veri di stabilità e di formato. Le più utili sono state quelle di ChatGPT e DeepSeek. Sul diritto, però, i modelli sbagliano spesso. Su circa 25 affermazioni giuridiche precise, almeno 7 erano sbagliate:

- Qwen ha scritto che la LG Fase 3.1 chiede solo una generica «esportazione dei dati»: il testo chiede l'esportazione gratuita, completa, in formato aperto. Ha anche attribuito a LG § 2.2 una regola su Consip che non c'è, e ha richiamato una giurisprudenza senza citarla.
- DeepSeek ha scritto che lo sviluppo ex novo non è un «deve» delle LG: lo è (§ 2.6). Ha anche scambiato l'adesione obbligatoria con gli accordi quadro.
- ChatGPT e Grok hanno negato l'obbligo di cercare su Developers Italia, che invece è scritto nella LG Fase 2.4. ChatGPT ha anche criticato il riferimento all'OSI, che è proprio la definizione delle LG.

Tutti i modelli hanno dato per certi riferimenti di paragrafo plausibili ma non controllati. Quindi: ogni proposta di un modello si legge come un'ipotesi e si verifica sulla fonte primaria prima di usarla.
