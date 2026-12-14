---
title: Approfondimenti
description: "Elenco pubblico di letture, strumenti, progetti, comunità, corsi e persone che parlano di valutazione comparativa del software nella PA (art. 68 CAD): articoli, studi, slide, webinar, progetti su GitHub. Letture di terzi, non fonti normative."
---

# Approfondimenti

Chi parla di valutazione comparativa del software nella pubblica amministrazione (art. 68 del CAD): articoli, studi, slide, webinar, corsi, progetti e comunità. L'elenco serve a chi vuole approfondire e a trovare persone con cui collaborare.

<div class="vc-avviso" role="note">
<p><strong>Sono letture di terzi, non fonti normative.</strong> Non sono controllate da noi nel merito e possono essere superate da norme più recenti. Per le norme e le Linee guida vedi <a href="{{ '/ricerca/fonti.html' | relative_url }}">Fonti e norme</a>; per i requisiti che applichiamo vedi <a href="{{ '/requisiti.html' | relative_url }}">Requisiti</a>.</p>
</div>

{% assign a = site.data.approfondimenti %}
<p class="small text-muted">Aggiornato il {{ a.aggiornato | date: "%d/%m/%Y" }} · {{ a.voci.size }} voci · ogni pagina è stata aperta per verificarla, salvo dove indicato · segnala una voce mancante con un <a href="{{ site.repo }}/issues/new">ticket</a> · contatti in corso: <a href="{{ site.repo }}/issues/58">#58</a></p>

{% assign gruppi = "progetti|Strumenti, progetti, comunità e materiale istituzionale,articoli|Articoli, studi, slide e video,persone|Persone, corsi, webinar e post" | split: "," %}
{% for g in gruppi %}{% assign gg = g | split: "|" %}
<h2 id="{{ gg[0] }}">{{ gg[1] }}</h2>
{% assign voci = a.voci | where: "gruppo", gg[0] | sort: "data" | reverse %}
<ul class="vc-approfondimenti">
{% for v in voci %}<li><a href="{{ v.url }}">{{ v.titolo }}</a>{% if v.autore != "" %} — {{ v.autore }}{% endif %}{% if v.organizzazione != "" %} ({{ v.organizzazione }}){% endif %}{% if v.data != "" %}, {{ v.data }}{% endif %} <span class="small text-muted">· {{ v.tipo | replace: "_", " " }}{% if v.verificato == false %} · non verificato{% endif %}</span>{% if v.sintesi != "" %}<br><span class="small">{{ v.sintesi }}</span>{% endif %}</li>
{% endfor %}</ul>
{% endfor %}
