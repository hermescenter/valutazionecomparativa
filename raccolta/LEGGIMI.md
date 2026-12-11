# Raccolta dei documenti di valutazione comparativa

Crawler del progetto (ticket #15, #16). Codice: `raccolta/vc_raccolta.py` (Python 3, `requests`, `beautifulsoup4`; `pdftotext`/`pdfinfo` di poppler, `tesseract` con lingua `ita` per l'OCR). Seconda prova per i siti che rifiutano il server: `raccolta/rete/scarica.mjs` (Node 18+, `playwright-core` con il Chrome di sistema; `cd raccolta/rete && npm install`): Chrome dal server, poi Chrome dalla connessione residenziale comune del server (SOCKS 127.0.0.1:1080, `/opt/residenziale/LEGGIMI.md`); se il tunnel è spento si ferma. `scarica --senza-rete` la salta.

```bash
# come utente del progetto, dati in ~/dati (fuori da git)
sudo -u valutazionecomparativa -H bash -lc 'cd ~/valutazione-comparativa && \
  python3 raccolta/vc_raccolta.py semi importa dati/semi/*.csv && \
  python3 raccolta/vc_raccolta.py scarica && \
  python3 raccolta/vc_raccolta.py analizza && \
  python3 raccolta/vc_raccolta.py esporta && \
  python3 raccolta/vc_raccolta.py stato'
```

| fase | cosa fa |
|---|---|
| `semi importa` | URL di partenza da CSV (`dati/semi/`): ricerca web, segnalazioni, in futuro il crawler dei siti degli enti (Transparency Monitor) |
| `scarica` | rispetta `robots.txt`, una richiesta ogni 5 secondi per sito, file fino a 40 MB; da una pagina HTML segue (un livello) i link a documenti che sembrano pertinenti; archivio per sha256 |
| `analizza` | testo (pdftotext, OCR se il PDF è una scansione), punteggio sui segnali (valutazione comparativa, art. 68, riuso, open source, catalogo, TCO, 1-ter…), **prove di concretezza** (CIG, importi, atto numerato, prodotti, soluzioni confrontate), esclusione dei testi normativi; metadati: CIG, date, fornitori citati, esito probabile |
| `esporta` | `dati/export/documenti.csv` e `.json` (CC BY-SA 4.0) e `docs/_data/documenti.json` per la pagina [Base dati](../docs/base-dati.md) |

**Classi:** `valutazione_comparativa` (segnali forti + almeno 2 prove concrete), `candidato` (da rivedere a mano), `testo_normativo`, `pagina`, `non_pertinente`. La classificazione è automatica: le schede vanno riviste (campo `revisione`), in futuro con lo skill di analisi (`skill/analisi-valutazione-comparativa/`).

**Cortesia verso i siti degli enti:** user agent `ValutazioneComparativaBot/0.1 (+https://valutazionecomparativa.it/crawler.html)`, nessun accesso a pagine vietate da robots.txt, nessun modulo, nessun login. Esecuzioni periodiche (cron) solo con l'ok di Fabio.
