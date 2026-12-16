---
title: "Microsoft 365: valutazione comparativa di riferimento"
description: "Documento di riferimento (bozza) per la valutazione comparativa ex art. 68 CAD di Microsoft 365: 177 requisiti per funzioni, cinque alternative open source (Nextcloud, stack Schleswig-Holstein, openDesk, Zextras Carbonio, La Suite numérique) confrontate requisito per requisito, costo complessivo e costo di uscita per enti da 50, 500 e 5.000 utenti, con le fonti di ogni affermazione."
last_modified_at: 2026-12-16
---
{% assign d = site.data.doc_m365 %}{% assign t = site.data.tco_m365 %}
# Microsoft 365: valutazione comparativa di riferimento

<div class="vc-missione mb-4" markdown="1">
**Bozza 0.1 del 16/12/2026, da rivedere.** Non è ancora un documento da usare così com'è: serve a collaudare il [metodo]({{ '/riferimenti/fonti.html' | relative_url }}) ([#75]({{ site.repo }}/issues/75)). I giudizi di priorità, i punteggi e molti parametri di costo sono **ipotesi dichiarate**, in attesa di revisione e di prove in laboratorio. Ticket [#77]({{ site.repo }}/issues/77).
</div>

Un ente che vuole comprare o rinnovare Microsoft 365 deve prima fare una **valutazione comparativa** (art. 68 del CAD, [Linee guida AgID]({{ '/ricerca/linee-guida-e-modelli.html' | relative_url }})); il [capitolato Consip PRINCO 3]({{ '/riferimenti/fonti.html#IT-CONSIP-PRINCO3' | relative_url }}) lo ripete per chi sceglie un marchio. Questo documento fa il lavoro comune a tutti gli enti: descrive le esigenze **per funzioni**, confronta **cinque alternative open source** requisito per requisito e calcola **costo complessivo e costo di uscita** per tre taglie di ente. Ogni ente lo **adatta** al suo caso.

Le fonti hanno [autorevolezza A–D]({{ '/riferimenti/fonti.html' | relative_url }}#regole-delle-fonti) (decisione D-40): le affermazioni si reggono su fonti A e B lette sull'originale; la documentazione dei produttori (C) vale solo per le caratteristiche del loro prodotto.

## 1. Esigenze: {{ d.n_requisiti }} requisiti per funzioni

Che cosa fa Microsoft 365 per una pubblica amministrazione, descritto **senza marchi** (requisito B4): {{ d.n_requisiti }} requisiti in 8 aree, di cui **{{ d.n_essenziali }} essenziali** (usati ogni giorno dalla maggior parte degli enti o imposti da norme). Per ogni requisito: come lo fa Microsoft 365 e in quali piani (documentazione ufficiale Microsoft, citata alla lettera), da dove viene il requisito (Consip PRINCO 2 e 3, studio di Zurigo e BFH, Eraneos per DVS, PoC BOSS) e **come si prova**.

| area | requisiti | essenziali |
|---|---|---|
{% for a in d.aree %}{% assign ra = d.requisiti | where: "area", a %}{% assign ea = ra | where: "priorita", "essenziale" %}| {{ a }} | {{ ra.size }} | {{ ea.size }} |
{% endfor %}

Le priorità sono una stima di lavoro **[da verificare]** con dati d'uso reali degli enti. Il catalogo completo è in [`dati/riferimenti/m365/requisiti.yaml`]({{ site.repo }}/blob/main/dati/riferimenti/m365/requisiti.yaml).

## 2. Le alternative

Cinque alternative scelte con **criteri fissati prima** (copertura, maturità, adozione pubblica documentata da atti, licenza, governance europea, disponibilità in Italia e qualificazione ACN, sicurezza, accessibilità); il costo non è un criterio di scelta ma di confronto. Con pesi uguali le cinque restano le stesse.

| alternativa | perché è tra le cinque |
|---|---|
| **Nextcloud Hub + Nextcloud Office** | la più matura e la più disponibile in Italia: 9 servizi qualificati ACN (livello 1); acquisti documentati di MAECI e Regione Veneto |
| **Stack modulare tipo Schleswig-Holstein** (LibreOffice, Open-Xchange, Nextcloud, Univention, Matrix/Jitsi) | l'unico cambio su larga scala documentato da atti di governo: oltre 40.000 caselle, LibreOffice su quasi l'80% delle postazioni, costi pubblicati |
| **openDesk** (ZenDiS, società federale tedesca) | la suite integrata più completa con governance pubblica; provata dalla Confederazione svizzera (5,4 su 6) e da Zurigo; nessun fornitore né qualificazione in Italia |
| **Zextras Carbonio** (Italia) | produttore italiano, servizio qualificato ACN; ma *open core*: funzioni chiave solo nelle edizioni a pagamento |
| **La Suite numérique** (DINUM, Francia) | codice libero di uno Stato; oggi è un servizio solo per lo Stato francese: per l'Italia è codice da reinstallare |

Fuori dalle cinque, con il punteggio: ONLYOFFICE e Open-Xchange da solo (48), CryptPad (43), EGroupware (38). **LibreOffice** (desktop) e **Collabora Online** (browser) sono il motore d'ufficio comune di tre alternative.

Un fatto pesa su tutte: nel catalogo ACN i servizi open source di collaborazione qualificati sono a **livello 1** (dati ordinari), tranne due servizi di posta Zimbra a livello 2; Microsoft 365 e Google Workspace sono a **livello 2** (dati ordinari e critici). Per i dati critici un ente deve quindi ospitare l'alternativa su un'infrastruttura qualificata adatta o in proprio, con le chiavi.

## 3. Copertura funzionale

Scala ripresa dallo studio di Zurigo e BFH: **nella suite**; **componente open source di terzi** (per esempio LibreOffice o Thunderbird); **componente della comunità**; **parziale** (che cosa manca è scritto); **non disponibile**; **non verificato** (nessuna fonte trovata: non si indovina).

| alternativa | coperti (su {{ d.n_requisiti }}) | parziali | non disponibili | non verificati | **essenziali coperti** (su {{ d.n_essenziali }}) | essenziali parziali |
|---|---|---|---|---|---|---|
{% for s in d.sintesi %}| {{ s.nome }} | {{ s.tutti.coperti }} | {{ s.tutti.parziale }} | {{ s.tutti.non_disponibile }} | {{ s.tutti.non_verificato }} | **{{ s.essenziali.coperti }}** | {{ s.essenziali.parziale }} |
{% endfor %}

**Requisiti coperti per area** (nella suite o con componenti open source):

| area | {% for s in d.sintesi %}{{ s.id }} | {% endfor %}
|---|{% for s in d.sintesi %}---|{% endfor %}
{% for a in d.aree %}| {{ a }} | {% for s in d.sintesi %}{{ s.per_area[a].coperti }}/{{ s.per_area[a].nella_suite | plus: s.per_area[a].componente_open_terzi | plus: s.per_area[a].componente_comunita | plus: s.per_area[a].parziale | plus: s.per_area[a].non_disponibile | plus: s.per_area[a].non_verificato }} | {% endfor %}
{% endfor %}

Che cosa dicono i numeri, in breve:
- Per **posta, calendario, file, testi, fogli, presentazioni, chat e video** le alternative coprono la gran parte dei requisiti essenziali.
- Le lacune comuni sono nelle aree che Microsoft 365 vende insieme alla suite: **conformità** (prevenzione della perdita di dati, etichette, conservazione, eDiscovery), **gestione delle postazioni**, **low-code e BI**, **IA**. Lo conferma lo studio di Eraneos per DVS. Un ente che le usa davvero deve aggiungere altri prodotti, e il costo va nel TCO.

## 4. Matrice requisito per requisito

Per ogni requisito: come lo fa Microsoft 365, lo stato in ogni alternativa con la spiegazione e le fonti, e la prova da fare.

{% for a in d.aree %}<details class="mb-2"><summary><strong>{{ a }}</strong></summary>
<table class="small">
<thead><tr><th>requisito</th>{% for s in d.sintesi %}<th>{{ s.id }}</th>{% endfor %}</tr></thead>
<tbody>
{% assign ra = d.requisiti | where: "area", a %}{% for r in ra %}<tr id="{{ r.id }}"><td><strong>{{ r.id }}</strong>{% if r.priorita == "essenziale" %} ⛔{% endif %} {{ r.requisito }}<br><span class="text-muted">Microsoft 365: {{ r.m365 }}{% if r.fonte_m365 != "" %} (<a href="{{ r.fonte_m365 }}">fonte</a>){% endif %}</span><br><em>Prova:</em> {{ r.prova }}</td>
{% for s in d.sintesi %}{% assign x = r.soluzioni[s.id] %}<td><strong>{{ x.stato | replace: "_", " " }}</strong><br>{{ x.come }}{% for f in x.fonti %} <a href="{{ f.url }}">[{{ f.aut }}]</a>{% endfor %}</td>{% endfor %}</tr>
{% endfor %}</tbody></table>
</details>
{% endfor %}

⛔ = requisito essenziale.

## 5. Schede delle alternative

{% for s in d.schede %}<details class="mb-2" id="scheda-{{ s.id }}"><summary><strong>{{ s.nome }}</strong></summary>

<p class="small">Versione valutata: {{ s.versione }}</p>
<table class="small"><thead><tr><th>componente</th><th>ruolo</th><th>licenza</th><th>manutentore</th></tr></thead><tbody>
{% for c in s.componenti %}<tr><td>{% if c.repository %}<a href="{{ c.repository }}">{{ c.nome }}</a>{% else %}{{ c.nome }}{% endif %}</td><td>{{ c.ruolo }}</td><td>{{ c.licenza }}</td><td>{{ c.manutentore }} ({{ c.paese }})</td></tr>
{% endfor %}</tbody></table>
{% for v in s.scheda %}<p><strong>{{ v[0] | replace: "_", " " }}.</strong> {% if v[1].testo %}{{ v[1].testo }}{% for f in v[1].fonti %} <a href="{{ f.url }}">[{{ f.autorevolezza }}]</a>{% endfor %}{% else %}{{ v[1] }}{% endif %}</p>
{% endfor %}
</details>
{% endfor %}

## 6. Costo complessivo e costo di uscita

Il modello ([`strumenti/riferimenti/tco.py`]({{ site.repo }}/blob/main/strumenti/riferimenti/tco.py)) riprende le fonti migliori: le voci di Eraneos per DVS (niente «illusione della licenza»), le 8 categorie del costo di uscita di Digdir, il costo di uscita assegnato al sistema che si lascia (UNU-MERIT per la Commissione europea), l'orizzonte di 5 anni e il costo di uscita dentro il TCO (circolare AgID 63/2013, Linee guida AgID). Valori attuali al tasso del 4% (guida UE all'analisi costi-benefici, B); giornata di lavoro e costo del personale ICT dal Conto annuale della Ragioneria generale dello Stato (A).

- **Ricorrenti:** licenze o abbonamenti, ospitalità, supporto, gestione interna, sicurezza aggiuntiva per arrivare al livello che l'ACN chiede per i dati critici.
- **Una tantum, solo per chi lascia Microsoft 365:** migrazione dei dati, formazione, progetto e integrazione, calo di produttività, doppio esercizio.
- **Costo di uscita di ogni soluzione:** quanto costerebbe lasciarla alla fine del periodo.
- I costi di transizione sono **uguali per tutte le alternative** ([armonizzazione]({{ site.repo }}/blob/main/dati/riferimenti/m365/armonizzazione.yaml)): stesso perimetro, come chiedono le Linee guida; nel dubbio la scelta va **contro** le alternative.

Microsoft 365 è valutato com'è comprato dalle PA italiane: **M365 E3 a 298,80 €/utente/anno** (Comune di Firenze, convenzione Consip EA9, A), più il passaggio al livello E5 e il backup esterno che servono per chiavi gestite dall'ente e approvazione degli accessi (ACN per i dati critici; audit dell'EFK svizzero).

Tre modi di attribuire il costo di passaggio: **lock-in** (vista principale: il passaggio è il costo di uscita del sistema che si lascia, come nello studio UNU-MERIT per la Commissione europea; ogni soluzione porta anche il proprio costo di uscita), **prudente** (il passaggio pesa sull'alternativa), **senza uscita** (solo per confronto). I tre pilastri di esercizio dell'open source (in casa, IaaS, SaaS) e i rincari decennali dei listini Microsoft sono in arrivo (decisione D-42): i valori qui sotto sono ancora quelli delle schede, in revisione.

{% for sc in t.scenari %}
### Ente {{ sc.id }} ({{ sc.utenti }} utenti), 5 anni, valori centrali

| soluzione | **€/utente/anno, lock-in** | €/utente/anno, prudente | €/utente/anno, senza uscita | costo di uscita per utente | intervallo lock-in (basso–alto) |
|---|---|---|---|---|---|
{% assign rs = t.risultati | where: "scenario", sc.id | where: "anni", 5 | where: "modalita", "predefinita" %}{% for r in rs %}| {{ r.nome }} | **{{ r.centrale.viste.lock_in.per_utente_anno }} €** | {{ r.centrale.viste.prudente.per_utente_anno }} € | {{ r.centrale.viste.senza_uscita.per_utente_anno }} € | {{ r.centrale.uscita_per_utente }} € | {{ r.basso.viste.lock_in.per_utente_anno }}–{{ r.alto.viste.lock_in.per_utente_anno }} € |
{% endfor %}
{% endfor %}

**Qualità dei parametri** (quanti poggiano su fonti A o B, quanti sono ipotesi):

| soluzione | A/B | C | ipotesi |
|---|---|---|---|
{% for s in t.soluzioni %}| {{ s.nome }} | {{ s.qualita_parametri["A/B"] }} | {{ s.qualita_parametri.C }} | {{ s.qualita_parametri.ipotesi }} |
{% endfor %}

## 7. Che cosa si può dire oggi

{% include m365-conclusioni.md %}

## 8. Limiti e prove da fare

- **Nessun costo di migrazione o di uscita di una suite d'ufficio è stato misurato e revisionato** da un organo di controllo, in nessun paese: il modello usa stime, preventivi e consuntivi dichiarati, e lo dice.
- Molti parametri delle alternative sono **ipotesi**: vanno sostituiti con offerte reali (per esempio sul listino open source di PRINCO 3) e con i consuntivi degli enti che hanno cambiato.
- Le priorità dei requisiti vanno verificate con **dati d'uso** reali degli enti.
- Le prove della matrice vanno fatte **in laboratorio** sulle versioni correnti; le prove pubbliche (Zurigo, PoC BOSS) sono di fine 2025.
- I prezzi aggiudicati di Consip (EA, PRINCO 3) non sono pubblici: servono gli atti degli enti che ordinano.

## Dati aperti

[`dati/riferimenti/m365/`]({{ site.repo }}/tree/main/dati/riferimenti/m365) (requisiti, una scheda per soluzione con matrice ed economia, armonizzazione, scenari), [`strumenti/riferimenti/documento.py`]({{ site.repo }}/blob/main/strumenti/riferimenti/documento.py) e [`tco.py`]({{ site.repo }}/blob/main/strumenti/riferimenti/tco.py). Licenza CC BY-SA 4.0. Segnalazioni: [#77]({{ site.repo }}/issues/77).
