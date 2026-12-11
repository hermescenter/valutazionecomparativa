---
title: Il crawler di Valutazione Comparativa
description: "Che cosa fa ValutazioneComparativaBot, il programma che raccoglie le valutazioni comparative del software pubblicate dalle pubbliche amministrazioni, e come contattarci."
---

# Il crawler di Valutazione Comparativa

Se nei log del vostro sito vedete lo user agent

```
ValutazioneComparativaBot/0.2 (+https://valutazionecomparativa.it/crawler.html)
```

è il nostro programma di raccolta. Cerca e scarica **documenti pubblici** di valutazione comparativa del software (art. 68 del CAD) per la [base dati aperta](base-dati.html) del progetto.

## Come si comporta

- Legge `robots.txt`. I documenti che le amministrazioni devono pubblicare per legge (sezione «Amministrazione trasparente», bandi e atti di gara) li scarica **anche se `robots.txt` li esclude**: l'[art. 9, comma 1, del d.lgs. 33/2013](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art9) vieta alle amministrazioni filtri e soluzioni tecniche che impediscono ai motori di ricerca di indicizzare quella sezione. Il divieto trovato viene registrato nella base dati (colonna `robots_vieta`).
- Se il sito rifiuta il programma (errore 403 da un firewall applicativo, catena TLS incompleta, blocco degli indirizzi dei datacenter) riprova con un **browser vero** (Chrome), prima dal server e poi da una **connessione residenziale**. Lo user agent resta dichiarato: `ValutazioneComparativaBot` compare anche in quello di Chrome. La via usata si registra nella base dati (colonna `accesso`).
- Non risolve CAPTCHA, non usa credenziali, non compila moduli.
- Fa al massimo **una richiesta ogni 5 secondi** per sito.
- Legge solo pagine e documenti pubblici: niente moduli, niente accessi con credenziali.
- Da una pagina segue solo i link a documenti (PDF, DOC, ODT) che sembrano pertinenti, e solo per un livello.
- Conserva per ogni file l'indirizzo, la data di raccolta e l'impronta sha256.

## Contatti

Per chiedere di escludere il vostro sito o segnalare un problema: [ticket su GitHub](https://github.com/hermescenter/valutazionecomparativa/issues) o il [gruppo Telegram]({{ site.telegram }}). Il codice è pubblico: [raccolta/vc_raccolta.py](https://github.com/hermescenter/valutazionecomparativa/blob/main/raccolta/vc_raccolta.py).
