# Registro della selezione delle alternative open source a Microsoft 365

Bozza di lavoro per #77. Data delle misure: **16/12/2026** (finestra di 12 mesi: 16/12/2025 – 16/12/2026). Metodo, cancelli e pesi: `metodo.md`. Registro completo voce per voce (782 voci `{data, criterio, dato, esito, motivazione, autore}`): `registro.yaml`. Le tabelle dopo la riga orizzontale sono generate da `valuta.py` e si rigenerano con i comandi di `metodo.md` § 5.

**È una proposta, non una decisione.** I voti manuali (copertura, organizzazioni, licenza, sede, supporto, accessibilità) e le prove di adozione vanno rivisti da Fabio.

## In breve

- **46 candidati** nella lista lunga: 16 suite (compreso Proton, fuori perimetro), 2 insiemi integrati, 28 componenti.
- **26 superano tutti i cancelli**: 9 suite o insiemi integrati e 17 componenti.
- **Le suite che superano i cancelli sono 9, non 12.** Non riempiamo i posti 10–12 con progetti che non passano: è proprio quello che il metodo deve evitare. Per arrivare a 12 si possono **comporre** insiemi dai 17 componenti che passano (es. Collabora + Element + Keycloak + Dovecot/SOGo), come fanno openDesk e lo Schleswig-Holstein, oppure sanare i cancelli dei candidati vicini (§ 7 delle tabelle).

### Classifica finale delle suite (pesi del metodo)

| Posto | Alternativa | Totale (0–100) | Pesi uguali | Posto min–max nelle 21 prove |
|---|---|---|---|---|
| 1 | Nextcloud Hub (+ Nextcloud Office) | 81,4 | 82,9 | 1–2 |
| 2 | openDesk (ZenDiS) | 80,9 | 80,3 | 1–2 |
| 3 | Stack tipo Schleswig-Holstein (LibreOffice + Thunderbird + OX + Nextcloud + IAM) | 80,3 | 80,3 | 3–3 |
| 4 | La Suite numérique (DINUM) | 74,8 | 72,5 | 4–4 |
| 5 | Twake Workplace (Linagora) | 68,0 | 63,5 | 5–6 |
| 6 | Open-Xchange App Suite (+ Dovecot, OX Documents) | 67,0 | 69,0 | 5–6 |
| 7 | ONLYOFFICE Workspace / DocSpace | 61,3 | 62,8 | 7–7 |
| 8 | EGroupware | 55,0 | 55,0 | 8–8 |
| 9 | Zimbra Collaboration (edizione open source) | 52,5 | 54,0 | 9–9 |

La classifica è **stabile**: con pesi tutti uguali e con ogni peso ±20% cambiano solo gli scambi 1↔2 (Nextcloud/openDesk) e 5↔6 (Twake/OX). Nessuna suite entra o esce.

### Componenti da combinare che superano i cancelli (17)

LibreOffice 72,0 · Element/Matrix 69,5 · Keycloak 66,7 · Thunderbird 63,0 · Collabora Online 62,0 · BigBlueButton 61,0 · OpenProject 59,3 · XWiki 59,2 · ownCloud Infinite Scale 57,3 · Univention/Nubus 57,0 · Jitsi 57,0 · Wire 56,4 · Rocket.Chat 55,4 · Mattermost 55,4 · Dovecot 53,5 · Grist 51,5 · SOGo 47,8.

**Elenco esteso fino a 20** (solo chi supera tutti i cancelli): le 9 suite + i primi 11 componenti per punteggio (LibreOffice, Element/Matrix, Keycloak, Thunderbird, Collabora Online, BigBlueButton, OpenProject, XWiki, ownCloud Infinite Scale, Univention/Nubus, Jitsi). I componenti **non** sono alternative a Microsoft 365 da soli: sono mattoni.

### Le 10 alternative attuali (`top5-alternative.md`, `posti-9-10.md`)

| Alternativa | Esito | Perché |
|---|---|---|
| Nextcloud | supera (1°) | |
| Stack Schleswig-Holstein | supera (3°) | dopo la verifica dei rilasci di OX (vedi sotto) |
| openDesk | supera (2°) | idem: OX è un componente essenziale |
| **Zextras Carbonio** | **NON supera: G5 sicurezza** | nessuna politica di sicurezza nei repository, nessun security.txt su zextras.com, nessuna pagina di divulgazione; segnalazioni di XSS sul forum senza risposta pubblica. Con G5 sanato starebbe a 59,2 (tra ONLYOFFICE ed EGroupware). [da verificare con il produttore] |
| La Suite numérique | supera (4°) | adozione A: audizione della DINUM all'Assemblée nationale (resoconto n. 25 del 14/04/2026). Il rapporto della Cour des comptes sugli strumenti d'ufficio dello Stato (ottobre 2026, A) è già in `kb/pdf/openxchange/adozione/` ma non ancora registrato in `adozione.yaml` |
| ONLYOFFICE | supera (7°) | supera G5 solo grazie al security.txt del produttore; Scorecard 0,7 su 10 su DocumentServer/sdkjs e il 23% delle issue aperte nell'anno chiuse |
| Open-Xchange | supera (6°) | i rilasci si vedono solo nelle note di rilascio (C): lo specchio pubblico non ha tag; security.txt **scaduto** il 27/02/2026 |
| Zimbra | supera (9°) | con riserva su G2 (pacchetti ufficiali dell'edizione libera non più pubblicati); uscirebbe con il cancello proposto G7 (open core) |
| Twake Workplace | supera (5°) | |
| **BlueMind** | **NON supera: G2, G3, G4, G5** | il codice della versione corrente non è pubblico (forge del produttore con autenticazione), quindi niente misure; nessuna politica di sicurezza. Le gare TED (MEAE, Villeurbanne) provano l'adozione, non l'apertura. |

**Altri esclusi rispetto alla lista precedente:** grommunio (G6: nessuna adozione A/B, punteggio indicativo 60,5), Kolab (G3, G4, G5: 0 rilasci e 2 contributori nel repository principale in 12 mesi, nessuna politica di sicurezza), CryptPad (G6), Tine (G6), Kopano (repository archiviato).

## Incertezze principali

1. **Specchi pubblici.** OX, Univention e Thunderbird sviluppano in repository interni e pubblicano specchi: autori, organizzazioni e tag visibili sono meno del reale. Per OX e Thunderbird il cancello G3 si basa su fonti del produttore (C), non sul repository. Per OX un solo autore fa il 73% dei commit dello specchio del middleware: può essere un effetto della sincronizzazione [da verificare].
2. **Organizzazioni dei contributori.** Ricavate da email e profili: per SOGo, Horde, Seafile, mailcow più di metà dei commit è di organizzazione ignota. La stessa persona con due email conta due volte (es. EGroupware).
3. **Scorecard** c'è solo per 19 dei 46 candidati (GitHub, progetti analizzati da OpenSSF); per gli altri si usa un valore neutro dichiarato. Best Practices è autodichiarato e spesso vecchio.
4. **Adozione.** Alcuni cancelli G6 si reggono solo sul SILL francese (SOGo, Grist, Keycloak), che registra dichiarazioni d'uso, non numeri. Mattermost e Rocket.Chat: gare per licenze delle edizioni a pagamento. I numeri grandi (Tchap 400.000 utenti ricorrenti, Schleswig-Holstein 40.000 caselle, Brandeburgo 20.000 docenti su OX/UCS) vengono da fonti A.
5. **Voti manuali** (P1, P4, P7–P10) su fonti C: la prova di sensibilità dice che l'ordine regge a ±20% sui pesi, non che i voti siano giusti. Vanno rivisti, idealmente da due valutatori indipendenti (Petrinja et al. 2010, B).
6. **Cancello G5 per Carbonio e Seafile**: è un esito «nessuna prova trovata». Basta che il produttore pubblichi un processo di segnalazione per cambiarlo.
7. **Copertura delle suite giovani** (La Suite, Twake): misurata sulla documentazione, non provata sul catalogo dei requisiti.
