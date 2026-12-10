# Valutazione Comparativa

<img src="docs/brand/png/logotipo.png" alt="Valutazione Comparativa" width="420">

Strumenti, dati e comunità per aiutare le pubbliche amministrazioni italiane a fare la **valutazione comparativa delle soluzioni software** prevista dall'[art. 68 del CAD](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68), nella linea del riuso e del software libero, dell'efficienza operativa ed economica e della sovranità digitale.

- **Sito:** https://valutazionecomparativa.it (copia su https://hermescenter.github.io/valutazionecomparativa/)
- **Promotore:** [Hermes Center](https://hermescenter.org/) · **Comunità:** [canale Telegram](https://t.me/+4slA7abPfck2ZDE0) · **Aderisci:** [modulo per organizzazioni](https://github.com/hermescenter/valutazionecomparativa/issues/new?template=adesione.yml)
- **Stato (10/12/2026):** avvio. Sito, kit di identità, ricerca sulle fonti e ticket degli obiettivi.

## Missione

Fornire alle PA gli strumenti utili a fare le valutazioni comparative, nella linea strategica di uso e riuso del software libero, dell'efficienza operativa ed economica e del miglioramento della sovranità digitale: fornendo strumenti, monitorando e misurando, creando e condividendo conoscenza.

## Obiettivi

| n. | obiettivo | ticket |
|---|---|---|
| 1 | Sito web sul nostro server, allineato a GitHub, con statistiche self-hosted | #1 |
| 2 | Base dati dei documenti di valutazione comparativa | #2 |
| 3 | Raccolta dai siti degli enti e cruscotto di conformità (riforma del CAD) | #3 |
| 4 | Campagna di accesso civico (FOIA) con Accesso Civico Online | #4 |
| 5 | Comunità: logo, canale Telegram, pagine aperte | #5 |
| 6 | Bot Telegram e registro pubblico delle attività | #6 |
| 7 | Istruzioni per LLM: valutare e scrivere una valutazione comparativa | #7 |
| 8 | Applicazione con procedura guidata e alternative open source | #8 |
| 9 | Coinvolgimento degli stakeholder: organizzazioni partecipanti, invito ad AgID, istituzioni | #9 |

Analisi e attuazione: ticket #10-#29, raggruppati per fase nelle [milestone](https://github.com/hermescenter/valutazionecomparativa/milestones).

Fasi e date: [roadmap](https://hermescenter.github.io/valutazionecomparativa/roadmap.html). Norme e fonti: [fonti e quadro normativo](https://hermescenter.github.io/valutazionecomparativa/ricerca/fonti.html).

## Struttura

| percorso | cosa c'è |
|---|---|
| `docs/` | sito (Jekyll su GitHub Pages), Bootstrap Italia 2.8.8 in copia locale in `docs/assets/vendor/` |
| `docs/_data/obiettivi.yml` | gli otto obiettivi, usati da home e roadmap |
| `docs/brand/` | kit di identità (sorgenti SVG, PNG, `genera.py`) |
| `docs/ricerca/` | ricerca sulle fonti |
| `deploy/` | pubblicazione sul server: Caddy, aggiornamento dal ramo `sito`, configurazione del dominio |
| `strumenti/` | controlli e script del progetto |
| `AGENTS.md` | regole per persone e agenti AI · `DECISIONI.md` decisioni · `STATE.md` punto di ripresa |

Anteprima locale del sito: `cd docs && bundle exec jekyll serve`. Pubblicazione: `deploy/LEGGIMI.md`. Controllo prima del push: `python3 strumenti/controlla_sito.py`.

## Licenze (decise il 10/12/2026)

Codice: [AGPL-3.0](LICENSE). Dati, testi e documentazione: CC BY-SA 4.0. Kit di identità: CC BY 4.0. Bootstrap Italia: BSD-3-Clause; Titillium Web: SIL OFL 1.1.
