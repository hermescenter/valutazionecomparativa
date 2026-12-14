# AGENTS.md — regole per chi lavora su questo repository (persone e agenti AI)

Vale per qualunque agente (Claude Code, Codex, Cursor, Copilot, Gemini…) e per le persone. `CLAUDE.md` rimanda qui: se una regola cambia, si cambia **qui** e si annota il perché in `DECISIONI.md`.

## 1. Prima di iniziare

1. Leggi `STATE.md` (punto di ripresa) e `DECISIONI.md` (decisioni prese e aperte).
2. Guarda le [issue aperte](https://github.com/hermescenter/valutazionecomparativa/issues). **Un ticket per ogni lavoro** (regola di Fabio del 13/12/2026, D-34): ogni funzionalità da fare, base dati da creare o analisi ha un ticket GitHub **aperto prima di iniziare** e **ben documentato** (che cosa, perché, piano a caselle, quando è fatto). Lo si **tiene aggiornato** mentre si lavora (caselle spuntate, commenti con commit e numeri) e lo si **chiude** alla fine con l'esito. Se più avanti lo stesso tema riprende, si apre un **ticket nuovo** che rimanda al vecchio («Seguito di #n»), senza riaprire quello chiuso.
3. Un altro agente può lavorare in parallelo: `git pull --rebase` prima di ogni push e committa **solo i file che hai toccato** (niente `git add -A`).

## 2. Repository e sito sempre allineati

Ogni modifica di comportamento, di stato o di decisione aggiorna, **nello stesso commit**:

1. `STATE.md` (cosa è fatto, cosa manca, prossimo passo);
2. `DECISIONI.md` se è una decisione (data, chi, perché); una proposta resta **proposta** finché Fabio non decide;
3. le pagine del sito toccate: `docs/index.html`, `docs/roadmap.md` (**segna le voci fatte `{:.fatto}`, in corso `{:.corso}`, da fare `{:.da}`**), `docs/_data/obiettivi.yml` (stato degli obiettivi), `docs/europa.md`, `docs/chi-siamo.md`, `docs/comunita.md`, navigazione in `docs/_layouts/default.html`;
4. `docs/llms.txt`: ogni pagina nuova del sito va in llms.txt.

**Niente push con il sito disallineato:** prima di ogni push `python3 strumenti/controlla_sito.py` deve dire «tutto allineato».

## 3. Fonti e lingua

- Italiano semplice, frasi brevi. Numeri e stati sempre **con la data**.
- Ogni affermazione su norme, giurisprudenza, dati o enti ha un link a una **fonte primaria** (Normattiva, Gazzetta Ufficiale, AgID, Docs Italia, Developers Italia, giustizia-amministrativa.it, Camera/Senato, EUR-Lex). Se non è verificata si scrive **[da verificare]**.
- La ricerca normativa sta in `docs/ricerca/fonti.md`: aggiornala quando cambia l'iter della riforma del CAD (Atto del Governo n. 476).

## 4. Sito

- Jekyll su GitHub Pages dalla cartella `docs/` del ramo `main`.
- **Bootstrap Italia in copia locale** (`docs/assets/vendor/bootstrap-italia/`, con `SHA256SUMS`), **mai da CDN**: il 10/12/2026 dal CDN il layout saltava. Niente risorse di terze parti (font, script, immagini) caricate da altri domini.
- Accessibilità: contrasto AA, link «Vai al contenuto», intestazioni in ordine, testo alternativo, funziona da mobile.
- SEO: titolo e `description` in ogni pagina, Open Graph, JSON-LD nel layout, `sitemap.xml` (plugin), `robots.txt`, `llms.txt`.
- Il kit di identità si modifica solo in `docs/brand/genera.py` e si rigenera con `python3 docs/brand/genera.py`.
- **Se cambia l'indirizzo del sito o il logo** (#59): aggiornare nello stesso giro la homepage e la descrizione del repository GitHub (`gh repo edit hermescenter/valutazionecomparativa --homepage … --description …`), l'anteprima social (`/home/ubuntu/bin/gh-social-preview hermescenter/valutazionecomparativa docs/brand/png/anteprima-github.png`, dal Chrome condiviso collegato a GitHub; il file si rigenera con `genera.py`), il README, `docs/_config.yml`, `deploy/` e i testi del bot e del gruppo Telegram.

## 5. Server, enti e comunicazioni

- Il server è condiviso: regole in `/home/ubuntu/.claude/CLAUDE.md`. Processi, cron e servizi del progetto girano come utente `valutazionecomparativa` (`sudo -u valutazionecomparativa -H bash -lc '…'`).
- Pubblicazione sul server: `deploy/LEGGIMI.md` (Caddy, cron di aggiornamento ogni 10 minuti, GoatCounter: ok di Fabio del 10/12/2026). **Ogni altra modifica al Caddy di produzione o nuovo cron** richiede l'ok esplicito di Fabio: si prepara la configurazione in `deploy/` e si chiede.
- **Nessuna comunicazione verso enti o terzi** (PEC, email, post, campagne FOIA, PR su repository altrui) senza approvazione di Fabio. Le campagne FOIA passano da Accesso Civico Online e dalle sue regole (revisione legale del testo, prova a secco, approvazione umana).
- Dati di altri progetti (spesa ICT dell'Osservatorio, IndicePA arricchito di Transparency Monitor, Accesso Civico Online): si leggono e si riusano, non si correggono qui; un errore si segnala al progetto che lo produce.

## 6. Commit

- Messaggi **in italiano**, piccoli e frequenti, con il riferimento al ticket (`#n`): ogni commit ha il suo ticket (§ 1).
- Un commit contiene il codice **e** la documentazione allineata (§ 2).
- I file temporanei vanno in `lavoro/` (ignorata da git), mai in `/tmp`.
