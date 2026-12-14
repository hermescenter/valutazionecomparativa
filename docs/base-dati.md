---
title: Base dati delle valutazioni comparative
description: "Base dati aperta dei documenti di valutazione comparativa del software (art. 68 CAD) pubblicati dalle pubbliche amministrazioni italiane: raccolta automatica, classificazione e dati scaricabili."
---

# Base dati delle valutazioni comparative

{% assign d = site.data.documenti %}
Documenti di valutazione comparativa del software (art. 68 CAD) **pubblicati dalle pubbliche amministrazioni**, raccolti dal nostro [crawler](crawler.html) a partire da ricerche sul web, da piste proposte da un [pannello di modelli linguistici]({{ site.repo }}/tree/main/strumenti/pannello_llm) (ognuna verificata aprendo il documento) e da segnalazioni. I dati sono aperti (CC BY-SA 4.0): [CSV]({{ site.repo }}/blob/main/dati/export/documenti.csv) · [JSON]({{ site.repo }}/blob/main/dati/export/documenti.json).

{% if d %}**Aggiornato:** {{ d.aggiornato | slice: 0, 10 }} · semi esaminati: {{ d.semi }} · valutazioni riconosciute: {{ d.conteggi.valutazione_comparativa | default: 0 }} · candidati da rivedere: {{ d.conteggi.candidato | default: 0 }} · segnalati ma non scaricati: {% assign ns = d.documenti | where: 'classe', 'segnalato_non_scaricato' %}{{ ns | size }}

> La classificazione è **automatica e preliminare**: ogni scheda va ancora rivista. Una valutazione che non compare qui non è per forza assente: la raccolta è appena iniziata. Segnalateci i documenti che conoscete con un [ticket]({{ site.repo }}/issues).

Per i documenti già analizzati, la colonna «analisi LLM» porta alla scheda nel [cruscotto](cruscotto.html), con le tre risposte (completezza, conformità formale, merito) e la qualità di ogni requisito.

| ente | documento | data | scelta probabile | classe | analisi LLM |
|---|---|---|---|---|---|
{% assign docs = d.documenti | sort: "ente" %}{% for x in docs %}{% assign e = site.data.esiti[x.sha256] %}| {{ x.ente | default: "—" }} | [{{ x.titolo | default: "documento" | truncate: 70 }}]({{ x.url }}) | {{ x.data_documento }} | {{ x.esito | replace: "_", " " }} | {% if x.classe == "valutazione_comparativa" %}valutazione{% elsif x.classe == "segnalato_non_scaricato" %}segnalato, non scaricato{% else %}da rivedere{% endif %}{% if x.accesso %} · <abbr title="il sito rifiuta il crawler dal server: scaricato con un browser vero{% if x.accesso == 'casa' %} da una connessione residenziale{% endif %}">scaricato {% if x.accesso == 'casa' %}da connessione residenziale{% else %}con browser{% endif %}</abbr>{% endif %}{% if x.robots_vieta == 1 %} · <abbr title="il robots.txt del sito esclude il documento dai motori di ricerca (art. 9 d.lgs. 33/2013)">robots.txt lo esclude</abbr>{% endif %} | {% if e %}[{% if e.conformita_formale == "non_determinabile" %}{{ e.completezza | replace: "_", " " }}{% else %}formale: {{ e.conformita_formale | replace: "_", " " }} · merito {{ e.merito }}{% endif %}](cruscotto.html#d={{ x.sha256 | slice: 0, 12 }}){% else %}—{% endif %} |
{% endfor %}
{% else %}La raccolta è in corso: i primi documenti compariranno qui a breve.{% endif %}

**Segnalato, non scaricato:** documento trovato con ricerche sul web o segnalato, ma che il crawler non ha potuto scaricare nemmeno con un browser vero e da una connessione residenziale; i metadati vengono dalla ricerca e non sono verificati dal crawler. I documenti esclusi solo da `robots.txt` invece si scaricano: per l'[art. 9 del d.lgs. 33/2013](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art9) l'«Amministrazione trasparente» deve restare aperta ai motori di ricerca.

## Acquisti di software con il loro atto

Dal 14/12/2026 raccogliamo anche un **corpo di acquisti di software** (CIG con categoria, fornitore e l'atto che lo decide), per misurare quanti atti citano l'art. 68 del CAD o una valutazione comparativa: [primi numeri](numeri.html), dati in [corpo.csv]({{ site.repo }}/blob/main/dati/export/corpo.csv). I documenti della base dati che citano un CIG sono collegati ai dati di ANAC (fonte `base_dati` nel CSV).

## Che cosa raccogliamo

Per ogni documento: ente, titolo, data, tipo (valutazione autonoma, determina che la contiene, allegato), oggetto del software, soluzione scelta ed esito (riuso, open source, proprietario, cloud), CIG, fornitori citati, impronta sha256 del file e indirizzo di origine. I file originali restano nell'archivio del progetto; pubblichiamo metadati e link.

Il metodo e i [requisiti](requisiti.html) con cui valutiamo i documenti sono pubblici.
