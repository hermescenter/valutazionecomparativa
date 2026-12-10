# STATE — punto di ripresa

**Aggiornato:** 10/12/2026 (sessione di avvio)

## Fatto
- Repository `hermescenter/valutazionecomparativa`: README, LICENSE (AGPL-3.0), AGENTS.md, CLAUDE.md, DECISIONI.md, STATE.md. `BRIEF.md` solo in locale (D-13).
- Sito Jekyll in `docs/`: home con missione, Chi siamo, Aderisci e sostieni (invito a organizzazioni e comunità, modulo `adesione.yml`), Roadmap, Comunità (canale Telegram), Fonti e norme, Kit di identità, 404; SEO completo, canonical al dominio. Bootstrap Italia 2.8.8 e Titillium Web in copia locale.
- Kit di identità in `docs/brand/` (documento con `</>` e matrice comparativa). Avatar del bot inviati a Fabio.
- Ricerca sulle fonti: `docs/ricerca/fonti.md`.
- Ticket #1-#9 per i nove obiettivi, #10-#29 per analisi e attuazione; milestone Fase 1-5.
- Dominio `valutazionecomparativa.it` registrato il 10/12/2026 (Associazione Hermes, scadenza 10/12/2027); nameserver TopDNS dalle 13:26, sito raggiungibile in HTTPS dalle 14:06 (certificati ZeroSSL via Caddy per il dominio, www e stats).
- Pubblicazione sul server: GitHub Actions → ramo `sito` → `~/sito` con cron ogni 10 minuti → Caddy; GoatCounter sito 3 (`deploy/LEGGIMI.md`).

- Requisiti 0.1 (`docs/requisiti.md`) e skill LLM 0.1 (`skill/`); ricerca su Linee guida e modelli (`docs/ricerca/linee-guida-e-modelli.md`).
- Crawler v0.1 (`raccolta/`), base dati in `~valutazionecomparativa/dati` (SQLite + archivio sha256); primo giro 10/12/2026 su 107 semi: 19 valutazioni, 23 candidati, 63 non scaricati (52 robots.txt di CSI Piemonte, 10 Insubria 403, 1 errore). Esportazione in `dati/export/` e pagina Base dati.

## Da fare (prossimi passi)
- Rivedere a mano i 23 candidati e applicare lo skill di analisi alle 19 valutazioni (set di prova #25).
- Nuovi semi: enti che dichiarano riuso nel catalogo Developers Italia, siti degli enti (Transparency Monitor), aree scoperte (Nord-Est, Lombardia, Lazio, Sud, sanità).
0. Bot @ValutazioneComparativaBot, amministratore del gruppo Telegram (id -5540970411); token in `~valutazionecomparativa/.config/valutazionecomparativa/telegram.env` (600). Messaggio di benvenuto fissato (id 2), aggiornato il 10/12/2026 alle 14:08 con i soli link del dominio e il link al gruppo; per cambiarlo: modificare `comunicazione/telegram-messaggio-fissato.html` e `python3 strumenti/telegram_fissa.py comunicazione/telegram-messaggio-fissato.html --modifica 2`.
2. Modello di richiesta FOIA (#4, D-12…D-17): bozza 0.4 in `docs/campagna/modello-richiesta.md` (2 CIG, allegato informativo, tono collaborativo); revisione legale #20, selezione dei CIG #19, campagna in ACO #21. **Invii solo dopo il decreto definitivo.**
2-bis. Stakeholder engagement (#9-#13): mappa, invito ad AgID (bozza in `comunicazione/`), campagna di adesione.
3. Bot Telegram (#6): Fabio lo crea; token in un file sul server; registro attività.
4. Schema della base dati (#2) e prototipo di raccolta sul crawler di Transparency Monitor (#3).

## Dove guardare
- Brief iniziale: `BRIEF.md` (solo locale). Regole: `AGENTS.md`. Decisioni: `DECISIONI.md`. Pubblicazione: `deploy/LEGGIMI.md`.
