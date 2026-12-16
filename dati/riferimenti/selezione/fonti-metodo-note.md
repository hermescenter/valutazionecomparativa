# Metodo di selezione dell'open source: note sulle fonti (16/12/2026)

Dati e citazioni in `fonti-metodo.yaml` (28 fonti: 6 A, 13 B, 9 C). Copie locali e sha256 in `lavoro/riferimenti/kb/pdf/selezione/`.

## 1. Che cosa dice la regola italiana

Le Linee guida AgID del 9/5/2019 (SEL-AGID-LG-RIUSO) **non hanno** una «fase 2.2 parametri di qualità» con quel nome. La fase si chiama «Fase 2.2: Valutazione soluzioni riusabili per la PA» (§ 2.5.2, pp. 15-16). La «Fase 2.5: Valutazione soluzioni Open Source» (§ 2.5.5, p. 17) dice di usare **gli stessi criteri** della fase 2.2 («un doppione della fase 2.2»).

I parametri di qualità sono 7, **senza pesi né soglie**: copertura dei requisiti, manutentore, accordi di supporto con terzi, dipendenze obbligatorie (anche proprietarie), competenze interne, numero e tipo di PA che lo usano, vitalità del repository (code activity, release history, user community, longevity, sviluppatori unici). Prima, nella fase 2.4 (§ 2.5.4), si controlla la licenza: deve essere suggerita da AgID o certificata OSI.

Pesi e soglie li deve quindi fissare chi valuta. Le altre fonti servono a giustificarli.

## 2. Tabella di confronto (framework × dimensione)

Legenda: ● criterio esplicito con misura o soglia; ○ criterio solo qualitativo; – assente.

| Fonte (id) | Grado | Maturità | Attività / rilasci | Comunità / bus factor | Organizzazione dietro | Sicurezza | Adozione | Licenza | Documentazione | Supporto / servizi | Governance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SEL-AGID-LG-RIUSO | A | ○ (longevity) | ○ | ○ (sviluppatori unici, user community) | ○ (manutentore) | ○ (misure minime, solo dichiarate) | ○ (n. e tipo di PA) | ● (AgID o OSI) | – | ○ (accordi con terzi) | – |
| SEL-DEVITA-PUBLICCODE | C | ● (developmentStatus) | ○ (softwareVersion, releaseDate) | – | ● (maintenance.type, contractors, until) | – | ○ (usedBy, deprecato) | ● (legal/license) | ○ (documentation URL) | ● (contract/contractors) | – |
| SEL-DEVITA-VITALITA | C | ● (longevity) | ● (commit/giorno, tag/giorno) | ● (autori unici) | – | – | – | – | – | – | – |
| SEL-QSOS-2.0 | C | ● (Age >3 anni = 2) | ● (bug, feature, release) | ● (core team, community) | ● (tipo di comunità, project management) | – | ● (Popularity) | ● (tipo; distribuzione open core = 0) | ● | ● (Services) | ● (copyright, roadmap) |
| SEL-OPENBRR-2005 | C | ○ | ● (rilasci in 12 mesi) | ● (contributori unici in 6 mesi) | ● (Project Driver) | ● (vulnerabilità aperte) | ● | ● (OSI, filtro) | ● | ● | ● (Professionalism) |
| SEL-CAPGEMINI-OSMM-2003 | C | ● (Age 1/3/5) | – | ● (Developer community, Human hierarchies) | ○ | ○ (applicativo) | ● (Market penetration) | ● | ○ (Ease of deployment) | ● (Support, SLA) | ○ |
| SEL-NAVICA-OSMM-2005 | C | ● (totale 0-100) | – | – | – | – | – | – | ● (peso 1) | ● (supporto 2, formazione 1, servizi 1) | – |
| SEL-ACAD-SAMOLADAS-2008 (SQO-OSS) | B | ○ | ● (bug in 6 mesi) | ● (ingresso, turnover, crescita sviluppatori) | – | ● (statico) | – | – | ● | – | – |
| SEL-ACAD-WASSERMAN-2017 (OSSpal) | B | ○ | ● (commit >1000) | ● (contributori, fork >100, iscritti >50) | – | ○ | ○ (recensioni) | – | ○ | ○ | ○ |
| SEL-CHAOSS-METRICHE | C | – | ● (Release Frequency, Change Requests) | ● (Contributor Absence Factor, Contributors) | ● (Elephant Factor, Organizational Diversity) | ● (Libyears, modello Compliance+Security) | – | ● (OSI Approved Licenses) | – | – | ○ |
| SEL-OSSF-SCORECARD | C | – | ● (Maintained: 1 commit/settimana in 90 gg) | ● (Contributors: ≥3 aziende) | – | ● (18 controlli) | – | ○ (License) | – | – | ○ (Branch-Protection, Code-Review) |
| SEL-OSSF-BESTPRACTICES | C | – | ● (maintained, release notes) | ● (bus factor ≥2; 2 non associati) | – | ● (14 gg risposta, 60 gg correzione) | – | ● (FLOSS) | ● | – | ● (governance documentata) |
| SEL-FR-ANSSI-SELEZIONE-OSS | A | ○ (data di creazione, maturità dichiarata) | ● (versioni nell'ultimo anno) | ○ (numero ed esperienza dei contributori) | ● (manutentori designati) | ● (contatto, procedura, tempi, SBOM, build riproducibili) | ○ (ecosistema, SILL) | – | ● | ● (contratto di supporto) | – |
| SEL-FR-SILL | A | – | – | – | ● (referente pubblico) | – | ● (già in uso in una PA) | ○ ([da verificare]) | – | ○ (prestatori elencati) | – |
| SEL-DE-OPENCODE-BADGE | B | – | ● (5 commit/6 mesi; 1 rilascio/6 mesi) | ● (CAF ≥2) | – | ● (SECURITY.md, 75% review, 80% tag firmati, CVE ≥7 in 1 giorno) | ● (≥1 / ≥10 organizzazioni) | ● (lista ZenDiS) | ○ (changelog) | – | – |
| SEL-EU-CRA | A | – | – | – | ● (steward o fabbricante) | ● (politica vulnerabilità; supporto ≥5 anni) | – | – | – | ● (periodo di supporto) | – |
| SEL-EU-OSOR-COMUNITA-2021 | B | ○ (software maturity) | ○ (vibrancy) | ○ | – | – | ○ (incentivi) | ○ | – | – | ○ (governance) |
| SEL-ISO-25010-2023 | B | – | – | – | – | ○ (caratteristica Security) | – | – | – | – | – |

## 3. Cancelli di esclusione sostenuti dalle fonti

Un candidato che non passa uno di questi cancelli esce prima del punteggio. La selezione «stretta» di QSOS (SEL-QSOS-2.0, Step 4) e il filtro rapido di OpenBRR (SEL-OPENBRR-2005, App. 1 § I) legittimano proprio questo schema: prima i cancelli, poi i pesi.

1. **Licenza.** Licenza suggerita da AgID o approvata OSI (SEL-AGID-LG-RIUSO § 2.5.4; SEL-OPENBRR-2005 p. 12; SEL-OSSF-BESTPRACTICES `floss_license`; SEL-DE-OPENCODE-BADGE). Vale per **tutti i componenti necessari al nucleo** dei requisiti.
2. **Niente componenti proprietari obbligatori per il nucleo.** AgID lo chiede come parametro («vincoli e dipendenze obbligatorie … con software proprietario») e ammette come esito finale i «vincoli ostativi» (§ 2.5.2). QSOS dà 0 alla distribuzione «open core» con versione libera limitata (Governance/Distribution mode). Proposta: cancello se una funzione del nucleo richiede l'edizione proprietaria.
3. **Manutenzione esistente.** Escludere `maintenance.type: none` o `developmentStatus: obsolete` (SEL-DEVITA-PUBLICCODE); OpenSSF Best Practices: «The project MUST be maintained.»; ANSSI: manutentori designati (SEL-FR-ANSSI-SELEZIONE-OSS); AgID: «presenza di un manutentore».
4. **Almeno un rilascio nell'ultimo anno.** ANSSI: «recent versions (over the last year)». Più severo: openCoDE livello 2, almeno 1 rilascio o tag in 6 mesi (SEL-DE-OPENCODE-BADGE).
5. **Processo pubblico di segnalazione delle vulnerabilità e contatto di sicurezza.** OpenSSF Best Practices passing (`vulnerability_report_process`); ANSSI (MCS); Scorecard Security-Policy; openCoDE Sicherheit L1 (SECURITY.md); CRA art. 24 per gli steward.
6. **Nessuna vulnerabilità nota di gravità media o alta non corretta da oltre 60 giorni** (SEL-OSSF-BESTPRACTICES `vulnerabilities_fixed_60_days`).
7. **Pronto per la produzione.** `developmentStatus: stable` (SEL-DEVITA-PUBLICCODE); ANSSI considera la maturità dichiarata (es. beta).
8. **Copertura della «maggior parte» dei requisiti nucleo** (SEL-AGID-LG-RIUSO §§ 2.5.2 e 2.5.4); QSOS strict: eliminare chi non ha le funzioni richieste.

Restano **criteri di punteggio** (non cancelli): bus factor, diversità delle organizzazioni, adozione, supporto, documentazione, punteggio Scorecard.

## 4. Soglie che le fonti danno davvero

| Misura | Soglia | Fonte |
|---|---|---|
| Prima risposta a una segnalazione di vulnerabilità | ≤ 14 giorni (ultimi 6 mesi) | SEL-OSSF-BESTPRACTICES passing |
| Vulnerabilità medie/alte note e non corrette | nessuna oltre 60 giorni | SEL-OSSF-BESTPRACTICES passing |
| Bus factor | ≥ 2 (silver SHOULD, gold MUST) | SEL-OSSF-BESTPRACTICES |
| Contributori significativi non associati | ≥ 2 | SEL-OSSF-BESTPRACTICES gold |
| Continuità se manca una persona | ripresa entro 1 settimana | SEL-OSSF-BESTPRACTICES silver |
| Modifiche revisionate da altri | ≥ 50% (gold); ≥ 75% merge request (openCoDE L2) | SEL-OSSF-BESTPRACTICES; SEL-DE-OPENCODE-BADGE |
| Commit | ≥ 5 in 6 mesi (L1) | SEL-DE-OPENCODE-BADGE |
| Risposta media alle issue | < 7 giorni (issue degli ultimi 3 mesi) | SEL-DE-OPENCODE-BADGE |
| Rilasci | ≥ 1 in 6 mesi (openCoDE L2); versioni nell'ultimo anno (ANSSI) | SEL-DE-OPENCODE-BADGE; SEL-FR-ANSSI-SELEZIONE-OSS |
| Contributor Absence Factor | ≥ 2 su 6 mesi (L3) | SEL-DE-OPENCODE-BADGE; definizione in SEL-CHAOSS-METRICHE (calcolo al 50%) |
| Organizzazioni che lo usano | ≥ 1 (L2), ≥ 10 (L3) | SEL-DE-OPENCODE-BADGE; SILL: già in uso in una PA (SEL-FR-SILL) |
| CVE alte (CVSS ≥ 7) nelle dipendenze | nessuna nei rilasci; trattate entro 1 giorno (L3) | SEL-DE-OPENCODE-BADGE |
| Tag firmati | ≥ 80% (L2) | SEL-DE-OPENCODE-BADGE |
| Scorecard Maintained = 10 | ≥ 1 commit a settimana negli ultimi 90 giorni | SEL-OSSF-SCORECARD |
| Scorecard Contributors = 10 | ≥ 3 aziende negli ultimi 30 commit | SEL-OSSF-SCORECARD |
| Scorecard aggregato | **nessuna soglia ufficiale**; pesi Critical 10, High 7.5, Medium 5, Low 2.5 | SEL-OSSF-SCORECARD |
| Vitalità Developers Italia | 0-100, **nessuna soglia ufficiale** | SEL-DEVITA-VITALITA |
| Manutenzione comunitaria dichiarata | data `until` non oltre 2 anni nel futuro | SEL-DEVITA-PUBLICCODE |
| Periodo di supporto (fabbricanti) | ≥ 5 anni | SEL-EU-CRA art. 13(8) |
| Età del progetto | > 3 anni = massimo (QSOS 2; Capgemini 5) | SEL-QSOS-2.0; SEL-CAPGEMINI-OSMM-2003 |
| Contributori unici in 6 mesi | > 50 eccellente; 10-20 accettabile; < 5 inaccettabile | SEL-OPENBRR-2005 p. 19 |
| Maturità complessiva Navica | produzione ≥ 60 (early adopter) o ≥ 70 (pragmatico) su 100 | SEL-NAVICA-OSMM-2005 p. 11 |
| Inclusione in catalogo OSSpal | commit > 1000, fork > 100, iscritti > 50 | SEL-ACAD-WASSERMAN-2017 |

Attenzione: le soglie di OpenBRR, Capgemini, Navica e OSSpal sono esempi o scelte empiriche, non validate. Le soglie più difendibili per una PA nel 2026 sono quelle di OpenSSF Best Practices (sicurezza) e di openCoDE (ente pubblico europeo, criteri automatici e pubblici).

## 5. Cose da sapere prima di usare le misure

- **Vitalità Developers Italia.** Nostro calcolo sul codice: un repository fermo da 60 giorni, con un solo autore e più di 2 anni, prende 61/100 (4 + 2 + 20 + 35 punti al giorno). Da sola non distingue un progetto fermo. Va affiancata a commit e rilasci reali.
- **Scorecard.** La specifica dice che i controlli sono euristiche e che l'aggregato «tells you nothing» sui comportamenti. Lo studio con revisione (SEL-ACAD-ZAHAN-2023-PRATICHE) trova che Maintained, Code Review, Branch Protection e Security Policy contano di più, ma spiegano solo il 9-12% delle vulnerabilità. Usare i singoli controlli, non il voto aggregato. L'API copre bene solo GitHub.
- **OpenSSF Best Practices** è autodichiarato: Nextcloud server ha il badge passing ma l'ultimo aggiornamento è del 13/7/2020 (API, prova del 16/12/2026). L'assenza del badge non prova nulla.
- **Soggettività dei metodi a griglia.** Petrinja et al. 2010 (B) trovano valori divergenti fra valutatori su Adoption e Copyright owners (QSOS) e su Functionality e Quality (OpenBRR). Stol e Ali Babar 2010 (B): i professionisti usano poco le procedure formali. Wasserman et al. 2017 (B): OpenBRR, manuale, non ha avuto seguito. Conclusione per il nostro metodo: misure automatiche e riproducibili dove possibile, descrittori scritti per i criteri qualitativi, due valutatori indipendenti.
- **Suite fatte di molti repository** (es. LibreOffice su Gerrit, Nextcloud con decine di app): CHAOSS e Developers Italia misurano un repository alla volta; va dichiarato quali repository formano il «nucleo».

## 6. Fonti cercate e non trovate o non lette

- **Deprez e Alexandre 2008** (PROFES, DOI 10.1007/978-3-540-69566-0_17): nessuna copia aperta. `verificato: false`.
- **Lenarduzzi et al. 2020** (SEAA, DOI 10.1109/SEAA51224.2020.00076): copia dell'università bloccata da una pagina anti-bot; OpenAlex la dà chiusa. `verificato: false`. Letto al suo posto Lenarduzzi et al. 2019 (OSS 2019).
- **ISO/IEC 25010:2023**: letto solo l'abstract ufficiale (copia Wayback); l'elenco delle 9 caratteristiche non è verificato sull'originale.
- **SILL**: le regole complete (`code.gouv.fr/sill/readme`) sono in una pagina JavaScript non leggibile senza browser. La condizione sulla licenza (FSF/OSI) è solo in fonti secondarie [da verificare].
- **Strategia open source della Commissione C(2020) 7149**: il testo integrale risponde 429 (anti-bot); letta solo la presentazione ufficiale.
- **ANSSI**: la versione francese su cyber.gouv.fr non si è scaricata; letta la versione inglese ufficiale V1.0.
- **CHAOSS**: pagine lette con WebFetch (strumento che riassume): citazioni da ricontrollare parola per parola e da archiviare.
- **BSI / ZenDiS**: nessun catalogo di criteri BSI per la scelta dell'open source; trovata solo la pagina ZenDiS-BSI sulla catena di fornitura (opencode.de/ssdlc), senza criteri dettagliati. Usati i badge openCoDE.
- **EU-FOSSA, studi JRC con un modello di valutazione dell'open source**: non trovati (non cercati a fondo).
- **OW2 Market Readiness Level** e **QualiPSo OMM**: citati da DINUM e da Petrinja, non letti.
- **Goggins et al. 2021**: letti solo abstract e introduzione.

## 7. Lacune per il metodo

1. Nessuna fonte A italiana dà pesi o soglie: vanno decisi e motivati (proposta per Fabio, non decisione).
2. Non c'è una fonte con revisione che validi soglie di bus factor, rilasci o tempi di risposta: le soglie disponibili sono di piattaforme (openCoDE) o di badge (OpenSSF).
3. Nessuna fonte tratta in modo specifico le suite «open core» (edizione comunitaria + edizione a pagamento), il caso più frequente fra le alternative a Microsoft 365: solo QSOS (distribuzione) e AgID (dipendenze proprietarie) lo toccano.
4. La «organizzazione dietro» è trattata bene solo da CRA (steward), QSOS (tipo di comunità) e publiccode.yml (contractors): manca una misura della solidità economica del fornitore.
