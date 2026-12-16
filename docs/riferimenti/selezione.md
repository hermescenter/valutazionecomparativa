---
title: "Selezione delle alternative open source: metodo e registro"
description: "Come si scelgono le alternative open source a Microsoft 365 per i documenti di riferimento: cancelli di esclusione e criteri con pesi dai modelli riconosciuti (Linee guida AgID, QSOS, OpenBRR, OSMM, CHAOSS, OpenSSF), misure riproducibili sui repository, registro di ogni scelta."
last_modified_at: 2026-12-16
---
{% assign s = site.data.selezione %}
# Selezione delle alternative open source: metodo e registro

Stato al **{{ s.data | date: "%d/%m/%Y" }}**: **{{ s.n_candidati }} candidati misurati**, **{{ s.n_superano }}** superano tutti i cancelli, **{{ s.n_voci_registro }} voci di registro**. Proposta in revisione ([#85]({{ site.repo }}/issues/85)); serve al [documento su Microsoft 365]({{ '/riferimenti/microsoft-365.html' | relative_url }}).

Le alternative non si scelgono perché un bando le ha comprate. Si scelgono con i criteri propri della **selezione del software open source**: chi le sviluppa e le mantiene, quanto è viva la comunità, come si gestiscono le vulnerabilità, chi le usa davvero, quanto è aperta la licenza. Il metodo mette insieme i modelli riconosciuti e lo applica in modo ripetibile: ogni misura ha la sua data e il comando che la rifà, ogni decisione è scritta nel registro.

## Da dove viene il metodo

- **Linee guida AgID** su acquisizione e riuso del software, Fase 2.2 «Valutazione soluzioni riusabili per la PA» (§ 2.5.2): sette parametri di qualità, senza pesi né soglie (A).
- **QSOS**, **OpenBRR**, **OSMM** (Capgemini e Navica), **SQO-OSS** e le revisioni scientifiche dei modelli di valutazione (B).
- **CHAOSS** (salute delle comunità), **OpenSSF Scorecard** e **Best Practices** (sicurezza del ciclo di sviluppo), **ISO/IEC 25010** (qualità del software).
- Esperienze pubbliche: ANSSI, openCoDE, il catalogo SILL dello Stato francese; obblighi del Cyber Resilience Act.

Il testo completo, con le 28 fonti lette sull'originale, è in [`metodo.md`]({{ site.repo }}/blob/main/dati/riferimenti/selezione/metodo.md).

## Cancelli di esclusione (fissati prima dei punteggi)

Chi non supera anche un solo cancello resta fuori, qualunque sia il punteggio.

| cancello | regola |
|---|---|
{% for c in s.cancelli %}| **{{ c[0] }}** | {{ c[1] }} |
{% endfor %}

Per openDesk e per lo stack tipo Schleswig-Holstein deve superarli ogni componente essenziale.

## Criteri con punteggio

Ogni criterio vale da 0 a 5; il totale va da 0 a 100.

| criterio | peso |
|---|---|
{% for p in s.pesi %}| {{ s.nomi_criteri[p[0]] }} | {{ p[1] }} |
{% endfor %}

**Misure riproducibili** (16/12/2026): attività del codice e contributori negli ultimi 12 mesi, organizzazioni dei contributori, *bus factor*, rilasci, OpenSSF Scorecard dove esiste, politica di sicurezza, adozione documentata da fonti A o B. Script: [`misura.py`]({{ site.repo }}/blob/main/dati/riferimenti/selezione/misura.py) e [`valuta.py`]({{ site.repo }}/blob/main/dati/riferimenti/selezione/valuta.py).

## Risultato

### Suite e insiemi integrati che superano tutti i cancelli

| posto | alternativa | punteggio | con pesi uguali | posto con pesi ±20% |
|---|---|---|---|---|
{% for x in s.suite %}| {{ x.posto }} | {{ x.nome }} | **{{ x.totale }}** | {{ x.pesi_uguali }} | {{ x.posto_min_max | join: "–" }} |
{% endfor %}

**Solo nove suite superano tutti i cancelli, non dodici.** I posti mancanti non si riempiono con progetti che non superano un cancello: è proprio ciò che il metodo deve impedire.

### Componenti da combinare

Non sono suite, ma pezzi solidi con cui si costruisce un'alternativa: {% for x in s.componenti %}{{ x.nome }} ({{ x.totale }}){% unless forloop.last %}, {% endunless %}{% endfor %}.

### Esclusi da un cancello

| candidato | cancelli non superati |
|---|---|
{% for x in s.esclusi %}| {{ x.nome }} | {{ x.cancelli_falliti | join: ", " }} |
{% endfor %}

Due delle dieci alternative del documento su Microsoft 365 non superano i cancelli: **Zextras Carbonio** (G5: nessuna politica di sicurezza pubblicata; con la politica avrebbe 59,2) e **BlueMind** (G2–G5: il codice corrente sta su una piattaforma che richiede l'accesso, quindi non si può misurare). **EGroupware** supera i cancelli ed entra tra le nove.

## Incertezze e prossimi passi

- Alcune misure dipendono da copie del codice senza etichette di rilascio (Open-Xchange, Thunderbird): i rilasci vengono dalle note ufficiali del produttore.
- Le organizzazioni dei contributori si deducono da indirizzi e profili.
- I punteggi «manuali» (copertura, licenza, governance, supporto, accessibilità) vanno rivisti da due persone indipendenti.
- Proposta non ancora applicata: un cancello **G7** «nessuna funzione del nucleo solo nell'edizione a pagamento» (Linee guida AgID, QSOS). Toglierebbe anche Zimbra.

Registro completo: [`registro.md`]({{ site.repo }}/blob/main/dati/riferimenti/selezione/registro.md) e [`registro.yaml`]({{ site.repo }}/blob/main/dati/riferimenti/selezione/registro.yaml).
