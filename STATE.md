# STATE — punto di ripresa

**Aggiornato:** 12/12/2026 (requisiti e skill 0.5: tre risposte separate, D-33)

## Fatto
- Repository `hermescenter/valutazionecomparativa`: README, LICENSE (AGPL-3.0), AGENTS.md, CLAUDE.md, DECISIONI.md, STATE.md. `BRIEF.md` solo in locale (D-13).
- Sito Jekyll in `docs/`: home con missione, Chi siamo, Aderisci e sostieni (invito a organizzazioni e comunità, modulo `adesione.yml`), Roadmap, Comunità (canale Telegram), Fonti e norme, Kit di identità, 404; SEO completo, canonical al dominio. Bootstrap Italia 2.8.8 e Titillium Web in copia locale.
- Kit di identità in `docs/brand/` (documento con `</>` e matrice comparativa). Avatar del bot inviati a Fabio.
- Ricerca sulle fonti: `docs/ricerca/fonti.md`.
- Ticket #1-#9 per i nove obiettivi, #10-#29 per analisi e attuazione; milestone Fase 1-5.
- Dominio `valutazionecomparativa.it` registrato il 10/12/2026 (Associazione Hermes, scadenza 10/12/2027); nameserver TopDNS dalle 13:26, sito raggiungibile in HTTPS dalle 14:06 (certificati ZeroSSL via Caddy per il dominio, www e stats).
- Pubblicazione sul server: GitHub Actions → ramo `sito` → `~/sito` con cron ogni 10 minuti → Caddy; GoatCounter sito 3 (`deploy/LEGGIMI.md`).

- Pagina `docs/skill.md` (11/12/2026): formato Agent Skills, i due skill del progetto, come usarli con Claude, ChatGPT/Codex, Gemini, Mistral, Copilot e modelli locali, esempi (scheda Trani, rinnovo di un gestionale, riga di comando). Voci [da verificare]: formato di caricamento in ChatGPT, cartella di Mistral Vibe Code, Copilot di Microsoft 365.
- Requisiti e skill LLM **0.5** del 12/12/2026 (D-33): al posto dell'esito unico tre risposte separate, cioè completezza, conformità formale alle tre fasi delle LG con lo sforzo di ciascuna, merito alto/medio/basso; calcolo in `strumenti/analisi_llm.py` (`calcola`), test in `tests/test_analisi.py`. Prima: Requisiti e skill LLM **0.4** dell'11/12/2026 (D-31: tolta la sovranità digitale, tono sobrio; 23 requisiti A-G). Storia: 0.2 dalla revisione avversariale su documenti reali (`lavoro/revisione-avversariale.md`, locale), 0.3 dalla revisione di ChatGPT, Grok, DeepSeek e Qwen (`revisioni/llm/2026-12-10-sintesi-revisioni-skill.md`); skill di 55 e 66 righe, schema JSON a parte; ricerca su Linee guida e modelli (`docs/ricerca/linee-guida-e-modelli.md`).
- Crawler v0.1 (`raccolta/`), base dati in `~valutazionecomparativa/dati` (SQLite + archivio sha256); primo giro 10/12/2026 su 107 semi: 19 valutazioni, 23 candidati, 63 non scaricati (52 robots.txt di CSI Piemonte, 10 Insubria 403, 1 errore). Esportazione in `dati/export/` e pagina Base dati.
- Crawler v0.2 (11/12/2026, D-26): i documenti obbligatori esclusi da `robots.txt` si scaricano e il divieto si registra (art. 9 d.lgs. 33/2013). Scaricati i 51 documenti di CSI Piemonte e la pagina INDIRE: ora 33 valutazioni e 70 candidati. Gli 11 rimasti (10 Insubria 403, 1 Regione Marche TLS) scaricati con `raccolta/rete/scarica.mjs` (D-27: Chrome dal server, poi connessione residenziale). Base dati: 120 semi tutti scaricati, 36 valutazioni, 78 candidati.
- Analisi con requisiti e skill **0.5** (D-33) di tutte le **114 schede**, finita il 12/12/2026 (costo circa 34 $). Completezza: 69 valutazioni nel documento, 33 in altro atto (estremi annotati), 6 moduli d'ordine, 5 documenti parziali, 1 non pertinente. Conformità formale: 35 conformi, 34 non conformi, 45 non determinabili. Merito: 7 alto, 21 medio, 41 basso. Fase mancante più frequente: riuso e open source (34 documenti); nessuna fase con sforzo «documentato». 6 schede con controlli automatici da rivedere. Prossimo passo proposto: cercare con il crawler i 33 atti richiamati; quelli non trovati sono candidati per la richiesta FOIA. Il 13/12/2026 il cruscotto ha una sezione «Metodologia» completa e spiegazioni su titoli e valori (mouse, tastiera, tocco); il programma salva i passi del calcolo del merito e le medie delle fasi (`_calcolato.spiegazione`).

- **Primo ciclo del cruscotto (10/12/2026):**
  - nuovi semi verificati dal pannello LLM (`dati/semi/pannello-llm-2026-12-10.csv`);
  - analisi LLM di 52 documenti con `strumenti/analisi_llm.py` (Claude Opus 5.5 senza strumenti, schema JSON), circa 14 $: 0 conformi, 9 parzialmente conformi, 29 non conformi, 14 non valutabili;
  - tutte le citazioni verificate dal programma; 4 schede con incoerenze segnalate;
  - pagina `docs/cruscotto.html` con segnalazione degli errori (`.github/ISSUE_TEMPLATE/segnalazione.yml`) e revisioni umane (`dati/revisioni-umane.csv`).
- **Registro attività e bot (11/12/2026, D-28):** `strumenti/registro/` (stesso formato dell'Osservatorio), pagina `registro.html`, cron dell'utente ubuntu `15 * * * *` e `30 8 * * *` su `~ubuntu/.local/share/valutazionecomparativa-registro/repo`; log in `…/log/ciclo.log`. Il 12/12/2026 corretta la pagina `registro.html`, che era vuota (Liquid non ordina un hash con `sort`). Dal 12/12/2026 gli aggiornamenti vanno anche nel registro dell'Osservatorio e su @osservatoriops (D-32).
- Pannello LLM in `strumenti/pannello_llm/` (Chrome condiviso). Il 10/12/2026 Gemini, Mistral e GLM non erano raggiungibili.

- **Campagna FOIA in Accesso Civico Online (11/12/2026, D-29, #19, #21):** tutti gli enti che dal 2024 hanno acquistato software (anche cloud / SaaS), fino a 10 CIG per ente, partenza intorno a gennaio 2027 e solo dopo il decreto definitivo (D-17).
  - `strumenti/campagna_aco/`: `regola.yaml` (classi di software per CPV e marchio), `seleziona_cig.py` (dati dell'Osservatorio + BDNCP, enti con le regole dell'Osservatorio), `categoria.yaml` e `estrazione.yaml` per ACO (validati con un'istanza ACO locale).
  - Regola 0.2 (D-30): il SaaS è software, il cloud senza software no; nei 10 CIG uno Microsoft, uno Google, uno per gestionale principale, il resto per importo.
  - Estrazione con la regola 0.2 (11/12/2026, BDNCP fino al 1/11/2026): 90.777 CIG di software (1.401 CIG cloud esclusi come IaaS), **11.713 enti, 44.594 CIG** richiesti (1.569 per la quota Microsoft, 449 Google, 10.711 gestionali, 31.865 per importo); 1.513 enti hanno più di 10 CIG; 9.072 CIG scartati con motivo. Uscite in `lavoro/campagna-aco/2026-12-11/` (non in git).
  - Prova a secco in un'istanza ACO locale con richiedente e caselle finte (11/12/2026, regola 0.1): PDF di prova con 10 CIG controllato; campagna completa **accettata per intero** (11.742 enti, 44.830 righe, nessuno scarto), calendario previsto di circa 12 settimane con una casella e la rampa 50/200/500.
  - Manca: scelte A-13 e A-14, revisione legale (#20), testo allineato al decreto in GU, caselle PEC reali e via libera di Fabio.

## Da fare (prossimi passi)
- **In corso (13/12/2026, #47): 153 semi nuovi** in `dati/semi/ricerca-web-2026-12-13.csv` (ricerca web con agenti; pannello LLM senza risultati). La pipeline `strumenti/arricchisci.sh` (staccata, log `lavoro/arricchisci.log`) importa, scarica, classifica, analizza e pubblica da sola. **Se si è interrotta, rilanciare**: `setsid nohup strumenti/arricchisci.sh dati/semi/ricerca-web-2026-12-13.csv >/dev/null 2>&1 </dev/null &` (riprende da dove era). Secondo giro proposto: albi Halley e Gazzetta Amministrativa (script in `lavoro/ricerca-1213/cs-tmp/bin/`), enti `usedBy` del catalogo Developers Italia, e-pal.it via connessione residenziale.
- **Regola dei ticket (13/12/2026, D-34, #51):** ogni lavoro ha un ticket aperto, aggiornato e chiuso. Aperti: #47 (100 nuovi documenti, in corso), #48 (atti richiamati), #49 (merito, domanda per Fabio), #50 (pipeline aperta agli agenti, proposta), #30-#37 (interfacce). Chiusi a posteriori: #38-#46.
- **Interfacce web per gli skill** (priorità bassa, 13/12/2026): epica #30, interfacce #31 (analisi) e #32 (produzione), prove comuni #33, scenari #34 (dentro lo skill), #35 (esperimento Gemini Nano), #36 (ponte OpenRouter), #37 (LLM lato server). Niente applicazione da installare.
- **Revisione umana** delle 52 schede del cruscotto, a partire da quelle «da rivedere»: le correzioni vanno in `dati/revisioni-umane.csv`, poi `python3 strumenti/analisi_llm.py --esporta`. Dopo un cambio di requisiti o skill: `python3 strumenti/analisi_llm.py` rifà solo le schede superate.
- Decisioni aperte per Fabio: A-10 (percorso semplificato), A-11 (PROGETTO e D3 non bloccante), A-12 (pubblicare subito le schede LLM), A-13 (dettagli della selezione dei CIG: elenco dei gestionali, PaaS, soglia), A-14 (informazioni e allegato nelle richieste di ACO).
- Prova in cieco con un secondo modello sul set #25; ripetere il pannello con Gemini e Mistral quando tornano raggiungibili.
- Nuovi semi: enti che dichiarano riuso nel catalogo Developers Italia, siti degli enti (Transparency Monitor), aree scoperte (Nord-Est, Lombardia, Lazio, Sud, sanità).
0. Bot @ValutazioneComparativaBot, amministratore del gruppo Telegram (id -5540970411); token in `~valutazionecomparativa/.config/valutazionecomparativa/telegram.env` (600). Messaggio di benvenuto fissato (id 2), aggiornato il 10/12/2026 alle 14:08 con i soli link del dominio e il link al gruppo; per cambiarlo: modificare `comunicazione/telegram-messaggio-fissato.html` e `python3 strumenti/telegram_fissa.py comunicazione/telegram-messaggio-fissato.html --modifica 2`.
2. Modello di richiesta FOIA (#4, D-12…D-17, D-29): bozza 0.5 in `docs/campagna/modello-richiesta.md` (fino a 10 CIG, allegato informativo, tono collaborativo); revisione legale #20, selezione dei CIG #19, campagna in ACO #21. **Invii solo dopo il decreto definitivo.**
2-bis. Stakeholder engagement (#9-#13): mappa, invito ad AgID (bozza in `comunicazione/`), campagna di adesione.
3. Bot Telegram (#6): Fabio lo crea; token in un file sul server; registro attività.
4. Schema della base dati (#2) e prototipo di raccolta sul crawler di Transparency Monitor (#3).

## Dove guardare
- Brief iniziale: `BRIEF.md` (solo locale). Regole: `AGENTS.md`. Decisioni: `DECISIONI.md`. Pubblicazione: `deploy/LEGGIMI.md`.
