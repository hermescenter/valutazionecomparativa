---
title: "Microsoft 365 e Google Workspace: le fonti e il metodo"
description: "Analisi delle fonti più autorevoli in Europa su Microsoft 365 e Google Workspace nella pubblica amministrazione (Zurigo e BFH, Cancelleria federale svizzera, Eraneos per DVS, Digdir, Cour des comptes, DPIA olandesi, autorità di protezione dei dati, Data Act, Consip) e di come il metodo di valutazione comparativa riusa il meglio di ciascuna."
last_modified_at: 2026-12-16
---

# Microsoft 365 e Google Workspace: le fonti e il metodo

Stato al **{{ site.data.fonti.aggiornato }}**: base delle fonti **versione {{ site.data.fonti.versione }}**, **{{ site.data.fonti.conteggi.fonti }} fonti** da **{{ site.data.fonti.conteggi.paesi }} paesi**, {{ site.data.fonti.conteggi.verificate }} verificate sull'originale. Ticket [#80]({{ site.repo }}/issues/80), parte dei [documenti di riferimento]({{ '/riferimenti.html' | relative_url }}) ([#73]({{ site.repo }}/issues/73)).

Prima di scrivere i documenti di riferimento su **Microsoft 365** ([#77]({{ site.repo }}/issues/77)) e **Google Workspace** ([#78]({{ site.repo }}/issues/78)) abbiamo cercato che cosa hanno già fatto altri. Molto esiste già: governi, organi di controllo, autorità di protezione dei dati e università hanno confrontato funzioni, misurato costi, scritto modelli del costo di uscita e provato le alternative con i dipendenti. Questa pagina raccoglie le fonti migliori, dice che cosa contiene ciascuna e **quale parte del nostro metodo prende da lì**.

## In breve

1. **Nessuno ha fatto tutto, ma ognuno ha fatto bene una parte.** Zurigo e la Berner Fachhochschule hanno la matrice funzionale più dettagliata; la Cancelleria federale svizzera il protocollo di prova con i dipendenti; Digdir (Norvegia) il modello del costo di uscita; la Cour des comptes il metodo del costo per postazione; lo studio di Eraneos per Digitale Verwaltung Schweiz il modello di costo completo e l'unico ordine di grandezza pubblico del costo di uscita da Microsoft 365; il governo olandese le DPIA su entrambe le suite. Il nostro metodo **mette insieme questi pezzi** invece di inventarne di nuovi.
2. **In Italia nessuna amministrazione ha pubblicato una valutazione art. 68 completa** di Microsoft 365 o Google Workspace. Gli atti trovati motivano con la continuità. I pezzi italiani riusabili vengono da Consip: requisiti per funzione e clausola di uscita (PRINCO 2), prezzi per funzione delle tre famiglie e obbligo di valutazione art. 68 prima di comprare un marchio (PRINCO 3).
3. **Google Workspace è quasi assente dai confronti europei.** Su Google esistono soprattutto decisioni di protezione dei dati (Paesi Bassi, Danimarca) e uno studio sulle scuole olandesi. Il documento su Google Workspace ([#78]({{ site.repo }}/issues/78)) sarà quindi in buona parte lavoro nuovo.
4. **Nessuno ha misurato a consuntivo un costo di uscita** da Microsoft 365 o da Google Workspace. Esistono stime prima della decisione (Svizzera, Paesi Bassi), preventivi (Lione) e cifre dichiarate in atti parlamentari (Schleswig-Holstein). Le citiamo per quello che sono.
5. **Le autorità europee hanno già detto molto sulla protezione dei dati e sulla giurisdizione**, su entrambe le suite: il Garante europeo sull'uso di Microsoft 365 da parte della Commissione, i garanti tedeschi, danesi, olandesi, austriaci e svizzeri. Il punto comune: i trattamenti del fornitore **a fini propri** e l'accesso di autorità statunitensi anche con i dati in Europa. In Italia il Garante non ha provvedimenti specifici; l'ACN qualifica entrambe le suite per i dati ordinari e critici, non per quelli strategici.
6. **Gli studi pagati dai produttori** (Forrester per Google e per Microsoft) non misurano il costo complessivo: misurano benefici stimati dagli intervistati su aziende private immaginarie, senza costo di uscita. Li citiamo solo per spiegarlo.

## Il metodo: il meglio di ciò che esiste

Per ogni parte della valutazione comparativa abbiamo scelto la fonte che la tratta meglio. Il criterio: fonte pubblica e primaria, metodo esplicito, autore pubblico o accademico, possibilità di applicarla allo stesso modo a Microsoft 365, a Google Workspace e alle alternative.

| parte della valutazione | che cosa prendiamo | da chi | perché è il riferimento |
|---|---|---|---|
| **Esigenze per funzioni** | requisiti minimi di posta, file e collaborazione descritti senza marchi; prezzi per funzione | [Consip PRINCO 2 e 3](#IT-CONSIP-PRINCO3) | sono già il linguaggio degli acquisti delle PA italiane |
| **Matrice funzionale** | le aree e i requisiti (righe); la scala «nella suite / con componente open source di terzi / con componente della comunità / non disponibile» | [Zurigo e BFH](#CH-ZURIGO) | l'unico confronto pubblico requisito per requisito, con circa 70 prove pratiche |
| | le 8 aree funzionali, comprese IA, sicurezza e sistema operativo (colonne) | [Eraneos per DVS](#CH-DVS-ERANEOS) | coprono anche ciò che il pacchetto Microsoft dà «in più» e che spesso si dimentica |
| | l'alternativa per ogni prodotto, riusabile nel testo | [BFH 2024](#CH-BFH-2024) | licenza CC BY 4.0 |
| **Prove d'uso** | 12 scenari di lavoro d'ufficio, scala da 1 a 6, criteri di successo fissati prima | [Cancelleria federale svizzera, PoC BOSS](#CH-BOSS) | protocollo pubblico, provato con i dipendenti; vale per tutte le suite |
| **Valutazione tecnica e sicurezza** | accessi del fornitore, chiavi, backup fuori dal fornitore, configurazione del tenant; livelli di configurazione legati alla licenza | [Controllo federale delle finanze svizzero](#CH-EFK-M365); [NCSC Irlanda](#IE-NCSC-O365) | audit indipendente di una migrazione reale; guida di un'agenzia di sicurezza |
| | configurazioni sicure verificabili per entrambe le suite; rischio di concentrazione | [baseline SCuBA della CISA](#US-CISA-SCUBA); [Cyber Safety Review Board](#US-CSRB-STORM0558) | liste pubbliche per Microsoft 365 e Google Workspace; l'analisi ufficiale di un incidente su Exchange Online |
| **Protezione dei dati** | griglia comune dei rischi alti (finalità, dati diagnostici, trasparenza, sub-responsabili, trasferimenti) | [DPIA del governo olandese](#NL-SLM-DPIA) | le uniche DPIA governative pubblicate su entrambe le suite |
| | i punti di controllo sul contratto: trattamenti del fornitore a fini propri, ordini di divulgazione, trasferimenti | [GEPD su Microsoft 365](#EU-EDPS-M365); [conferenza dei garanti tedeschi](#DE-DSK-M365); [Datatilsynet](#DK-DATATILSYNET-CHROMEBOOK); [EDPB](#EU-EDPB-CLOUD-PA) | decisioni di autorità, su Microsoft e su Google; la lista di controllo europea sul cloud nelle PA |
| | Copilot e IA valutati a parte | [DPIA olandese su Copilot](#NL-COPILOT-DPIA) | rischi che restano anche dopo la negoziazione |
| **Sovranità e giurisdizione** | classificazione dei dati (ordinari, critici, strategici), livello di qualificazione, chiavi gestite dall'ente | [ACN](#IT-ACN-CLOUD) | è la norma italiana: Microsoft 365 e Google Workspace sono al livello 2, non ammessi per i dati strategici |
| | accesso di autorità USA anche con dati nell'UE; chiave in mano all'ente come difesa | [CLOUD Act e audizione di Microsoft France](#US-CLOUD-ACT); [garanti svizzeri](#CH-PRIVATIM); [Data Privacy Framework](#EU-DPF-LATOMBE) | legge, dichiarazione sotto giuramento, sentenza pendente |
| | 8 obiettivi pesati e livelli SEAL, con la regola del minimo; proporzionalità secondo criticità e dati | [Cloud Sovereignty Framework della Commissione](#EU-CSF); [Ginevra](#CH-GE-SOVRANITA); [Monaco](#DE-MUC-SOUVERAENITAETSCHECK) | schema ufficiale europeo, già usato in una gara da 180 M€ |
| **Costo complessivo (TCO)** | struttura del costo, principi (completezza, personale interno esplicito, effetti indiretti), rifiuto della «illusione della licenza» | [Eraneos per DVS](#CH-DVS-ERANEOS) | il modello di costo più completo pubblicato su Microsoft 365 |
| | costo per postazione (licenze + prestazioni + personale, media su 5 anni) | [Cour des comptes](#FR-COUR-COMPTES) | metodo di un organo di controllo, applicato a 860.000 postazioni |
| | costo per taglia di ente (100, 1.000, 10.000 utenti); voci escluse dal prezzo | [BFH 2024](#CH-BFH-2024); [Zurigo e BFH](#CH-ZURIGO) | liste di controllo pronte |
| **Costo di uscita e lock-in** | 6 componenti, 8 categorie di costo, 7 opzioni di decisione, 11 requisiti minimi di una strategia di uscita | [Digdir](#NO-DIGDIR-EXIT) | il modello più completo trovato, scritto da un'agenzia nazionale |
| | ordine di grandezza: costo una tantum 7–8 volte il budget annuo, 4–8 anni | [Eraneos per DVS](#CH-DVS-ERANEOS) | unica stima pubblica per Microsoft 365 |
| | clausole: 30 giorni (Consip) contro 9 mesi e copia dei dati fuori dal cloud (fisco olandese) | [PRINCO 2](#IT-CONSIP-PRINCO2); [Belastingdienst](#NL-BELASTINGDIENST) | clausole reali da confrontare |
| | diritti di legge: niente tariffe di passaggio dal 12/01/2027, export in formato strutturato; formati ODF o OOXML Strict; esportazione dei dati di Teams | [Data Act](#EU-DATA-ACT); [AgID, formati](#IT-AGID-FORMATI); [impegni su Teams](#EU-TEAMS-IMPEGNI) | che cosa paga il fornitore e che cosa resta all'ente |
| **Concorrenza e licenze** | versione senza Teams; sconti di pacchetto che bloccano il cambio parziale; costo totale invece che immediato | [impegni su Teams](#EU-TEAMS-IMPEGNI); [CMA](#UK-CMA-MICROSOFT); [strategia UE per l'open source](#EU-OSS-STRATEGIA-2026) | decisioni antitrust e politica europea del 2025–2026 |
| **Casi studio** | uscite reali e ritorni, con atti ufficiali | [Schleswig-Holstein](#DE-SH-LANDTAG), [Lione](#FR-LYON), [ministeri francesi](#FR-COUR-COMPTES), [Bundesheer](#AT-BUNDESHEER), [Monaco](#DE-MUENCHEN-LIMUX), [Bund](#DE-BUND-OPENDESK) | cifre da atti parlamentari e delibere, non dalla stampa |

Le parti che nessuno ha fatto e che aggiungiamo noi:

- **la valutazione secondo l'art. 68 del CAD e le Linee guida AgID**, con i nostri [requisiti]({{ '/requisiti.html' | relative_url }}): riuso prima, poi open source, motivazione di ogni scarto, costo di uscita nel TCO;
- **Google Workspace** nella matrice funzionale e nel modello di costo, con lo stesso perimetro di Microsoft 365;
- **i prezzi italiani**: listini Consip per funzione, prezzi pagati dagli enti (atti e CIG), stessi scenari per un ente piccolo, medio e grande;
- **il costo di uscita applicato**: le categorie di Digdir con numeri italiani, dichiarando sempre se una cifra è misurata, stimata o preventivata.

## Regole delle fonti

**Autorevolezza elevatissima e inoppugnabile** (decisione D-40). Ogni fonte ha un grado:

| grado | che cosa | che cosa può sostenere |
|---|---|---|
| **A** | norma, sentenza, decisione di un'autorità, atto ufficiale (delibera, determina, atto parlamentare), rapporto di un organo di controllo, documento di gara | qualunque affermazione |
| **B** | studio di un ente pubblico o di un'università con metodo esplicito, articolo con revisione paritaria, DPIA o audit ufficiale | qualunque affermazione, indicando il metodo |
| **C** | documentazione ufficiale di un produttore, con versione e data | solo le caratteristiche e i prezzi del suo prodotto, con la prova pratica quando si può |
| **D** | stampa, blog, associazioni, studi pagati da un produttore | nessuna affermazione da sola: serve a trovare la fonte primaria o a mostrare una posizione di parte |

Oggi la base ha {{ site.data.fonti.conteggi.per_autorevolezza.A }} fonti A, {{ site.data.fonti.conteggi.per_autorevolezza.B }} B, {{ site.data.fonti.conteggi.per_autorevolezza.C }} C e {{ site.data.fonti.conteggi.per_autorevolezza.D }} D.

- Ogni fonte è letta **sull'originale**, con la data della verifica e le pagine. Ciò che non è verificato è segnato **[da verificare]**.
- Il **tipo di autore** è sempre indicato: governo, organo di controllo, autorità, parlamento, università, governo con consulente, centrale di committenza, produttore, associazione, stampa.
- Una cifra dice sempre **che cosa è**: misurata a consuntivo, dichiarata in un atto, stimata prima, preventivata, prezzo di listino o a base d'asta.
- Gli **studi dei produttori** non entrano nel TCO.
- Le fonti con licenza aperta (BFH 2024 in CC BY 4.0, Monaco in CC BY-SA 4.0) si possono riprendere nel testo con attribuzione; le altre si citano e si riformulano.

## Le cifre di costo raccolte

Ogni cifra di costo o di sforzo trovata nelle fonti, con il suo **tipo**: *misurata* (consuntivo), *dichiarata* (in un atto ufficiale), *stimata* (prima della decisione), *preventivo*, *offerta*, *listino*, *base d'asta*, *aggiudicata*. Le cifre non sono confrontabili tra loro senza leggere la scheda della fonte: perimetro, anni e postazioni cambiano. Servono al modello di costo dei documenti di riferimento ([#77]({{ site.repo }}/issues/77)).

<details><summary>Mostra la tabella delle cifre</summary>

<table class="small">
<thead><tr><th>fonte</th><th>aut.</th><th>voce</th><th>valore</th><th>periodo</th><th>postazioni</th><th>tipo</th><th>rif.</th></tr></thead>
<tbody>
{% for f in site.data.fonti.fonti %}{% for c in f.dati_costo %}<tr><td><a href="#{{ f.id }}">{{ f.id }}</a></td><td>{{ f.autorevolezza }}</td><td>{{ c.voce }}</td><td>{{ c.valore }} {{ c.unita }}</td><td>{{ c.periodo }}</td><td>{{ c.postazioni }}</td><td>{{ c.tipo_cifra }}</td><td>{{ c.rif }}</td></tr>
{% endfor %}{% endfor %}</tbody></table>
</details>

## Le fonti, per ambito

Legenda delle parti del metodo: {% for m in site.data.fonti.metodo %}**{{ m[0] }}** {{ m[1] }}{% unless forloop.last %} · {% endunless %}{% endfor %}.

{% for a in site.data.fonti.ambiti %}{% assign lista = site.data.fonti.fonti | where: "ambito", a.id %}{% if lista.size > 0 %}
<h3 id="ambito-{{ a.id }}">{{ a.nome }} ({{ lista.size }})</h3>
{% for f in lista %}
<div class="vc-card mb-3" id="{{ f.id }}">
<p class="mb-1"><strong><a href="{{ f.url }}">{{ f.titolo }}</a></strong></p>
<p class="small mb-2"><strong>autorevolezza {{ f.autorevolezza }}</strong> · {{ f.ente }} · {{ f.paese }} · {{ f.data_it }} · {{ f.tipo }} · <em>{{ f.indipendenza }}</em>{% if f.licenza %} · licenza {{ f.licenza }}{% endif %} · copre: {% if f.copre.size == 0 %}alternative{% else %}{{ f.copre | join: ", " | replace: "m365", "Microsoft 365" | replace: "gw", "Google Workspace" }}{% endif %} · metodo: {{ f.metodo | join: " " }}{% if f.verificato_il != "" %} · verificata il {{ f.verificato_il }}{% else %} · <strong>[da verificare]</strong>{% endif %}</p>
<p>{{ f.sintesi }}</p>
{% if f.numeri %}<ul class="small">{% for n in f.numeri %}<li>{{ n }}</li>{% endfor %}</ul>{% endif %}
{% if f.citazioni %}<details class="small mb-2"><summary>Citazioni dall'originale ({{ f.citazioni.size }}){% if f.pagine_lette %} · lette: {{ f.pagine_lette }}{% endif %}</summary><ul>{% for c in f.citazioni %}<li>{{ c.afferma }}: «{{ c.testo }}» ({{ c.rif }})</li>{% endfor %}</ul></details>{% endif %}
<p><strong>Nel metodo:</strong> {{ f.uso }}</p>
{% if f.cautele %}<p class="small"><strong>Cautele:</strong> {{ f.cautele }}</p>{% endif %}
{% if f.altri_url %}<p class="small">Altri documenti: {% for u in f.altri_url %}<a href="{{ u.url }}">{{ u.nome }}</a>{% unless forloop.last %} · {% endunless %}{% endfor %}</p>{% endif %}
</div>
{% endfor %}{% endif %}{% endfor %}

## Che cosa manca ancora

- **Google Workspace**: nessun confronto funzionale o di costo di un governo europeo.
- **Costo di uscita misurato a consuntivo**: nessuno, per nessuna delle due suite.
- **Fonti da leggere**: il testo del metodo tedesco WiBe 5.0, il questionario di Monaco, il calcolatore della Commissione, lo standard minimo del BSI per il cloud, lo studio PwC 2019 per il Ministero dell'Interno tedesco (non disponibile in rete).
- **Autorità italiane**: nessun provvedimento del Garante su Microsoft 365 o Google Workspace; nessuna verifica dell'art. 68 su queste suite dopo il caso Bolzano.
- **Prezzi aggiudicati** di PRINCO 3: non pubblici; si ricavano dagli atti degli enti che ordinano.

## Dati aperti

La base delle fonti è in [`dati/riferimenti/fonti.yaml`]({{ site.repo }}/blob/main/dati/riferimenti/fonti.yaml) (CC BY-SA 4.0), controllata ed esportata da [`strumenti/riferimenti/fonti.py`]({{ site.repo }}/blob/main/strumenti/riferimenti/fonti.py). È la base di conoscenza dello [skill di produzione]({{ '/skill.html' | relative_url }}) ([#76]({{ site.repo }}/issues/76)). Segnalazioni e fonti mancanti: [#80]({{ site.repo }}/issues/80).
