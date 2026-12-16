# Registro della selezione delle alternative open source a Microsoft 365

Bozza di lavoro per #77. Misure e calcoli del **2026-12-16**, generati da `valuta.py` su `misure.json` (`misura.py`), `dati-manuali.yaml` e `adozione.yaml`. Metodo, cancelli e pesi: `metodo.md`. Il registro completo voce per voce è in `registro.yaml`.

## 1. Cancelli (pass/fail)

| Candidato | Tipo | G0 | G1 | G2 | G3 | G4 | G5 | G6 | Esito |
|---|---|---|---|---|---|---|---|---|---|
| Nextcloud Hub (Files, Talk, Groupware, Office) | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| openDesk (ZenDiS) | integrata | sì | sì | sì | sì | sì | sì | sì | **supera** |
| La Suite numérique (DINUM) | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Stack modulare tipo Schleswig-Holstein (LibreOffice + Thunderbird + Open-Xchange + Nextcloud + IAM) | integrata | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Zextras Carbonio | suite | sì | sì | sì | sì | sì | **no** | sì | escluso |
| ONLYOFFICE Workspace / DocSpace e Docs | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Open-Xchange App Suite (+ Dovecot, OX Documents) | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Zimbra Collaboration (edizione open source) | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Twake Workplace (Linagora) | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| BlueMind | suite | sì | sì | **no** | **no** | **no** | **no** | sì | escluso |
| grommunio | suite | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Kolab (Apheleia IT) | suite | sì | sì | sì | **no** | **no** | **no** | sì | escluso |
| SOGo (Alinto) | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| CryptPad | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| EGroupware | suite | sì | sì | sì | sì | sì | sì | sì | **supera** |
| tine Groupware (Metaways) | suite | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Group-Office (Intermesh) | suite | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Kopano | suite | sì | sì | **no** | **no** | **no** | **no** | **no** | escluso |
| Horde Groupware | suite | sì | sì | sì | sì | **no** | **no** | **no** | escluso |
| Univention Corporate Server / Nubus | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| ownCloud Infinite Scale | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Seafile | componente | sì | sì | sì | sì | sì | **no** | sì | escluso |
| Collabora Online | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| LibreOffice | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Euro-Office | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Apache OpenOffice | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Rocket.Chat | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Mattermost | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Element / Matrix (Synapse, Element Web, Element Call) | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Jitsi Meet | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| BigBlueButton | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Wire | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Zulip | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| OpenProject | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| XWiki | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Grist | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Etherpad | componente | sì | sì | sì | sì | **no** | sì | sì | escluso |
| Stalwart (server di posta e collaborazione) | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| mailcow dockerized | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Mailu | componente | sì | sì | sì | sì | sì | sì | **no** | escluso |
| Dovecot | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Cyrus IMAP | componente | sì | sì | sì | sì | **no** | sì | **no** | escluso |
| Thunderbird (desktop) | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| Keycloak | componente | sì | sì | sì | sì | sì | sì | sì | **supera** |
| LinShare | componente | sì | sì | sì | sì | **no** | **no** | **no** | escluso |
| Proton (Mail, Drive, Calendar, Docs) | suite | **no** | sì | **no** | sì | sì | sì | **no** | escluso |

Legenda: G0 = perimetro: server installabile in proprio; G1 = licenza OSI del nucleo; G2 = codice della versione corrente pubblico; G3 = almeno un rilascio negli ultimi 12 mesi; G4 = sostenibilità: contributori e organizzazioni, o ente con offerta di supporto; G5 = politica di sicurezza / processo per le vulnerabilità pubblicato; G6 = adozione reale documentata da almeno una fonte A o B.

### Motivi di esclusione

- **Zextras Carbonio**: G5: Nessuna politica di sicurezza nei repository GitHub di Zextras (né repository .github dell'organizzazione), nessun security.txt su zextras.com (404), nessuna pagina di divulgazione trovata (ricerca web del 16/12/2026: solo discussioni del forum comunitario con segnalazioni senza risposta). [da verificare con il produttore]
- **BlueMind**: G2: Il forge del produttore (forge.bluemind.net/stash) chiede l'autenticazione (HTTP 401 sull'API, 16/12/2026); nessun repository pubblico della versione 5 trovato [da verificare con il produttore]. G3: Non misurabile: nessun repository pubblico. G4: Non misurabile. G5: Nessuna politica di divulgazione né security.txt trovati; solo note sparse (es. https://www.bluemind.net/ressource/securite-message-dinformation-concernant-les-failles-java-jse/).
- **grommunio**: G6: 0 prove A/B. Nessuna fonte A/B trovata: 0 avvisi TED (ricerca testuale e esatta), assente da SILL, ACN e Developers Italia.
- **Kolab (Apheleia IT)**: G3: 0 rilasci stabili negli ultimi 12 mesi; ultimo 2025-09-21 (roundcubemail-plugins-kolab-3.6.1). G4: 2 contributori attivi in 12 mesi, 2 organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: 0.0); ente: Apheleia IT AG, offerta di supporto: https://apheleia-it.ch/. G5: Nessun security.txt (kolab.org, apheleia-it.ch: 404 il 16/12/2026) e nessuna pagina di divulgazione trovata.
- **CryptPad**: G6: 0 prove A/B. Nessuna fonte A/B trovata: 0 avvisi TED, assente da SILL e ACN; i finanziamenti NLnet/NGI non sono adozione.
- **tine Groupware (Metaways)**: G6: 0 prove A/B. Nessuna fonte A/B trovata: 0 avvisi TED per «tine groupware» e «Metaways», assente da SILL, ACN e Developers Italia; solo stampa e materiale del produttore.
- **Group-Office (Intermesh)**: G6: 0 prove A/B. TED FT="group-office": 31 avvisi, tutti omonimi (16/12/2026).
- **Kopano**: G2: Tutti i repository misurati sono archiviati: la versione corrente non è sviluppata in pubblico. G3: 0 rilasci stabili negli ultimi 12 mesi; ultimo 2022-02-01 (kopanocore-8.7.25). G4: 0 contributori attivi in 12 mesi, 0 organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: None); ente: Kopano BV, offerta di supporto: nessuna. G5: Nessuna politica di sicurezza su GitHub né pagina o security.txt del produttore trovati. G6: 1 prove A/B; la più forte: Deutscher Bundestag; Office of Public Works (IE) (avvisi TED 265923-2018, 470938-2018, 383108-2017 (trovati con FT="kopano", non letti), A). Avvisi trovati ma non letti; il progetto è comunque fuori per i cancelli G2-G3 (repository archiviato dal 2022).
- **Horde Groupware**: G4: 13 contributori attivi in 12 mesi, 1 organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: 0.912); ente: Horde Project (comunità), offerta di supporto: nessuna. G5: Nessuna politica di sicurezza su GitHub né pagina o security.txt del produttore trovati. G6: 0 prove A/B. TED FT="horde groupware": 0 avvisi (16/12/2026).
- **Seafile**: G5: Nessuna politica di sicurezza nei repository haiwen, nessun security.txt trovato; le CVE sono pubblicate da terzi (usd AG, SySS) (ricerca del 16/12/2026). [da verificare con il produttore]
- **Euro-Office**: G6: 0 prove A/B. Prima versione stabile annunciata per il 09/06/2026; nessuna adozione da fonte A/B (la ricerca TED dà solo omonimi).
- **Apache OpenOffice**: G6: 1 prove A/B; la più forte: Comune di Agrinio (bando TED 98762-2020 (voce di una fornitura), A, 5 utenti). Ultima versione 4.1.16 del 10/11/2025 (C, openoffice.apache.org); i verbali ASF di febbraio 2025 indicano attività bassa. L'unica prova A è marginale: 5 postazioni.
- **Zulip**: G6: 0 prove A/B. Nessuna fonte A/B trovata: TED dà solo omonimi, assente da SILL e ACN. Ci sono istanze in università e al CNR, ma nessun atto.
- **Etherpad**: G4: 31 contributori attivi in 12 mesi, 1 organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: 0.146); ente: Etherpad Foundation (comunità), offerta di supporto: nessuna.
- **Stalwart (server di posta e collaborazione)**: G6: 0 prove A/B. Nessuna fonte A/B trovata: 0 avvisi TED, assente da SILL e ACN. Il finanziamento NLnet non è adozione.
- **mailcow dockerized**: G6: 0 prove A/B. Nessuna fonte A/B trovata: 0 avvisi TED, assente da SILL e ACN.
- **Mailu**: G6: 0 prove A/B. TED FT="mailu": 2.352 avvisi, omonimi (16/12/2026); nessuna fonte A/B.
- **Cyrus IMAP**: G4: 32 contributori attivi in 12 mesi, 1 organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: 0.127); ente: Fastmail Pty Ltd (con CMU), offerta di supporto: nessuna. G6: 0 prove A/B. Nessuna fonte A/B trovata: la ricerca TED dà solo omonimi, assente da SILL e ACN. Un caso del produttore Univention (Basilea) documenta un'uscita da Cyrus verso Dovecot.
- **LinShare**: G4: 0 contributori attivi in 12 mesi, 0 organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: None); ente: Linagora SA, offerta di supporto: https://linshare.app/. G5: Nessuna politica di sicurezza su GitHub né pagina o security.txt del produttore trovati. G6: 1 prove A/B; la più forte: DGITM (1 dichiarazione di uso) (SILL, voce LinShare (id 444), A). Una sola dichiarazione di un agente nel SILL; 0 avvisi TED.
- **Proton (Mail, Drive, Calendar, Docs)**: G0: Il codice dei server non è pubblico: si pubblicano solo le applicazioni client (https://proton.me/community/open-source, C). Non si può installare in proprio né riusare: fuori dal perimetro art. 68 «open source». G2: Server non pubblico. G6: 0 prove A/B. Non applicabile: il server di Proton non è open source, quindi non è un candidato da adottare in casa. Adozione non ricercata.

## 2. Misure principali

| Candidato | Rilasci 12m | Ultimo rilascio | Contributori 12m | Bus factor | Org ≥5% | Prima org (quota) | Org ignota | Scorecard | GHSA 24m | Best Practices | Issue 12m chiuse % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nextcloud Hub (Files, Talk, Groupware, Office) | 51 | 2026-12-10 | 302 | 7 | 3 | nextcloud (0,5) | 0,2 | 5,9 | 0 | passing | 58 |
| openDesk (ZenDiS) | 48 | 2026-12-09 | 33 | 1 | 2 | zendis (0,8) | 0,0 |  | None | – |  |
| La Suite numérique (DINUM) | 42 | 2026-12-16 | 138 | 4 | 3 | dinum (0,2) | 0,5 |  | 5 | – | 62 |
| Stack modulare tipo Schleswig-Holstein (LibreOffice + Thunderbird + Open-Xchange + Nextcloud + IAM) | n/d | | | | | | | | | | |
| Zextras Carbonio | 60 | 2026-12-15 | 21 | 3 | 1 | zextras (0,4) | 0,6 |  | 0 | – | 94 |
| ONLYOFFICE Workspace / DocSpace e Docs | 100 | 2026-11-27 | 31 | 4 | 1 | ascensio/onlyoffice (1,0) | 0,0 | 0,7 | 0 | – | 23 |
| Open-Xchange App Suite (+ Dovecot, OX Documents) | 4 | 2026-12-01 | 44 | 1 | 1 | open-xchange (1,0) | 0,0 |  | None | – |  |
| Zimbra Collaboration (edizione open source) | 10 | 2026-10-28 | 28 | 4 | 1 | synacor/zimbra (0,7) | 0,2 |  | 0 | – |  |
| Twake Workplace (Linagora) | 18 | 2026-12-16 | 47 | 4 | 2 | linagora (0,8) | 0,0 |  | 0 | – | 60 |
| BlueMind | n/d | | | | | | | | | | |
| grommunio | 12 | 2026-11-24 | 50 | 1 | 2 | grommunio (0,6) | 0,0 |  | 0 | – | 77 |
| Kolab (Apheleia IT) | 0 | 2025-09-21 | 2 | 1 | 2 | apheleia/kolab (0,6) | 0,0 |  | None | – |  |
| SOGo (Alinto) | 10 | 2026-11-24 | 13 | 1 | 0 | ei (0,0) | 0,9 |  | 0 | – |  |
| CryptPad | 8 | 2026-11-30 | 21 | 2 | 1 | xwiki (0,9) | 0,1 |  | 3 | – | 42 |
| EGroupware | 44 | 2026-12-14 | 14 | 1 | 1 | egroupware (1,0) | 0,0 |  | 47 | – |  |
| tine Groupware (Metaways) | 18 | 2026-12-03 | 17 | 3 | 1 | metaways (1,0) | 0,0 |  | 21 | – | 89 |
| Group-Office (Intermesh) | 58 | 2026-12-14 | 9 | 1 | 1 | intermesh (0,9) | 0,1 |  | 41 | passing | 46 |
| Kopano | 0 | 2022-02-01 | None | None | None | None () |  |  | 0 | – |  |
| Horde Groupware | 9 | 2026-12-15 | 13 | 1 | 1 | u-picardie (0,1) | 0,9 |  | 0 | – | 75 |
| Univention Corporate Server / Nubus | 4 | 2026-12-14 | 42 | 3 | 1 | univention (1,0) | 0,0 |  | 3 | – |  |
| ownCloud Infinite Scale | 19 | 2026-11-26 | 49 | 5 | 3 | owncloud (0,5) | 0,3 | 5,7 | 0 | – | 61 |
| Seafile | 1 | 2026-02-02 | 39 | 3 | 0 | bistu (0,0) | 1,0 | 5,7 | 1 | – | 72 |
| Collabora Online | 22 | 2026-11-21 | 109 | 6 | 1 | collabora (0,9) | 0,1 |  | 11 | – | 51 |
| LibreOffice | 57 | 2026-12-10 | 291 | 5 | 2 | collabora (0,3) | 0,5 | 3,7 | 0 | – |  |
| Euro-Office | 92 | 2026-11-13 | 108 | 4 | 4 | nextcloud (0,4) | 0,1 |  | 1 | – | 42 |
| Apache OpenOffice | 1 | 2026-12-02 | 18 | 2 | 2 | freebsd (0,2) | 0,8 | 4,8 | 0 | – |  |
| Rocket.Chat | 29 | 2026-12-04 | 96 | 5 | 1 | rocket.chat (0,8) | 0,2 | 8,5 | 24 | – | 34 |
| Mattermost | 34 | 2026-12-09 | 116 | 10 | 1 | mattermost (0,7) | 0,3 | 7,3 | 0 | – | 37 |
| Element / Matrix (Synapse, Element Web, Element Call) | 33 | 2026-12-15 | 161 | 5 | 4 | element (0,3) | 0,2 |  | 22 | – | 62 |
| Jitsi Meet | 8 | 2026-11-16 | 122 | 5 | 1 | 8x8 (0,6) | 0,3 | 6,2 | 1 | – | 82 |
| BigBlueButton | 35 | 2026-12-14 | 53 | 3 | 3 | blindside (0,3) | 0,4 |  | 48 | in_progress | 56 |
| Wire | 20 | 2026-12-14 | 55 | 2 | 2 | echooff (0,4) | 0,3 | 6,6 | 2 | – | 50 |
| Zulip | 16 | 2026-12-11 | 188 | 7 | 1 | kandra/zulip (0,8) | 0,2 | 8,1 | 36 | – | 53 |
| OpenProject | 60 | 2026-12-09 | 82 | 6 | 2 | openproject (0,6) | 0,2 | 6,9 | 100 | – |  |
| XWiki | 46 | 2026-12-15 | 67 | 3 | 2 | xwiki (0,8) | 0,0 | 5,6 | 68 | – |  |
| Grist | 15 | 2026-11-28 | 71 | 3 | 3 | mit (0,4) | 0,3 |  | 10 | – | 27 |
| Etherpad | 37 | 2026-12-14 | 31 | 1 | 1 | ether (0,8) | 0,1 |  | 36 | – | 97 |
| Stalwart (server di posta e collaborazione) | 46 | 2026-12-14 | 19 | 1 | 1 | stalwart (0,9) | 0,0 | 4,8 | 17 | – | 99 |
| mailcow dockerized | 17 | 2026-11-19 | 39 | 1 | 1 | tinc/mailcow (0,1) | 0,9 | 5,9 | 19 | – | 70 |
| Mailu | 34 | 2026-12-10 | 32 | 1 | 4 | matta (0,6) | 0,1 | 6,3 | 25 | – | 94 |
| Dovecot | 3 | 2026-08-28 | 43 | 1 | 1 | open-xchange (1,0) | 0,0 | 6,2 | 0 | – |  |
| Cyrus IMAP | 8 | 2026-11-17 | 32 | 2 | 1 | fastmail (0,8) | 0,1 | 6,3 | 25 | – | 62 |
| Thunderbird (desktop) | 69 | 2026-12-08 | 90 | 6 | 2 | mozilla (0,5) | 0,2 |  | 0 | – | 29 |
| Keycloak | 23 | 2026-12-15 | 369 | 12 | 1 | red hat/ibm (0,7) | 0,2 | 9,3 | 34 | passing | 72 |
| LinShare | 2 | 2026-08-26 | None | None | None | None () |  |  | 2 | – | 0 |
| Proton (Mail, Drive, Calendar, Docs) | 1 | 2026-06-08 | 127 | 5 | 2 | protontech (0,3) | 0,5 |  | 0 | – | 19 |

## 3. Classifica delle suite e degli insiemi integrati che superano i cancelli

| Posto | Alternativa | Tipo | P1 (20) | P2 (10) | P3 (15) | P4 (10) | P5 (10) | P6 (10) | P7 (10) | P8 (5) | P9 (5) | P10 (5) | **Totale** | Pesi uguali | Posto min–max (sensibilità) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nextcloud Hub (Files, Talk, Groupware, Office) | suite | 3,8 | 5,0 | 4,0 | 4,0 | 3,7 | 4,0 | 4,0 | 4,0 | 5,0 | 4,0 | **81,4** | 82,9 | 1–2 |
| 2 | openDesk (ZenDiS) | integrata | 5,0 | 4,5 | 2,6 | 5,0 | 3,0 | 4,0 | 4,0 | 5,0 | 3,0 | 4,0 | **80,9** | 80,3 | 1–2 |
| 3 | Stack modulare tipo Schleswig-Holstein (LibreOffice + Thunderbird + Open-Xchange + Nextcloud + IAM) | integrata | 4,5 | 4,5 | 3,0 | 4,0 | 3,1 | 5,0 | 4,0 | 5,0 | 4,0 | 3,0 | **80,3** | 80,3 | 3–3 |
| 4 | La Suite numérique (DINUM) | suite | 4,0 | 4,0 | 2,8 | 4,0 | 3,0 | 5,0 | 5,0 | 5,0 | 1,0 | 2,5 | **74,8** | 72,5 | 4–4 |
| 5 | Twake Workplace (Linagora) | suite | 4,8 | 5,0 | 2,5 | 3,0 | 2,0 | 3,0 | 4,0 | 4,0 | 2,0 | 1,5 | **68,0** | 63,5 | 5–6 |
| 6 | Open-Xchange App Suite (+ Dovecot, OX Documents) | suite | 4,0 | 3,5 | 1,0 | 4,0 | 3,0 | 5,0 | 3,0 | 4,0 | 3,0 | 4,0 | **67,0** | 69,0 | 5–6 |
| 7 | ONLYOFFICE Workspace / DocSpace e Docs | suite | 3,8 | 5,0 | 1,5 | 3,0 | 1,1 | 3,5 | 3,0 | 3,0 | 4,0 | 3,5 | **61,3** | 62,8 | 7–7 |
| 8 | EGroupware | suite | 3,5 | 5,0 | 0,5 | 2,0 | 3,0 | 3,0 | 3,0 | 4,0 | 2,0 | 1,5 | **55,0** | 55,0 | 8–8 |
| 9 | Zimbra Collaboration (edizione open source) | suite | 2,5 | 4,5 | 1,5 | 2,0 | 3,0 | 3,5 | 2,0 | 1,0 | 5,0 | 2,0 | **52,5** | 54,0 | 9–9 |

## 4. Componenti da combinare (superano i cancelli)

| Posto | Componente | Totale | Blocchi coperti |
|---|---|---|---|
| 1 | LibreOffice | 72,0 | blocchi posta 0, collab 0, ufficio 1, file 0, identita 0 |
| 2 | Element / Matrix (Synapse, Element Web, Element Call) | 69,5 | blocchi posta 0, collab 1, ufficio 0, file 0, identita 0 |
| 3 | Keycloak | 66,7 | blocchi posta 0, collab 0, ufficio 0, file 0, identita 1 |
| 4 | Thunderbird (desktop) | 63,0 | blocchi posta 0.5, collab 0, ufficio 0, file 0, identita 0 |
| 5 | Collabora Online | 62,0 | blocchi posta 0, collab 0, ufficio 1, file 0, identita 0 |
| 6 | BigBlueButton | 61,0 | blocchi posta 0, collab 0.5, ufficio 0, file 0, identita 0 |
| 7 | OpenProject | 59,3 | blocchi posta 0, collab 0, ufficio 0, file 0, identita 0 |
| 8 | XWiki | 59,2 | blocchi posta 0, collab 0, ufficio 0, file 0.5, identita 0 |
| 9 | ownCloud Infinite Scale | 57,3 | blocchi posta 0, collab 0, ufficio 0.5, file 1, identita 0.5 |
| 10 | Univention Corporate Server / Nubus | 57,0 | blocchi posta 0, collab 0, ufficio 0, file 0, identita 1 |
| 11 | Jitsi Meet | 57,0 | blocchi posta 0, collab 0.5, ufficio 0, file 0, identita 0 |
| 12 | Wire | 56,4 | blocchi posta 0, collab 1, ufficio 0, file 0, identita 0 |
| 13 | Rocket.Chat | 55,4 | blocchi posta 0, collab 1, ufficio 0, file 0, identita 0 |
| 14 | Mattermost | 55,4 | blocchi posta 0, collab 1, ufficio 0, file 0, identita 0 |
| 15 | Dovecot | 53,5 | blocchi posta 0.5, collab 0, ufficio 0, file 0, identita 0 |
| 16 | Grist | 51,5 | blocchi posta 0, collab 0, ufficio 0.5, file 0, identita 0 |
| 17 | SOGo (Alinto) | 47,8 | blocchi posta 0.5, collab 0, ufficio 0, file 0, identita 0.5 |

## 5. Prova di sensibilità

| Scenario | Entrano nelle prime 12 | Escono dalle prime 12 |
|---|---|---|
| pesi uguali | – | – |
| P1 +20% | – | – |
| P1 -20% | – | – |
| P2 +20% | – | – |
| P2 -20% | – | – |
| P3 +20% | – | – |
| P3 -20% | – | – |
| P4 +20% | – | – |
| P4 -20% | – | – |
| P5 +20% | – | – |
| P5 -20% | – | – |
| P6 +20% | – | – |
| P6 -20% | – | – |
| P7 +20% | – | – |
| P7 -20% | – | – |
| P8 +20% | – | – |
| P8 -20% | – | – |
| P9 +20% | – | – |
| P9 -20% | – | – |
| P10 +20% | – | – |
| P10 -20% | – | – |

## 6. Le 10 alternative attuali alla prova dei cancelli

| Alternativa | Supera i cancelli | Cancelli falliti | Posto nella nuova classifica |
|---|---|---|---|
| Nextcloud Hub (Files, Talk, Groupware, Office) | sì | – | 1 |
| Stack modulare tipo Schleswig-Holstein (LibreOffice + Thunderbird + Open-Xchange + Nextcloud + IAM) | sì | – | 3 |
| openDesk (ZenDiS) | sì | – | 2 |
| Zextras Carbonio | **no** | G5 | – |
| La Suite numérique (DINUM) | sì | – | 4 |
| ONLYOFFICE Workspace / DocSpace e Docs | sì | – | 7 |
| Open-Xchange App Suite (+ Dovecot, OX Documents) | sì | – | 6 |
| Zimbra Collaboration (edizione open source) | sì | – | 9 |
| Twake Workplace (Linagora) | sì | – | 5 |
| BlueMind | **no** | G2, G3, G4, G5 | – |

## 7. Fuori per un solo cancello: punteggio indicativo

Solo per informazione: questi candidati **non** entrano in classifica. Il punteggio mostra dove starebbero se il cancello mancato venisse sanato (es. pubblicando una politica di sicurezza o trovando un atto di adozione).

| Candidato | Tipo | Cancello mancato | Punteggio indicativo |
|---|---|---|---|
| grommunio | suite | G6 | 60,5 |
| Zextras Carbonio | suite | G5 | 59,2 |
| CryptPad | componente | G6 | 56,2 |
| Zulip | componente | G6 | 53,2 |
| mailcow dockerized | componente | G6 | 49,1 |
| tine Groupware (Metaways) | suite | G6 | 47,5 |
| Euro-Office | componente | G6 | 46,5 |
| Mailu | componente | G6 | 45,5 |
| Etherpad | componente | G4 | 45,0 |
| Apache OpenOffice | componente | G6 | 44,9 |
| Seafile | componente | G5 | 44,5 |
| Group-Office (Intermesh) | suite | G6 | 42,5 |
| Stalwart (server di posta e collaborazione) | componente | G6 | 40,9 |

## 8. Effetto del cancello proposto G7 (non applicato)

G7 = nessuna funzione del nucleo dei requisiti solo nell'edizione proprietaria (metodo.md § 2). Stima con la regola P7 ≤ 2 (open core con funzioni essenziali chiuse), da confermare requisito per requisito:

- uscirebbero: Zimbra Collaboration (edizione open source), Rocket.Chat, Mattermost.
