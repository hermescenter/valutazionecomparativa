---
title: Registro attività
description: "Registro attività di Valutazione Comparativa: che cosa è cambiato ogni giorno nel progetto (base dati, crawler, requisiti, skill, cruscotto, sito), sintetizzato dai commit del repository. Gli stessi aggiornamenti arrivano nel gruppo Telegram."
---

# Registro attività

Che cosa è cambiato nel progetto, giorno per giorno. Le voci sono sintesi dei [commit del repository]({{ site.repo }}/commits/main) scritte da un modello linguistico; i link li aggiunge il programma, non il modello. Gli stessi aggiornamenti arrivano nel [gruppo Telegram]({{ site.telegram }}): le novità importanti appena succedono, il riepilogo del giorno prima alle 8:30, quello della settimana il lunedì. Codice: [strumenti/registro]({{ site.repo }}/tree/main/strumenti/registro), lo stesso formato del registro dell'[Osservatorio Nazionale Sovranità Digitale](https://osservatorio.mxmap.it/registro/). Dal 12/12/2026 le stesse voci compaiono anche nel registro dell'Osservatorio e nel suo canale Telegram [@osservatoriops](https://t.me/osservatoriops).

{% comment %}site.data.registro.giorni è un hash (un file per giorno): «sort» non lo ordina, si ordinano le chiavi{% endcomment %}{% assign chiavi = "" %}{% for c in site.data.registro.giorni %}{% assign chiavi = chiavi | append: c[0] | append: "," %}{% endfor %}{% assign chiavi = chiavi | split: "," | sort | reverse %}
{% for k in chiavi %}{% assign d = site.data.registro.giorni[k] %}
<h2 id="g-{{ d.data }}">{{ d.data | date: "%d/%m/%Y" }}</h2>
{% for s in site.data.registro.settimane %}{% if s[1].al == d.data %}<p id="s-{{ s[1].settimana }}"><strong>Settimana {{ s[1].dal | date: "%d/%m" }}–{{ s[1].al | date: "%d/%m" }}: {{ s[1].titolo.it }}.</strong> {{ s[1].sintesi.it }}</p>{% endif %}{% endfor %}
{% if d.kpi %}<p class="small text-muted">Base dati: {{ d.kpi.valutazioni }} valutazioni · {{ d.kpi.candidati }} candidati · {{ d.kpi.schede }} schede LLM</p>{% endif %}
<ul>
{% for v in d.voci %}<li id="{{ v.id }}"><strong>{{ v.titolo.it }}</strong>{% if v.rilevante %} ★{% endif %} <span class="small text-muted">({{ v.tipo }})</span><br>{{ v.sintesi.it }}{% for u in v.link %} · <a href="{{ u }}">{{ u | remove: "https://" | truncate: 50 }}</a>{% endfor %}{% for i in v.issue %}{% assign n = i | split: "#" %} · <a href="{{ site.repo }}/issues/{{ n[1] }}">#{{ n[1] }}</a>{% endfor %}{% if v.commit.size > 0 %}{% assign c = v.commit | last | split: "@" %} · <a href="https://github.com/{{ c[0] }}/commit/{{ c[1] }}">commit</a>{% endif %}</li>
{% endfor %}
</ul>
{% endfor %}
