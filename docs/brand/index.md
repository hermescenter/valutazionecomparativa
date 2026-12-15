---
title: Kit di identità
description: "Logo, avatar per il canale e il bot Telegram, copertine social, colori, caratteri e testi pronti di Valutazione Comparativa."
---

# Kit di identità

Tutti i file sono liberi (CC BY 4.0) e generati da sorgenti SVG in questa cartella: si rigenerano con `python3 docs/brand/genera.py` (serve Chrome o Chromium per i PNG e ImageMagick per ridimensionare).

**Il simbolo.** Un documento di procedura con il segno del codice `</>` e una matrice comparativa a due colonne: i criteri a sinistra, la soluzione A (in grigio) e la soluzione B (con le spunte verdi). Richiama la valutazione tecnica del software dentro una procedura di acquisto.

<img src="png/logotipo.png" alt="Logotipo Valutazione Comparativa" style="max-width:100%;width:460px">

## Logo

| file | uso |
|---|---|
| <img src="logo.svg" width="48" alt=""> [logo.svg](logo.svg) · PNG [16](png/logo-16.png) [32](png/logo-32.png) [64](png/logo-64.png) [192](png/logo-192.png) [512](png/logo-512.png) [1024](png/logo-1024.png) · [favicon.ico](png/favicon.ico) | logo principale, icone, favicon |
| <img src="logo-negativo.svg" width="48" alt="" style="background:#0066CC;padding:4px"> [logo-negativo.svg](logo-negativo.svg) · [PNG](png/logo-negativo.png) | su fondo blu o scuro |
| [logotipo.svg](logotipo.svg) · [PNG](png/logotipo.png) | logo + nome, intestazioni e documenti |
| [logotipo-negativo.svg](logotipo-negativo.svg) · [PNG](png/logotipo-negativo.png) | logo + nome su fondo scuro |
| [simbolo-blu.svg](simbolo-blu.svg) · [simbolo-bianco.svg](simbolo-bianco.svg) | solo il simbolo, senza riquadro |

## Profili social e Telegram

| file | dimensione | uso |
|---|---|---|
| [avatar-canale-640.png](png/avatar-canale-640.png) · [512](png/avatar-canale-512.png) | 640×640 | **foto del canale Telegram** (il ritaglio circolare non taglia il simbolo) |
| [avatar-bot-640.png](png/avatar-bot-640.png) · [512](png/avatar-bot-512.png) | 640×640 | **foto del bot Telegram** (con etichetta BOT) |
| [telegram-bot-descrizione.png](png/telegram-bot-descrizione.png) | 640×360 | immagine della descrizione del bot (BotFather → Edit Description Picture) |
| [profilo-400.png](png/profilo-400.png) · [profilo-1080.png](png/profilo-1080.png) | 400 / 1080 | foto profilo X, Mastodon, LinkedIn, Bluesky |
| [copertina-x-mastodon.png](png/copertina-x-mastodon.png) | 1500×500 | copertina X / Mastodon / Bluesky |
| [copertina-linkedin.png](png/copertina-linkedin.png) | 1584×396 | copertina pagina LinkedIn |
| [copertina-facebook.png](png/copertina-facebook.png) | 1640×624 | copertina Facebook |
| [copertina-youtube.png](png/copertina-youtube.png) | 2560×1440 | copertina YouTube |
| [anteprima-social.png](png/anteprima-social.png) | 1200×630 | anteprima dei link (Open Graph), in stile rivista: titolo, art. 68 CAD e cinque domande poste a ogni documento, dalle esigenze al proprietario, con il numero dei requisiti e degli essenziali (#72) |
| [anteprima-github.png](png/anteprima-github.png) | 1280×640 | anteprima del repository GitHub, stesso disegno (Settings → Social preview) |

<img src="png/avatar-canale-640.png" width="120" alt="Avatar del canale" style="border-radius:50%"> <img src="png/avatar-bot-640.png" width="120" alt="Avatar del bot" style="border-radius:50%">

<img src="png/anteprima-social.png" alt="Anteprima social" style="max-width:100%;width:600px">

## Colori e caratteri

| nome | valore | uso |
|---|---|---|
| Blu Italia | `#0066CC` | colore principale (lo stesso di Bootstrap Italia) |
| Blu scuro | `#004D99` | fasce, stati attivi |
| Blu notte | `#17324D` | testi scuri, piè di pagina |
| Azzurro chiaro | `#E6F0FA` | sfondi di evidenza |
| Verde conferma | `#008055` | le spunte della soluzione scelta, etichetta BOT |

Carattere: **Titillium Web** (quello di Designers Italia, licenza SIL OFL), in copia locale nel sito. Tono: semplice, in italiano, con numeri, date e fonti.

## Testi pronti per Telegram

**Nome del canale:** Valutazione Comparativa

**Descrizione del canale (max 255 caratteri):**
> Comunità aperta per la valutazione comparativa del software nelle PA (art. 68 CAD): riuso, software libero ed efficienza. Strumenti, dati, norme. Promossa da Hermes Center.

**Nome del bot:** Valutazione Comparativa Bot · username proposto `@ValutazioneComparativaBot` (da verificare se libero)

**Descrizione del bot (max 512 caratteri):**
> Sono il bot di Valutazione Comparativa. Pubblico il registro delle attività del progetto: nuovi documenti raccolti, aggiornamenti della base dati e del cruscotto, novità sulla riforma del CAD e sugli strumenti per le PA. Tutto il lavoro è aperto su GitHub.

**Informazioni brevi (About, max 120 caratteri):**
> Registro pubblico delle attività di Valutazione Comparativa (art. 68 CAD, riuso e software libero).
