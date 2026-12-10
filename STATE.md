# STATE — punto di ripresa

**Aggiornato:** 10/12/2026 (sessione di avvio)

## Fatto
- Repository `hermescenter/valutazionecomparativa`: README, LICENSE (AGPL-3.0, proposta), AGENTS.md, CLAUDE.md, DECISIONI.md, STATE.md.
- Sito Jekyll in `docs/` su GitHub Pages: home con missione, Chi siamo, Roadmap, Comunità, Fonti e norme, Kit di identità, 404; SEO (meta, Open Graph, JSON-LD, sitemap, robots, llms.txt). Bootstrap Italia 2.8.8 e Titillium Web in copia locale.
- Kit di identità in `docs/brand/` (generato da `genera.py`): logo con documento, `</>` e matrice comparativa (seconda versione dopo il commento di Fabio sulla bilancia).
- Ricerca sulle fonti: `docs/ricerca/fonti.md` (art. 68-70 CAD, Linee guida AgID 2019, Developers Italia e API, pubblicazione, giurisprudenza, riforma CAD AG 476).
- Ticket #1-#8 per gli otto obiettivi, con le domande aperte.
- Dominio `valutazionecomparativa.it`: libero al 10/12/2026, 5,99 € per 1 anno via Internet.bs; da intestare all'Associazione Hermes (D-06); **non registrato**: servono la conferma del codice fiscale e l'ok sull'importo (A-01).

## Da fare (prossimi passi)
1. Ok di Fabio su A-01 → registrare il dominio con i contatti dell'Associazione Hermes (`~/domains.py` clona solo i contatti da un altro dominio: per Hermes serve una chiamata `/Domain/Create` con i contatti espliciti, come `~/domains-work/reg_eu.py`), poi `python3 ~/domains.py ghpages valutazionecomparativa.it hermescenter` e `docs/CNAME`.
2. Ok su A-05/A-06 → blocco Caddy da `deploy/Caddyfile.proposto` e aggiornamento automatico; GoatCounter.
3. Link Telegram (A-04) → `telegram:` in `docs/_config.yml`.
4. Organizzazioni aderenti (A-03) → `docs/chi-siamo.md`.
5. Schema della base dati (#2) e prototipo di raccolta sul crawler di Transparency Monitor (#3).

## Dove guardare
- Brief iniziale: `BRIEF.md`. Regole: `AGENTS.md`. Decisioni: `DECISIONI.md`.
