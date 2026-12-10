# STATE — punto di ripresa

**Aggiornato:** 10/12/2026 (sessione di avvio)

## Fatto
- Repository `hermescenter/valutazionecomparativa`: README, LICENSE (AGPL-3.0), AGENTS.md, CLAUDE.md, DECISIONI.md, STATE.md. `BRIEF.md` solo in locale (D-13).
- Sito Jekyll in `docs/`: home con missione, Chi siamo, Aderisci e sostieni (invito a organizzazioni e comunità, modulo `adesione.yml`), Roadmap, Comunità (canale Telegram), Fonti e norme, Kit di identità, 404; SEO completo, canonical al dominio. Bootstrap Italia 2.8.8 e Titillium Web in copia locale.
- Kit di identità in `docs/brand/` (documento con `</>` e matrice comparativa). Avatar del bot inviati a Fabio.
- Ricerca sulle fonti: `docs/ricerca/fonti.md`.
- Ticket #1-#9 per i nove obiettivi, #10-#29 per analisi e attuazione; milestone Fase 1-5.
- Dominio `valutazionecomparativa.it` registrato il 10/12/2026 (Associazione Hermes, scadenza 10/12/2027); record A su TopDNS; cambio dei nameserver da ParkingCrew a TopDNS da completare (il registro .it lo rifiutava subito dopo la creazione).
- Pubblicazione sul server: GitHub Actions → ramo `sito` → `~/sito` con cron ogni 10 minuti → Caddy; GoatCounter sito 3 (`deploy/LEGGIMI.md`).

## Da fare (prossimi passi)
0. Bot @ValutazioneComparativaBot, amministratore del gruppo Telegram (id -5540970411); token in `~valutazionecomparativa/.config/valutazionecomparativa/telegram.env` (600). Messaggio di benvenuto pubblicato e fissato il 10/12/2026 (id 2) con i link di GitHub Pages: quando il dominio funziona, `python3 strumenti/telegram_fissa.py comunicazione/telegram-messaggio-fissato.html --modifica 2`.
1. Completare il cambio dei nameserver (`/Domain/Update` con `Ns_list` TopDNS) e verificare HTTPS su valutazionecomparativa.it.
2. Modello di richiesta FOIA (#4, D-12…D-17): bozza 0.2 in `docs/campagna/modello-richiesta.md` (2 CIG, allegato informativo, tono collaborativo); revisione legale #20, selezione dei CIG #19, campagna in ACO #21. **Invii solo dopo il decreto definitivo.** Chiarire «CADA» (A-10).
2-bis. Stakeholder engagement (#9-#13): mappa, invito ad AgID (bozza in `comunicazione/`), campagna di adesione.
3. Bot Telegram (#6): Fabio lo crea; token in un file sul server; registro attività.
4. Schema della base dati (#2) e prototipo di raccolta sul crawler di Transparency Monitor (#3).

## Dove guardare
- Brief iniziale: `BRIEF.md` (solo locale). Regole: `AGENTS.md`. Decisioni: `DECISIONI.md`. Pubblicazione: `deploy/LEGGIMI.md`.
