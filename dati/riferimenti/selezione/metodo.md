# Metodo di selezione delle alternative open source a Microsoft 365

Bozza di lavoro per #77 (valutazione comparativa ex art. 68 CAD), riusabile in tutta l'UE. Data: **16/12/2026**. Tutti gli accessi alle fonti sono del 16/12/2026.

**Scopo.** Scegliere le alternative con criteri di selezione del software open source riconosciuti, applicati in modo uguale a tutti i candidati e scritti in un **registro**. Nessun progetto debole deve entrare solo perché una gara l'ha comprato; nessun progetto solido deve restare fuori solo perché non ha un fornitore in Italia.

**Che cosa cambia rispetto a `top5-alternative.md` e `posti-9-10.md`.** Lì i criteri C1–C8 erano voti da 0 a 3 dati a giudizio su fonti lette. Qui:
1. prima vengono i **cancelli** (sì/no), fissati prima dei punteggi;
2. la salute del progetto (rilasci, contributori, bus factor, organizzazioni, sicurezza) si **misura** dalle API pubbliche dei repository, con data e comando;
3. i voti a giudizio restano solo dove non si può misurare, con nota e fonte;
4. ogni passaggio finisce in un registro `{data, criterio, dato, esito, motivazione, autore}`.

I criteri C1–C8 non spariscono: C1 → P1, C2 → P2, C3 → G6 e P6, C4 → G1 e P7, C5 → P8, C6 → P9, C7 → G5 e P5, C8 → P10. Si aggiungono comunità (P3) e organizzazioni dietro (P4), che C1–C8 non misuravano.

File di questa cartella:
- `metodo.md` (questo file);
- `fonti-metodo.yaml` e `fonti-metodo-note.md`: le 28 fonti dei modelli lette sugli originali, con citazioni e copie in `kb/pdf/selezione/`;
- `candidati.yaml`, `dati-manuali.yaml`, `adozione.yaml` (+ `adozione-note.md`): gli ingressi;
- `misura.py`, `valuta.py`: gli strumenti;
- `misure/`, `misure.json`: le misure grezze;
- `registro.yaml`, `registro.md`: il risultato.

Autorevolezza (regola D-40, `ISTRUZIONI.md`): A atto ufficiale; B studio pubblico o universitario con metodo, articolo con revisione; C documentazione del produttore o specifica di un metodo; D stampa e marketing.

---

## 1. La regola italiana: Linee guida AgID, fase 2.2

**Fonte:** AgID, *Linee guida su acquisizione e riuso di software per le pubbliche amministrazioni*, 9/5/2019 (A), https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf — id `SEL-AGID-LG-RIUSO`.

- La fase si chiama «Fase 2.2: Valutazione soluzioni riusabili per la PA» (§ 2.5.2, pp. 15–16). La fase 2.5, «Valutazione soluzioni Open Source» (§ 2.5.5, p. 17), usa gli stessi criteri.
- Si deve «valutare la qualità della soluzione attraverso i seguenti parametri» (§ 2.5.2, p. 15). Sono sette:
  1. «grado di copertura dei requisiti, funzionali e non funzionali» → **P1**;
  2. «presenza di un manutentore del software in questione» → **G4**, **P4**;
  3. accordi di supporto con terzi → **P9**;
  4. «presenza di vincoli e dipendenze obbligatorie con altro software aperto e/o con software proprietario» → **G1**, **P7** (open core);
  5. competenze interne → fuori dalla selezione (va nel TCO e nel piano di uscita di #77);
  6. numero e tipo di PA che lo usano → **G6**, **P6**;
  7. vitalità del repository (attività del codice, storia dei rilasci, comunità, longevità, sviluppatori unici) → **G3**, **P2**, **P3**.
- La licenza si controlla prima (fase 2.4, § 2.5.4): suggerita da AgID o approvata OSI → **G1**.
- **Le Linee guida non danno pesi né soglie.** Li fissiamo noi, giustificandoli con i modelli del § 2.

**Developers Italia (C, specifica del metodo).**
- publiccode.yml v0.8.0 (`SEL-DEVITA-PUBLICCODE`), https://publiccodeyml.github.io/v0/schema.core.html: la sezione `maintenance` serve «to evaluate whether the software is actively developed or not»; `maintenance.type` vale `internal`, `contract` («a commercial contract that binds an entity to the maintenance»), `community` o `none` («not actively maintained»). È la base delle due vie del cancello **G4** (ente con contratto o comunità).
- Indice di «vitalità» del catalogo (`SEL-DEVITA-VITALITA`), https://github.com/italia/publiccode-crawler/blob/main/git/repo_activity.go: il codice dichiara di attuare la fase 2.2 («In reference to section: 2.5.2»); somma punti per autori unici, commit, tag e longevità su 60 giorni, con massimo 100. **Limite:** dalla lettura del codice, un repository fermo da 60 giorni con un solo autore e più di 2 anni prende comunque 61/100. Per questo non usiamo l'indice così com'è, ma le sue quattro componenti misurate su 12 mesi (P2, P3).

## 2. I modelli di valutazione dell'open source

| Modello | Fonte e grado | Che cosa prendiamo | Limite noto |
|---|---|---|---|
| **QSOS 2.0** (Atos Origin, 2013) | `SEL-QSOS-2.0`, C, https://github.com/nyco/qsos/tree/master/Docs/en/Method | Criteri di maturità obbligatori («The QSOS method defines and imposes the maturity criteria»); scala 0–2; **selezione stretta**: «the score of a critical criterion must be equal to 2» → idea dei **cancelli** prima dei pesi. La distribuzione «open core» con edizione libera limitata vale 0 → P7. | Voti a giudizio; Petrinja 2010 trova valutazioni divergenti su «Adoption» e «Copyright owners». |
| **OpenBRR** (2005, RFC 1) | `SEL-OPENBRR-2005`, C, copia Wayback | 12 categorie (funzionalità, usabilità, qualità, sicurezza, prestazioni, scalabilità, architettura, supporto, documentazione, adozione, comunità, professionalità); scala 1–5; «no more than seven (7) assessment categories»; filtro rapido: licenza OSI «Regardless of the target usage» → G1. Contributori unici in 6 mesi: >50 eccellente, <5 inaccettabile (p. 19) → soglie di P3. | Manuale; «failed to gain much traction» (Wasserman 2017, B). |
| **Capgemini OSMM** (2003) | `SEL-CAPGEMINI-OSMM-2003`, C | Indicatori di prodotto in 4 gruppi; età (5 punti oltre 3 anni) → P2; penetrazione di mercato → P6; supporto → P9. | Punteggio «determined by a panel of Capgemini experts». |
| **Navica OSMM** (Golden, 2005) | `SEL-NAVICA-OSMM-2005`, C | Sei elementi (software, supporto, documentazione, formazione, integrazione, servizi), pesi predefiniti con somma 10 (software 4, supporto 2) → idea dei **pesi dichiarati** e della prova con pesi diversi. | Soglie non validate. |
| **SQO-OSS** (Samoladas et al., 2008) | `SEL-ACAD-SAMOLADAS-2008`, B, DOI 10.1007/978-0-387-09684-1_19 | «takes into account only those community factors that can be measured automatically» → P2, P3 misurati, non giudicati. | Non valuta la funzionalità (soggettiva). |
| **Confronti accademici** | Petrinja, Sillitti, Succi 2010 (`SEL-ACAD-PETRINJA-2010`, B); Stol, Ali Babar 2010 (`SEL-ACAD-STOL-2010`, B); Wasserman et al. 2017, OSSpal (`SEL-ACAD-WASSERMAN-2017`, B); Lenarduzzi et al. 2019 (`SEL-ACAD-LENARDUZZI-2019`, B) | Tutti i modelli a griglia hanno domande poco chiare e voti divergenti tra valutatori; «practitioners rarely use formal selection procedures»; «a numeric score alone fails to reveal necessary details». → misure automatiche dove si può, descrittori scritti per i voti manuali, registro con le motivazioni, prova di sensibilità. | Deprez & Alexandre 2008 e Lenarduzzi et al. 2020 (rassegna sistematica) **non letti** (accesso chiuso): `verificato: false`. |
| **CHAOSS** | `SEL-CHAOSS-METRICHE`, C (specifica); Goggins et al. 2021 (`SEL-ACAD-GOGGINS-2021`, B) | Contributor Absence Factor (bus factor): «the smallest number of contributors responsible for 50% of total contributions»; Elephant Factor; Organizational Diversity; Release Frequency → G4, P3. | Le citazioni CHAOSS sono da ricontrollare parola per parola (lette con uno strumento che riassume). |
| **OpenSSF Scorecard** (API v5.7.0) | `SEL-OSSF-SCORECARD`, C; Zahan et al. 2023 (`SEL-ACAD-ZAHAN-2023-SCORECARD`, `SEL-ACAD-ZAHAN-2023-PRATICHE`, B) | Controlli 0–10 pesati per rischio; «Security-Policy», «Maintained» → G5, P5. | «Aggregate scores … tells you nothing about what individual behaviors»; i controlli spiegano solo il 9–12% delle vulnerabilità (Zahan, B). Per questo Scorecard vale al massimo 2 punti su 5 in P5. Copre solo GitHub. |
| **OpenSSF Best Practices** | `SEL-OSSF-BESTPRACTICES`, C, https://www.bestpractices.dev/en/criteria | Livello passing: «MUST publish the process for reporting vulnerabilities», risposta entro 14 giorni, nessuna vulnerabilità media o alta nota da oltre 60 giorni, «The project MUST be maintained» → G3, G5. Silver/gold: bus factor ≥2, ≥2 contributori non associati → P3. | Autodichiarato e spesso vecchio (Nextcloud server: badge passing aggiornato l'ultima volta il 13/7/2020). L'assenza del badge non prova nulla: vale al massimo 1 punto. |
| **ISO/IEC 25010:2023** | `SEL-ISO-25010-2023`, B (norma tecnica, letto solo l'abstract) | Nove caratteristiche di qualità del prodotto, utili agli «acquirers» → P1 (idoneità funzionale), P5 (sicurezza), P10 (accessibilità come parte dell'usabilità/interazione). | Elenco completo non verificato sull'originale [da verificare]. |

**Fonti pubbliche europee (A/B):**
- **ANSSI**, *Back to basics – How to select an open-source software*, V1.0, maggio 2025 (`SEL-FR-ANSSI-SELEZIONE-OSS`, A): manutentori designati, «recent versions (over the last year)», contatto di sicurezza con procedura pubblica, contratto di supporto → **G3, G4, G5**. Avverte che «it is not necessary for a project to achieve a perfect score» e che poca attività può voler dire maturità.
- **openCoDE** (ZenDiS/BMI), badge del catalogo (`SEL-DE-OPENCODE-BADGE`, B): livello 1 almeno 5 commit in 6 mesi e risposta media alle issue sotto 7 giorni; livello 2 almeno un rilascio in 6 mesi; livello 3 Contributor Absence Factor ≥2; uso da ≥1 o ≥10 organizzazioni; `SECURITY.md`. È la fonte pubblica con soglie automatiche più vicina al nostro uso: le nostre soglie (12 mesi, ≥10 contributori o ente) sono **meno severe** del livello 2 openCoDE sui rilasci, perché valutiamo suite mature con cicli di rilascio annuali.
- **SILL** francese (`SEL-FR-SILL`, A): un software entra solo se «déjà en cours d'utilisation» in una PA → modello del cancello **G6**.
- **Cyber Resilience Act**, Reg. (UE) 2024/2847 (`SEL-EU-CRA`, A): art. 3 punto 14 definisce l'«open-source software steward»; art. 24 obbliga lo steward a una politica di cybersicurezza che copra «documenting, addressing and remediating vulnerabilities»; art. 13 par. 5 chiede due diligence a chi integra componenti open source → **G5** e **P4**.
- **Interoperable Europe Act**, Reg. (UE) 2024/903, art. 4 par. 6 (`SEL-EU-IEA`, A): priorità alle soluzioni «that do not carry restrictive licensing terms, such as open source», a parità di funzionalità, costo, centralità dell'utente e cybersicurezza → G1, P7.
- **Commissione europea**, strategia open source 2020–2023 «Think Open» (`SEL-EU-OSS-STRATEGIA-2020`, A, letta solo la presentazione ufficiale).
- **OSOR**, linee guida 2021 per comunità sostenibili (`SEL-EU-OSOR-COMUNITA-2021`, B): cinque fattori (maturità del software, finanziamento sostenibile, vitalità della comunità, governance, …) → P2, P3, P4.

**Che cosa nessuna fonte dà** (lacune dichiarate):
- nessuna fonte A italiana dà pesi o soglie;
- nessuna fonte con revisione valida soglie di bus factor, rilasci o tempi di risposta;
- nessuna fonte tratta in modo specifico le **suite open core** (edizione libera + edizione a pagamento), il caso più frequente fra le alternative a Microsoft 365: lo toccano solo QSOS (distribuzione) e AgID (dipendenze proprietarie obbligatorie);
- nessuna fonte misura la solidità economica del fornitore (P4 resta un giudizio).

**Cancello proposto e non applicato (decisione di Fabio).** Le fonti AgID (§ 2.5.2, «dipendenze obbligatorie … con software proprietario») e QSOS (open core = 0) sosterrebbero un cancello in più: **G7 — nessuna funzione del nucleo dei requisiti (63 requisiti, D-42) solo nell'edizione proprietaria**. Non lo applichiamo ora perché richiede la verifica requisito per requisito sul catalogo; il suo effetto è stimato nel registro (§ 8 delle tabelle di `registro.md`). Oggi l'open core pesa solo su P7.

## 3. Cancelli di esclusione (fissati prima dei punteggi)

Un candidato entra in classifica solo se supera **tutti** i cancelli. I cancelli sono sì/no: non si compensano con un punteggio alto altrove. Le soglie sono scritte qui e in `valuta.py` (costanti in testa al file) **prima** di calcolare i punteggi del 16/12/2026.

| # | Cancello | Regola | Come si misura | Fondamento |
|---|---|---|---|---|
| G0 | **Perimetro** | Il server si può installare in proprio con codice pubblicato. Un servizio di cui è pubblico solo il client non è «software open source» ai fini dell'art. 68. | Pagine ufficiali del progetto; esistenza del repository del server. | CAD art. 68 c. 1 lett. d); Linee guida AgID § 2.3 / Allegato (cfr. § 2.1). |
| G1 | **Licenza OSI del nucleo** | Le componenti necessarie alle funzioni essenziali hanno una licenza approvata OSI. Le parti chiuse di un'edizione a pagamento non fanno cadere il cancello, ma pesano su P7. | Campo licenza delle API (GitHub `licenseInfo`, GitLab `license`), verificato a mano sul file LICENSE quando l'API dice `NOASSERTION`. | Linee guida AgID; QSOS (licenza); OpenBRR. |
| G2 | **Codice della versione corrente pubblico** | Il codice della versione oggi distribuita è pubblico (non solo un vecchio specchio). Repository tutti archiviati = cancello non superato. | API del repository: `isArchived`, data dell'ultimo commit, tag dell'ultima versione. Per i forge senza API pubblica: prova di accesso anonimo. | publiccode.yml (`softwareVersion`, `releaseDate`); OpenSSF Best Practices (repository pubblico). |
| G3 | **Rilascio recente** | Almeno **1 rilascio stabile negli ultimi 12 mesi** (dal 16/12/2025). Si contano i rilasci GitHub/GitLab non marcati come pre-release; se il progetto non usa i rilasci, i tag di versione senza `rc/beta/alpha/dev/nightly`. | API dei rilasci e dei tag. | CHAOSS «Release Frequency»; OpenSSF Scorecard (controllo «Maintained»: attività negli ultimi 90 giorni); QSOS (attività sui rilasci). |
| G4 | **Sostenibilità** | Via della comunità: almeno **10 contributori attivi** negli ultimi 12 mesi, di almeno **2 organizzazioni** con almeno il 5% dei commit. **Oppure** via dell'ente: un'azienda, fondazione o ente pubblico (non una comunità informale) con un'**offerta di supporto o manutenzione pubblicata** e almeno **3 contributori attivi**. | Commit del ramo principale negli ultimi 12 mesi (API GraphQL/REST o `git log`), esclusi i bot; organizzazione da dominio email o campo «company» del profilo; domini personali e webmail esclusi. | CHAOSS «Contributors», «Bus Factor», «Elephant Factor», «Organizational Diversity»; publiccode.yml `maintenance.type` (internal/contract/community/none); QSOS (governance). |
| G5 | **Sicurezza** | Una politica di sicurezza o un processo pubblico per segnalare le vulnerabilità: `SECURITY.md`/politica di sicurezza su GitHub, oppure `security.txt` (RFC 9116), oppure una pagina di divulgazione del produttore. | GraphQL `isSecurityPolicyEnabled`/`securityPolicyUrl`; richiesta a `/.well-known/security.txt` dei domini del produttore (contenuto controllato: campo `Contact:`); pagine del produttore. | OpenSSF Scorecard «Security-Policy»; OpenSSF Best Practices «vulnerability_report_process»; Cyber Resilience Act, art. 24 (steward). |
| G6 | **Adozione reale** | Almeno **un'organizzazione** che usa il prodotto documentata da una fonte **A o B** (atto, gara su TED, atto parlamentare, catalogo pubblico ufficiale come il SILL francese). Una scheda ACN è un'offerta qualificata e da sola **non** basta. | `adozione.yaml` (ricerca TED API, SILL, Developers Italia, catalogo ACN, atti parlamentari). | Regola D-40 del progetto; QSOS «references»; OpenBRR «adoption». |

**Insiemi integrati** (openDesk, stack tipo Schleswig-Holstein): G1–G5 valgono per la distribuzione (se esiste un repository di integrazione) **e** per ogni componente essenziale. Basta un componente essenziale che cade per far cadere l'insieme («anello più debole»). G6 vale per l'insieme.

Che cosa **non** è un cancello: il costo (va nel TCO di #77), la presenza in Italia (è il criterio P9, estensione italiana), il numero di stelle su GitHub (è popolarità, non adozione).

## 4. Criteri con punteggio e pesi

Ogni criterio ha un voto da 0 a 5. Punteggio totale = Σ (peso × voto / 5), da 0 a 100. I pesi sommano a 100.

| # | Criterio | Peso | Regola del voto (0–5) | Dati |
|---|---|---|---|---|
| P1 | **Copertura funzionale** di una suite di produttività e collaborazione | 20 | Somma di 5 blocchi (posta e agenda lato server; chat e video; ufficio; file; identità). Per blocco: 1 nel prodotto; 0,75 componente libero di terzi distribuito e supportato insieme; 0,5 solo integrazione esterna o funzione parziale; 0,25 solo nell'edizione a pagamento; 0 assente. | Documentazione (C), schede `dati/riferimenti/m365/soluzioni/`, `dati-manuali.yaml`. |
| P2 | **Maturità e cadenza dei rilasci** | 10 | Età (≥10 anni 2; ≥5 1,5; ≥2 1; meno 0,5) + rilasci stabili in 12 mesi (≥6 2; 3–5 1,5; 1–2 1; 0 0) + ultimo rilascio (≤90 giorni 1; ≤180 0,5). | API dei rilasci e dei tag; data del primo commit o tag. |
| P3 | **Salute della comunità e bus factor** | 15 | Contributori attivi 12 mesi (≥200 2; ≥50 1,5; ≥20 1; ≥10 0,5) + bus factor (≥10 1,5; ≥5 1; ≥3 0,5; 2 0,25) + diversità delle organizzazioni (elephant factor ≥2 e ≥2 org al 5%: 1,5; ≥2 org al 5%: 1; ≥5 org note: 0,5). Se più di metà dei commit è di organizzazione ignota la diversità vale al massimo 0,75. | Commit (API), CHAOSS. |
| P4 | **Organizzazioni dietro e loro solidità** | 10 | 5 ente pubblico o fondazione con più aziende; 4 azienda affermata (≥10 anni) con rete di partner, o fondazione; 3 azienda affermata unica; 2 azienda piccola, giovane o con proprietà/strategia incerta; 1 molto piccola o comunità informale; 0 nessuno. | Pagine istituzionali e registri (C); atti (A) dove ci sono. |
| P5 | **Sicurezza** | 10 | OpenSSF Scorecard (punteggio/10 × 2, massimo 2; se non disponibile, valore neutro 1 dichiarato) + politica di sicurezza (1) + avvisi pubblicati negli ultimi 24 mesi o pagina degli avvisi (1) + OpenSSF Best Practices (passing 0,5; silver/gold 1). | API Scorecard, API GitHub security-advisories, bestpractices.dev, pagine del produttore. |
| P6 | **Adozione su scala** (solo fonti A/B) | 10 | ≥10.000 utenti in una fonte A/B: 5; ≥1.000: 4; fonte A/B senza numeri: 3 (+0,5 se ≥2 enti); solo C/D: 1; nessuna: 0. | `adozione.yaml`. |
| P7 | **Licenza e apertura** | 10 | 5 tutto OSI, nessuna parte chiusa; 4 OSI con piccoli componenti chiusi (marchio, strumenti) nelle edizioni a pagamento; 3 OSI con termini aggiuntivi o funzioni non essenziali solo a pagamento; 2 open core con funzioni essenziali chiuse; 1 codice corrente non pubblico; 0 non OSI. | Licenze, tabelle delle edizioni (C). |
| P8 | **Governance UE / sovranità** | 5 | 5 ente pubblico o fondazione UE; 4 azienda UE indipendente; 3 azienda UE controllata da fuori UE, oppure Svizzera/Regno Unito; 2 comunità internazionale o sede incerta; 1 fuori Europa con partner UE; 0 fuori Europa. | Sede legale e proprietà (C; registri). |
| P9 | **Supporto e ospitalità** (UE; estensione Italia) | 5 | 5 ≥3 servizi qualificati ACN in Italia e fornitori UE; 4 1–2 servizi ACN o un componente con ACN; 3 più fornitori UE, nessun ACN; 2 solo il produttore; 1 nessuna offerta commerciale; 0 nessuno. | Catalogo ACN (A, `acn_schede.csv` del 16/12/2026), pagine dei partner (C). |
| P10 | **Accessibilità e documentazione** | 5 | Accessibilità fino a 2,5 (dichiarazione o rapporto di conformità 2–2,5; obiettivo dichiarato 1–1,5; niente 0) + documentazione fino a 2,5 (manuali d'uso e di esercizio aggiornati). | Pagine del produttore (C). |

**Perché questi pesi.** La copertura pesa di più perché l'oggetto della scelta è un sostituto di Microsoft 365 nel suo insieme. Comunità (15) più organizzazioni (10) valgono insieme 25: sono la sostenibilità, il tema che i modelli QSOS, OpenBRR e CHAOSS mettono al centro. Sicurezza, adozione e licenza valgono 10 ciascuna. Sovranità, supporto e accessibilità 5 ciascuna: contano, ma sono in parte già coperti dai cancelli e dal TCO. La prova di sensibilità (§ 6) mostra quanto la classifica dipende da questa scelta.

## 5. Misure riproducibili

Tutte le misure si rifanno con due comandi (dalla radice del repository):

```bash
python3 dati/riferimenti/selezione/misura.py     # rete: API pubbliche, cache del giorno in misure/
python3 dati/riferimenti/selezione/valuta.py     # nessuna rete: cancelli, punteggi, sensibilità, registro
```

- `candidati.yaml`: per ogni candidato i repository del **nucleo** (al massimo 4).
- `dati-manuali.yaml`: voti che richiedono lettura umana (copertura, licenza, ente, sede, supporto, accessibilità), ognuno con nota e fonte.
- `adozione.yaml`: prove di adozione con autorevolezza A–D, citazione e copia locale.
- `misure/*.json`: misura grezza di ogni repository, con l'elenco delle API chiamate (campo `api`) e la data.
- Finestra: 12 mesi fino al giorno della misura (16/12/2025 – 16/12/2026). Variabile `DATA_MISURA` per rifare la misura a una data fissa.

| Dato | Fonte | Comando o API |
|---|---|---|
| Commit, autori, organizzazioni | GitHub GraphQL `history(since:)`; GitLab `GET /projects/:id/repository/commits?since=`; per Kolab (Phabricator senza API anonima) `git clone --bare --filter=blob:none` e `git log --since` | `misura.py` |
| Rilasci e tag | GitHub GraphQL `releases`, `refs(refPrefix:"refs/tags/")`; GitLab `/releases`, `/repository/tags` | `misura.py` |
| Politica di sicurezza | GraphQL `isSecurityPolicyEnabled`, `securityPolicyUrl`; `/.well-known/security.txt` | `misura.py`, controllo a mano registrato in `dati-manuali.yaml` |
| Avvisi di sicurezza | `GET /repos/{o}/{r}/security-advisories?state=published` | `misura.py` |
| OpenSSF Scorecard | `GET https://api.scorecard.dev/projects/github.com/{o}/{r}` | `misura.py` |
| OpenSSF Best Practices | `GET https://www.bestpractices.dev/en/projects.json?url={repo}` | `misura.py` |
| Issue aperte e chiuse in 12 mesi | `GET /search/issues?q=repo:{o}/{r} is:issue created:>=…` | `misura.py` |
| Adozione | TED API v3 `POST https://api.ted.europa.eu/v3/notices/search`; SILL (data.gouv.fr); Developers Italia `api.developers.italia.it/v1/software`; catalogo ACN | `adozione.yaml`, `adozione-note.md` |

**Regole di attribuzione** (CHAOSS):
- Bot esclusi per nome, email o login (`[bot]`, dependabot, renovate, weblate, transifex, github-actions, CI…).
- Persona = login GitHub, altrimenti email.
- Organizzazione = dominio registrabile dell'email (es. `nextcloud.com` → nextcloud), altrimenti campo «company» del profilo GitHub; webmail, domini `noreply` e **domini personali** (uguali al login o che contengono il cognome) non contano. Alias per gruppi noti (es. `documentfoundation.org` e `libreoffice.org` → TDF; `jitsi.org` → 8x8).
- Bus factor = numero minimo di persone che fanno il 50% dei commit; elephant factor = numero minimo di organizzazioni che fanno il 50% dei commit **con organizzazione nota**; si riporta sempre la quota di commit con organizzazione ignota.

**Etichetta verso le API pubbliche:** user agent `valutazionecomparativa-research/1.0`; GitHub con il token dell'utente di `gh` e rispetto delle intestazioni di limite; API di ricerca a una richiesta ogni 2,5 s; bestpractices.dev una richiesta ogni 5 s; gitlab.opencode.de una richiesta ogni 5 s; cache giornaliera per non ripetere le chiamate.

## 6. Procedura e prova di sensibilità

1. Lista lunga (almeno 25 candidati), scritta prima delle misure.
2. Misure automatiche (`misura.py`) e dati manuali con fonte.
3. Cancelli G0–G6: chi non passa esce, con il motivo nel registro.
4. Punteggi P1–P10 per chi passa; classifica separata per **suite e insiemi integrati** e per **componenti da combinare**.
5. Prova di sensibilità: pesi tutti uguali; poi ogni peso +20% e −20%, uno alla volta (pesi rinormalizzati a 100). Per ogni candidato si riportano il posto minimo e massimo; per ogni scenario chi entra ed esce dalle prime 12.
6. Registro: per ogni candidato e per ogni cancello e criterio una voce `{data, criterio, dato, esito, motivazione, autore}`.
7. Revisione umana: i voti manuali (P1, P4, P7–P10) e le prove di adozione li rivede Fabio; le misure automatiche si rifanno.

**Limiti noti del metodo** (dichiarati, non nascosti):
- Le misure di comunità vedono solo i commit pubblici del ramo principale. Chi sviluppa in un repository interno e pubblica uno specchio (OX, Univention, LibreOffice su GitHub) appare con meno autori e meno organizzazioni del reale, o con tutto il lavoro attribuito a una sola azienda.
- L'organizzazione si ricava da email e profili: molti contributori usano indirizzi personali o `noreply`. La quota di commit con organizzazione ignota è sempre riportata.
- Scorecard esiste solo per GitHub: per i progetti su GitLab o Phabricator si usa un valore neutro dichiarato.
- Il numero di stelle e di fork **non** entra nei punteggi: misura la popolarità tra sviluppatori, non l'adozione negli enti.
- I voti manuali sono giudizi motivati su fonti C (documentazione dei produttori): la classifica è robusta solo dove la prova di sensibilità lo mostra.
