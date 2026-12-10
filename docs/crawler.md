---
title: Il crawler di Valutazione Comparativa
description: "Che cosa fa ValutazioneComparativaBot, il programma che raccoglie le valutazioni comparative del software pubblicate dalle pubbliche amministrazioni, e come contattarci."
---

# Il crawler di Valutazione Comparativa

Se nei log del vostro sito vedete lo user agent

```
ValutazioneComparativaBot/0.1 (+https://valutazionecomparativa.it/crawler.html)
```

è il nostro programma di raccolta. Cerca e scarica **documenti pubblici** di valutazione comparativa del software (art. 68 del CAD) per la [base dati aperta](base-dati.html) del progetto.

## Come si comporta

- Rispetta `robots.txt`: se una pagina è esclusa, non la apre.
- Fa al massimo **una richiesta ogni 5 secondi** per sito.
- Legge solo pagine e documenti pubblici: niente moduli, niente accessi con credenziali.
- Da una pagina segue solo i link a documenti (PDF, DOC, ODT) che sembrano pertinenti, e solo per un livello.
- Conserva per ogni file l'indirizzo, la data di raccolta e l'impronta sha256.

## Contatti

Per chiedere di escludere il vostro sito o segnalare un problema: [ticket su GitHub](https://github.com/hermescenter/valutazionecomparativa/issues) o il [gruppo Telegram]({{ site.telegram }}). Il codice è pubblico: [raccolta/vc_raccolta.py](https://github.com/hermescenter/valutazionecomparativa/blob/main/raccolta/vc_raccolta.py).
