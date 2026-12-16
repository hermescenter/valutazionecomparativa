# Gate «adozione reale»: note di ricerca (16/12/2026)

Risultati in `adozione.yaml`. Copie locali e risultati grezzi in `lavoro/riferimenti/kb/pdf/selezione-adozione/`, chiamata `SA/` nello YAML.

## Ricerche fatte

**TED, API v3** (`api.ted.europa.eu/v3/notices/search`, 6 secondi tra le chiamate). File `ted-*.json`, riepiloghi in `ted-riepilogo.txt` e `ted-esatto-riepilogo.txt`.

- **Ricerca `FT~"..."`.** Il testo libero è approssimato e dà molti omonimi. Conteggi:
  - Mattermost 6, Rocket.Chat 0, grommunio 0, «tine groupware» 0, Metaways 0, EGroupware 1;
  - SOGo 922 (omonimi), CryptPad 0, Seafile 11, ownCloud 138, «Infinite Scale» 0;
  - «Element Matrix» 3 (omonimi), «Matrix messenger» 1, Jitsi 439 (omonimi);
  - BigBlueButton 13, OpenProject 27, XWiki 6, Univention 26, Nubus 14 (omonimi), openDesk 6;
  - «La Suite numérique» 2, Stalwart 0, «Wire messenger» 0, Zulip 3 (omonimi), mailcow 0, Grist 234 (omonimi);
  - Etherpad 2, Keycloak 195, LinShare 0, Twake 0, Dovecot 21, «Cyrus IMAP» 0;
  - Open-Xchange 3, «OX App Suite» 0, Zimbra 211, Collabora 158, LibreOffice 109;
  - «Apache OpenOffice» 2, Nextcloud 162, Euro-Office 267 (omonimi).
- **Ricerca esatta `FT="..."`.** Conteggi:
  - Jitsi 97, RocketChat 22, «Rocket.Chat» 0, BundesMessenger 4, Tchap 4;
  - CryptPad 0, Seafile 11, ownCloud 138, Zulip 3, Grist 4;
  - SOGo 15 (omonimi), Stalwart 0, mailcow 0, Cyrus 52 (omonimi), LinShare 0;
  - grommunio 0, Etherpad 2, XWiki 6, «Wire Bund» 1 (Stackfield, non Wire);
  - «Collabora Online» 3, OpenOffice 206 (omonimi), Euro-Office 62 (omonimi).
- **Avvisi letti (31).** PDF scaricati con sha256 nello YAML. Tra questi: 408395-2026 e 863795-2026 (Mattermost), 777311-2026 (OpenProject), 636215-2026 (OX e UCS Brandeburgo), 778515-2024 (UCS@school M-V), 446931-2021 (Tchap), 861338-2026 (Rocket.Chat), 712679-2023 (EOSC).

**SILL** (catalogo interministeriale francese).
- Il JSON completo è su data.gouv.fr, risorsa `512239b3-…`, dataset aggiornato il 15/12/2026. Copia `sill-full.json`, 672 voci.
- Il campo `userAndReferentCountByOrganization` dà le organizzazioni che **dichiarano** uso o referenza. Estratto per i candidati in `sill-estratto.json`.
- Il JSON compatto `code.gouv.fr/data/sill.json` non ha gli utilizzatori.
- Assenti dal SILL: grommunio, tine, EGroupware, CryptPad, Etherpad, Stalwart, Zulip, mailcow, Cyrus, Univention, Wire, Euro-Office, Apache OpenOffice.

**Developers Italia.** Scaricate 614 voci da `api.developers.italia.it/v1/software`. Ci sono LibreOffice, Nextcloud e OpenProject (copie in `italia-software`), tutte **senza `usedBy`**. Nessuna prova di adozione.

**Catalogo ACN** (`acn_schede.csv`). Trovati Element/Matrix SA-7871 e BigBlueButton SA-7836, entrambi Continuity, livello 1, 16/09/2026. Nessuna scheda per gli altri candidati nuovi. Una scheda è un'offerta qualificata, non un'adozione.

**Atti parlamentari letti**
- Bundestag, Drucksache 20/12836 (Wire Bund e BwMessenger per autorità).
- Landtag NRW, Drucksache 17/10116 (videoconferenze per postazioni).
- Assemblée nationale, resoconto n. 25 del 14/04/2026 (audizione DINUM).

**Ricerche web.** Per grommunio, tine, CryptPad, SOGo, Rocket.Chat, Stalwart, Zulip, mailcow, Cyrus, Seafile, oCIS, Euro-Office, Apache OpenOffice, BwMessenger, Jitsi e il BSI per Wire. Sono servite solo a trovare le fonti primarie.

## Esiti in breve

- **Gate non superato** (nessuna fonte A/B): grommunio, tine, CryptPad, Stalwart, Zulip, mailcow, Cyrus, Euro-Office, Proton (non applicabile: server chiuso).
- **Incerto:** Apache OpenOffice (5 postazioni, progetto poco attivo), LinShare (una sola dichiarazione SILL).
- **Superato ma con prova debole:**
  - EGroupware: usato come strumento per gli incidenti, Junta de Castilla y León, 2017;
  - Etherpad: una fondazione politica;
  - SOGo e Grist: solo il SILL;
  - Seafile e XWiki: casi piccoli;
  - Keycloak: SILL e requisiti di gara.

## Lacune e cose da verificare

- **La Suite.** Il dato «500 000 agents» resta C. Da verificare su Légifrance:
  - la circolare del Primo ministro del 25/07/2025 su Tchap;
  - la circolare di inizio 2026 sugli acquisti digitali;
  - il decreto del 27/11/2026 (ARIANE).
  - Cour des comptes non cercata.
- **Wire.** L'approvazione VS-NfD del BSI risulta solo dal blog del produttore. Va controllata sulla lista BSI dei prodotti approvati.
- **BwMessenger e NATO.** Nessun numero di utenti da fonte A. NATO non trovata.
- **oCIS.** Che EOSC usi oCIS lo dice solo ownCloud. Sciebo e CERNBox non verificati.
- **Mattermost e Rocket.Chat.** Gli acquisti trovati sono licenze delle edizioni commerciali (open core).
- **Rocket.Chat.** L'esito del lotto 14 delle dogane bulgare non è nell'avviso letto.
- **XWiki.** Esito della gara ITZBund per il wiki (TED 606506-2026, lotto 5) non ancora pubblicato. Da riprendere.
- **openDesk.** Avvisi TED 2026 di DVZ M-V, Bundesbank e Turingia trovati ma non letti.
- **Zimbra in Francia.** Molte gare 2017-2020 su TED (Renater, SHOM, SDIS, Saint-Brieuc), non lette.
- **Altri portali non coperti:** BOAMP, service.bund.de e i portali dei Länder sotto soglia, auftrag.at (grommunio), albi pretori italiani.
