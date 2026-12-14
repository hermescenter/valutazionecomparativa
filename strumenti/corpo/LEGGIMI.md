# Corpo degli atti di acquisto di software (#53)

Obiettivo (Fabio, 14/12/2026): almeno **500 acquisti di software** delle PA, ciascuno con il **CIG**, la **categoria** del software, il fornitore, l'importo e l'**atto** che lo decide (determina, delibera, decreto), per pubblicare i primi numeri: quanti atti citano l'art. 68 del CAD, quanti parlano di valutazione comparativa, per categoria, tipo di ente, fornitore e area. Pagina: `docs/numeri.md`.

Perché un corpo di acquisti e non di valutazioni: nei 4.356 testi di atti già scaricati dall'Osservatorio sulla spesa ICT solo 21 citano l'art. 68 o la valutazione comparativa (meno dello 0,5 %). Il tasso di citazione è esso stesso il primo numero.

## Fasi

Tutte in `corpo.py`; ognuna è idempotente e riprende da dove si è fermata. Stato in `~valutazionecomparativa/dati/corpo/corpo.sqlite` (tabelle `cig`, `tentativo`, `documento`, `cig_doc`, `segnali`); testi in `dati/corpo/testi/`, originali solo degli atti che citano il CIG o l'art. 68 in `dati/corpo/file/` (il disco del server è quasi pieno).

| fase | che cosa fa |
|---|---|
| `campione` | Universo: i 44.594 CIG di software dal 2024 della campagna di accesso civico (`lavoro/campagna-aco/2026-12-11/`), più i CIG di software (regola della campagna) con un atto già scaricato dall'Osservatorio o citati nella base dati. Dati da `ict.csv` dell'Osservatorio (CPV, aggiudicatari, oggetto), IndicePA (regione, tipologia), `cig_link.csv` di PVL (link). Ordine del campione: **stratificazione proporzionale sistematica** per classe × tipo di ente × macroarea × fascia di importo, ordine pseudo-casuale dentro lo strato con il seme `corpo-2026-12-14`; prima i link specifici, poi quelli alla home; esclusi i link ad acquistinretepa (login) e dati.anticorruzione (generici). Lotto 1 = primi 1.500, poi lotti da 1.000. Il motivo è nella colonna `motivo`. |
| `riusa` | Collega i testi degli atti dell'Osservatorio (`dati/atti/*.jsonl`, esito ok) ai CIG del corpo. |
| `base-dati` | Estrae i CIG dai testi della nostra base dati (`valutazioni.sqlite`) e li collega (fonte `base_dati`). |
| `atti` | Per ogni CIG non ancora tentato, lotto dopo lotto finché `--obiettivo` CIG hanno un atto che cita il CIG: scarica la pagina del link PVL; se cita il CIG scarica i documenti vicini al CIG e, fino a due livelli, le pagine di dettaglio dell'atto; altrimenti prova fino a 8 sottopagine (gare, esiti, determine…), la ricerca interna del sito (modulo GET con un campo) e gli adattatori **Halley** (ricerca pubblica dei bandi per CIG) e **PortaleAppalti** («Altri atti e documenti»). Al massimo 25 richieste per CIG. |
| `testo` | Riprova l'estrazione dei file senza testo. L'estrazione avviene già in `atti`: `pdftotext`; `.p7m` aperto con `openssl smime -verify -noverify` (DER, PEM, base64); OCR `tesseract -l ita` solo per PDF di al massimo 8 pagine senza testo; DOCX/ODT dallo XML. |
| `segnali` | Ricerche di testo per documento (versione in `V_SEGNALI`): art. 68 con un rinvio al CAD entro 250 caratteri; «valutazione comparativa» entro 400 caratteri da parole sul software; Developers Italia, catalogo, riuso del software, art. 69 CAD; comma 1-ter vicino all'art. 68 o «impossibilità» di riuso/open source; software libero / open source; CIG citati; tipo di atto dalle prime righe. |
| `categoria` | Prima regola che corrisponde in `categorie.yaml` (oggetto, CPV, fornitore, classe). |
| `esporta` | `dati/export/corpo.csv` (CC BY-SA 4.0, una riga per CIG tentato o con documenti) e `dati/semi/corpo-<data>.csv` con i soli atti che citano l'art. 68 o la valutazione comparativa, per l'analisi LLM con `strumenti/arricchisci.sh`. |
| `consegna --semi F` | Passa alla base dati del progetto (`valutazioni.sqlite`, archivio) i file degli atti del file dei semi, già scaricati qui: molti link agli allegati (es. Halley, con un token di sessione) non si riaprono a freddo. Va prima di `strumenti/arricchisci.sh`. |
| `ripassa --esiti …` | Toglie i tentativi con quegli esiti, così il prossimo `atti` li rifà (dopo un miglioramento degli adattatori). |
| `stato` | Conteggi. |

`numeri.py` legge `dati/export/corpo.csv` e scrive `docs/_data/corpo.json` per la pagina `docs/numeri.md`.

**Un CIG ha l'atto** (`esito_recupero = atto`) solo se un documento scaricato **cita quel CIG** nel testo. Gli altri esiti: `documenti-senza-cig`, `pagina` (il CIG è nella pagina ma non ci sono documenti), `non-trovato`, `blocco` (403, 429, anti-bot, login), `errore`.

## Regole di cortesia

User agent `ValutazioneComparativaBot/0.2 (+https://valutazionecomparativa.it/crawler.html)`, almeno 5 s fra due richieste allo stesso sito (`www.` compreso), al massimo 8 siti insieme, niente login, CAPTCHA o rotazione di IP; i rifiuti sono dati (`tentativo.esito = blocco`). `robots.txt` si legge e il divieto si registra (`robots_vieta`) ma gli atti pubblicati per obbligo si scaricano lo stesso (D-26, art. 9 d.lgs. 33/2013). Guardia disco: ci si ferma sotto 12 GB liberi (`GUARDIA_GB`).

Browser e connessione residenziale: **non usati**. Prova del 14/12/2026: `web.spaggiari.eu` (scuole, 524 CIG) risponde 403 anche a Chrome dal server, quindi blocca gli IP dei datacenter; servirebbe la connessione di casa, condivisa e limitata a 6 connessioni: da decidere con Fabio.

## Come si lancia e come si riprende

Tutto insieme, staccato dalla sessione (lock, `nice`, log in `lavoro/corpo.log`):

    setsid nohup strumenti/corpo/esegui.sh >/dev/null 2>&1 </dev/null &

Riprende da solo dai CIG non ancora tentati. Quando i CIG con l'atto arrivano a 500 (`OBIETTIVO=500`), esporta, aggiorna i numeri, controlla il sito, committa e pubblica **solo** `dati/export/corpo.csv`, il file dei semi e `docs/_data/corpo.json`, poi `consegna` e `strumenti/arricchisci.sh` sui semi (analisi LLM con lo skill attuale). Le fasi del crawler girano come utente `valutazionecomparativa`.

Una fase sola, a mano:

    sudo -u valutazionecomparativa -H bash -lc 'cd /home/valutazionecomparativa/valutazione-comparativa && python3 strumenti/corpo/corpo.py stato'
