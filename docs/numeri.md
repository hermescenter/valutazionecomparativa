---
title: Primi numeri sugli acquisti di software
description: "Quanti atti di acquisto di software delle pubbliche amministrazioni italiane citano l'art. 68 del CAD o una valutazione comparativa: corpo di atti collegati al CIG, per categoria, tipo di ente, area e fornitore, con metodo e limiti."
---

# Primi numeri sugli acquisti di software

{% assign c = site.data.corpo %}
Quante pubbliche amministrazioni, quando comprano software, **citano nell'atto l'art. 68 del CAD** ([d.lgs. 82/2005](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68)) o una **valutazione comparativa**? Per rispondere costruiamo un corpo di acquisti di software, ciascuno con il suo **CIG** e l'**atto** che lo decide (determina, delibera, decreto). Lavoro in corso: ticket [#53]({{ site.repo }}/issues/53).

{% if c %}
**Dati al {{ c.aggiornato | date: "%d/%m/%Y" }}.** CIG nel corpo: {{ c.cig_nel_corpo }}; CIG con l'atto trovato (l'atto cita il CIG): {{ c.cig_con_atto_tutte_le_fonti }}, di cui **{{ c.cig_con_atto }} nel campione stratificato**. I numeri qui sotto valgono **solo per il campione**: le altre fonti non sono casuali (tabella in fondo). Dati aperti (CC BY-SA 4.0): [corpo.csv]({{ site.repo }}/blob/main/dati/export/corpo.csv).

| negli atti trovati | CIG | % |
|---|---:|---:|
| citano l'art. 68 del CAD | {{ c.segnali.art68.n }} | {{ c.segnali.art68.pct }} |
| parlano di «valutazione comparativa» (del software) | {{ c.segnali.valutazione_comparativa.n }} | {{ c.segnali.valutazione_comparativa.pct }} |
| almeno una delle due | {{ c.art68_o_valutazione.n }} | {{ c.art68_o_valutazione.pct }} |
| citano Developers Italia, il catalogo o il riuso del software | {{ c.segnali.riuso_catalogo.n }} | {{ c.segnali.riuso_catalogo.pct }} |
| citano il comma 1-ter o l'«impossibilità» di riuso e open source | {{ c.segnali.comma_1ter.n }} | {{ c.segnali.comma_1ter.pct }} |
| citano software libero o open source | {{ c.segnali.open_source.n }} | {{ c.segnali.open_source.pct }} |

## Per categoria di software

| categoria | atti | art. 68 % | valutazione comparativa % | riuso / catalogo % | open source % |
|---|---:|---:|---:|---:|---:|
{% for r in c.per_categoria %}| {{ r.voce }} | {{ r.atti }} | {{ r.art68_pct }} | {{ r.valutazione_comparativa_pct }} | {{ r.riuso_catalogo_pct }} | {{ r.open_source_pct }} |
{% endfor %}

## Per tipo di acquisto

| classe (CPV) | atti | art. 68 % | valutazione comparativa % | riuso / catalogo % | open source % |
|---|---:|---:|---:|---:|---:|
{% for r in c.per_classe %}| {{ r.voce }} | {{ r.atti }} | {{ r.art68_pct }} | {{ r.valutazione_comparativa_pct }} | {{ r.riuso_catalogo_pct }} | {{ r.open_source_pct }} |
{% endfor %}

## Per tipo di ente e per area

| tipo di ente | atti | art. 68 % | valutazione comparativa % |
|---|---:|---:|---:|
{% for r in c.per_tipo_ente %}| {{ r.voce }} | {{ r.atti }} | {{ r.art68_pct }} | {{ r.valutazione_comparativa_pct }} |
{% endfor %}

| area | atti | art. 68 % | valutazione comparativa % |
|---|---:|---:|---:|
{% for r in c.per_area %}| {{ r.voce }} | {{ r.atti }} | {{ r.art68_pct }} | {{ r.valutazione_comparativa_pct }} |
{% endfor %}

## Fornitori con più atti

| fornitore (aggiudicatario BDNCP) | atti | art. 68 % | valutazione comparativa % |
|---|---:|---:|---:|
{% for r in c.per_fornitore %}| {{ r.voce }} | {{ r.atti }} | {{ r.art68_pct }} | {{ r.valutazione_comparativa_pct }} |
{% endfor %}

## Per fonte (tutti gli atti trovati)

| fonte | atti | art. 68 % | valutazione comparativa % |
|---|---:|---:|---:|
{% for r in c.per_fonte %}| {{ r.voce }} | {{ r.atti }} | {{ r.art68_pct }} | {{ r.valutazione_comparativa_pct }} |
{% endfor %}

I documenti della base dati sono stati raccolti proprio perché parlano di valutazione comparativa: per questo non entrano nei numeri del campione.

## Recupero degli atti

Su {{ c.cig_cercati }} CIG del campione cercati nella pubblicità legale, l'atto con il CIG è stato trovato per il **{{ c.recupero_pct }} %**. Gli altri esiti:

| esito | CIG | % |
|---|---:|---:|
{% for r in c.esiti %}| {{ r.esito }} | {{ r.cig }} | {{ r.pct }} |
{% endfor %}

«blocco»: il sito rifiuta il crawler (HTTP 403, 429, verifica anti-bot); «pagina»: il CIG compare in una pagina ma senza documenti scaricabili; «documenti-senza-cig»: scaricati documenti che non citano il CIG (spesso scansioni o allegati di gara); «non-trovato»: il link non porta al CIG.
{% else %}
I primi numeri compariranno qui al termine della raccolta.
{% endif %}

## Metodo

1. **CIG di software.** Acquisti di software dal 2024 (licenze, cloud SaaS, sviluppo, manutenzione, supporto) dalla selezione della campagna di accesso civico (`strumenti/campagna_aco/`, dati BDNCP di [ANAC](https://dati.anticorruzione.it/opendata) dell'Osservatorio sulla spesa ICT), più i CIG di software con un atto già scaricato dall'Osservatorio o citati nei documenti della nostra [base dati](base-dati.html).
2. **Campione.** Stratificato in modo proporzionale per classe di acquisto, tipo di ente, area geografica e fascia di importo, con un seme fisso; prima i CIG con un link specifico alla pubblicità legale. Il motivo della scelta di ogni CIG è registrato.
3. **Atti.** Dal link della pubblicità legale di ANAC si cerca la pagina che cita il CIG e si scaricano i documenti collegati (adattatori per Halley, PortaleAppalti e un percorso generico). Il crawler è [cortese](crawler.html): una richiesta ogni 5 secondi per sito, al massimo 8 siti insieme, niente login né CAPTCHA.
4. **Testo e segnali.** Testo con `pdftotext` (busta `.p7m` tolta, OCR solo per poche pagine). Si cercano: l'art. 68 con un rinvio al CAD vicino; «valutazione comparativa» vicino a parole sul software; Developers Italia, catalogo e riuso; comma 1-ter o «impossibilità»; open source. L'atto vale per un CIG solo se **cita quel CIG**.
5. **Categoria.** Regole pubbliche su oggetto, CPV e fornitore ([categorie.yaml]({{ site.repo }}/blob/main/strumenti/corpo/categorie.yaml)).

Codice e istruzioni: [strumenti/corpo]({{ site.repo }}/tree/main/strumenti/corpo).

## Limiti

- È un **campione**, non un censimento: il recupero degli atti è parziale e dipende dal sito dell'ente. Gli enti con siti più ordinati pesano di più.
- I segnali sono **ricerche di testo, non giudizi**. Citare l'art. 68 non vuol dire aver fatto la valutazione; non citarlo non vuol dire non averla fatta (può stare in un altro atto o in una relazione non pubblicata). La qualità delle valutazioni trovate si misura a parte, con l'analisi del [cruscotto](cruscotto.html).
- «Valutazione comparativa» compare anche per altri confronti (offerte, curricula): contiamo solo le occorrenze vicine a parole sul software, ma qualche errore resta. Gli estratti sono nel CSV per controllarli.
- Le categorie sono assegnate da regole sull'oggetto del CIG: possono sbagliare. Segnalate gli errori con un [ticket]({{ site.repo }}/issues).
