---
title: "Microsoft 365: valutazione comparativa di riferimento"
description: "Documento di riferimento (bozza) per la valutazione comparativa ex art. 68 CAD di Microsoft 365: 177 requisiti per funzioni, dieci alternative open source (Nextcloud, stack Schleswig-Holstein, openDesk, Zextras Carbonio, La Suite numérique, Zimbra, Open-Xchange, ONLYOFFICE, Twake, BlueMind) confrontate requisito per requisito, costo complessivo in tre modalità (in casa, IaaS, SaaS) e piano di uscita da Microsoft 365 per enti da 50, 500 e 5.000 utenti, con le fonti di ogni affermazione."
last_modified_at: 2026-12-16
---
{% assign d = site.data.doc_m365 %}{% assign t = site.data.tco_m365 %}
# Microsoft 365: valutazione comparativa di riferimento

<div class="vc-missione mb-4" markdown="1">
**Bozza 0.2 del 16/12/2026, da rivedere:** dieci alternative, modello di costo v2 con tre pilastri e piano di uscita prudente. Non è ancora un documento da usare così com'è: serve a collaudare il [metodo]({{ '/riferimenti/fonti.html' | relative_url }}) ([#75]({{ site.repo }}/issues/75)). I giudizi di priorità, i punteggi e molti parametri di costo sono **ipotesi dichiarate**, in attesa di revisione e di prove in laboratorio. Ticket [#77]({{ site.repo }}/issues/77).
</div>

Un ente che vuole comprare o rinnovare Microsoft 365 deve prima fare una **valutazione comparativa** (art. 68 del CAD, [Linee guida AgID]({{ '/ricerca/linee-guida-e-modelli.html' | relative_url }})); il [capitolato Consip PRINCO 3]({{ '/riferimenti/fonti.html#IT-CONSIP-PRINCO3' | relative_url }}) lo ripete per chi sceglie un marchio. Questo documento fa il lavoro comune a tutti gli enti: descrive le esigenze **per funzioni**, confronta **dieci alternative open source** requisito per requisito e calcola **costo complessivo e costo di uscita** per tre taglie di ente. Ogni ente lo **adatta** al suo caso.

Le fonti hanno [autorevolezza A–D]({{ '/riferimenti/fonti.html' | relative_url }}#regole-delle-fonti) (decisione D-40): le affermazioni si reggono su fonti A e B lette sull'originale; la documentazione dei produttori (C) vale solo per le caratteristiche del loro prodotto.

## 1. Esigenze: {{ d.n_requisiti }} requisiti per funzioni

Che cosa fa Microsoft 365 per una pubblica amministrazione, descritto **senza marchi** (requisito B4): {{ d.n_requisiti }} requisiti in 8 aree, di cui **{{ d.n_essenziali }} essenziali** (usati ogni giorno dalla maggior parte degli enti o imposti da norme). Per ogni requisito: come lo fa Microsoft 365 e in quali piani (documentazione ufficiale Microsoft, citata alla lettera), da dove viene il requisito (Consip PRINCO 2 e 3, studio di Zurigo e BFH, Eraneos per DVS, PoC BOSS) e **come si prova**.

| area | requisiti | essenziali |
|---|---|---|
{% for a in d.aree %}{% assign ra = d.requisiti | where: "area", a %}{% assign ea = ra | where: "priorita", "essenziale" %}| {{ a }} | {{ ra.size }} | {{ ea.size }} |
{% endfor %}

Le priorità sono una stima di lavoro **[da verificare]** con dati d'uso reali degli enti. Il catalogo completo è in [`dati/riferimenti/m365/requisiti.yaml`]({{ site.repo }}/blob/main/dati/riferimenti/m365/requisiti.yaml).

## 2. Le alternative

Dieci alternative (decisione D-41), scelte con criteri fissati prima. La [selezione con i criteri propri del software open source]({{ '/riferimenti/selezione.html' | relative_url }}) ([#85]({{ site.repo }}/issues/85)) conferma otto delle dieci; **Carbonio** e **BlueMind** non superano i cancelli (politica di sicurezza; codice non misurabile) e restano qui solo come confronto; **EGroupware** entra tra le nove suite che li superano.

| alternativa | che cosa è | nota principale |
|---|---|---|
| **Nextcloud Hub + Nextcloud Office** | suite di file, collaborazione, posta (client), chat e video | la più disponibile in Italia: 9 servizi qualificati ACN (livello 1); acquisti di MAECI e Regione Veneto |
| **Stack tipo Schleswig-Holstein** | LibreOffice, Collabora, Open-Xchange, Nextcloud, Univention, Matrix, OpenTalk/Jitsi | il cambio più grande documentato da atti (oltre 40.000 caselle); problemi dichiarati dal Land |
| **openDesk** (ZenDiS, Germania) | suite integrata di componenti europei | provata dalla Confederazione svizzera (5,4 su 6); nessun fornitore in Italia |
| **Zextras Carbonio** (Italia) | posta, file, documenti, chat | *open core*: molte funzioni solo a pagamento; un servizio qualificato ACN |
| **La Suite numérique** (DINUM, Francia) | moduli dello Stato francese | non in vendita: codice da reinstallare; moduli in parte sperimentali |
| **Zimbra** | posta e collaborazione | 19 vulnerabilità sfruttate attivamente (CISA); unici servizi di posta open source ACN di livello 2 (Fastweb) |
| **Open-Xchange** (da solo) | posta, calendario, contatti, file | decine di migliaia di caselle pubbliche in Germania; nessun ente italiano trovato |
| **ONLYOFFICE** | documenti e collaborazione | nessun importatore da Microsoft 365; storia proprietaria opaca; editor enterprise con licenza proprietaria |
| **Twake Workplace** (Linagora, Francia) | posta, chat, file | accordo quadro francese fino a 50 M€; nessun numero d'uso pubblico |
| **BlueMind** (Francia) | posta e calendario, compatibile Outlook | Ministero degli Esteri francese; Outlook nativo solo con abbonamento |

**Open-Xchange, Zimbra e BlueMind** coprono posta e collaborazione: per lo stesso perimetro di Microsoft 365 vanno affiancati da file, documenti e chat (per esempio Nextcloud con Collabora). LibreOffice e Collabora Online sono il motore d'ufficio comune di più alternative.

Un fatto pesa su tutte: nel catalogo ACN i servizi open source di collaborazione qualificati sono a **livello 1** (dati ordinari), tranne i servizi di posta Zimbra di Fastweb a livello 2; Microsoft 365 e Google Workspace sono a **livello 2**. Per i dati critici l'alternativa va ospitata su un'infrastruttura qualificata adatta o in proprio, con le chiavi.

## 3. Copertura funzionale

Scala ripresa dallo studio di Zurigo e BFH: **nella suite**; **componente open source di terzi** (per esempio LibreOffice o Thunderbird); **componente della comunità**; **parziale** (che cosa manca è scritto); **non disponibile**; **non verificato** (nessuna fonte trovata: non si indovina).

| alternativa | coperti (su {{ d.n_requisiti }}) | parziali | non disponibili | non verificati | **essenziali coperti** (su {{ d.n_essenziali }}) | essenziali parziali |
|---|---|---|---|---|---|---|
{% for s in d.sintesi %}| {{ s.nome }} | {{ s.tutti.coperti }} | {{ s.tutti.parziale }} | {{ s.tutti.non_disponibile }} | {{ s.tutti.non_verificato }} | **{{ s.essenziali.coperti }}** | {{ s.essenziali.parziale }} |
{% endfor %}

**Il nucleo** ({{ d.n_nucleo }} requisiti: requisiti minimi Consip PRINCO, obblighi di legge, funzioni quotidiane; decisione D-42), verificato cella per cella contro la definizione del requisito, non contro tutte le funzioni di Microsoft 365. I requisiti non soddisfatti si chiudono quasi sempre con un componente open source standard o con il contratto del fornitore: le giornate necessarie sono nel costo (sezione 6).

| alternativa | nucleo soddisfatto (su {{ d.n_nucleo }}) | non soddisfatto | da provare in laboratorio | requisiti da chiudere |
|---|---|---|---|---|
{% for s in d.sintesi %}{% assign n = s.nucleo_verificato %}| {{ s.nome }} | **{{ n.soddisfatti }}** | {{ n.non_soddisfatti }} | {{ n.non_verificati }} | {{ n.elenco_no | join: ", " }} |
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

Modello di costo **versione 2** ([`strumenti/riferimenti/tco.py`]({{ site.repo }}/blob/main/strumenti/riferimenti/tco.py)), dopo una revisione indipendente che ha corretto doppi conteggi e perimetri (decisione D-42). Le regole:

- **Stesso perimetro:** Microsoft 365 è valutato come Office 365 E3 (suite, posta, file, collaborazione) più ciò che serve per i dati critici secondo l'ACN (passaggio a E5 per le chiavi gestite dall'ente e backup esterno), ai prezzi pagati dalle PA italiane (Comune di Firenze, convenzione Consip EA9, A). Sistema operativo e postazioni sono fuori perimetro per tutti.
- **Tre pilastri per ogni alternativa:** **in casa** (server comprati e gestiti), **IaaS** (server noleggiato), **SaaS** (servizio di un fornitore, se esiste). In casa e IaaS hanno la stessa gestione (servizi di un fornitore più una quota di personale dell'ente); cambia solo il ferro. Il software è libero: si pagano infrastruttura, gestione e, dove serve, piccole parti chiuse.
- **Rincari:** i listini Microsoft crescono di circa l'1% l'anno oltre l'inflazione (storia 2016-2026, deflazionata con l'indice Eurostat), fino al 4,8% nel caso alto; l'infrastruttura segue un suo andamento. Tutti i tassi sono reali, scontati al 4% reale.
- **Passaggio da Microsoft 365:** un [piano di uscita in 17 fasi]({{ site.repo }}/blob/main/dati/riferimenti/m365/uscita-m365.yaml), prudente, con le giornate per fase, i limiti documentati di Microsoft e i diritti del Data Act. Per ogni alternativa le fasi si riducono o crescono secondo i suoi strumenti di importazione. Si aggiungono le giornate per chiudere i requisiti del nucleo non coperti.
- **Tre viste:** **lock-in** (principale: il costo di passaggio è il costo di uscita del sistema che si lascia, come nello studio UNU-MERIT per la Commissione europea, e ogni soluzione porta il proprio costo di uscita a fine periodo); **prudente** (il passaggio pesa anche sull'alternativa); **«Microsoft 365 per sempre»** (solo per confronto: ignora che anche restare lascia un costo di uscita).

{% assign rs0 = t.risultati | where: "soluzione", "M365" | where: "anni", 5 %}
{% for sc in t.scenari %}{% assign m = rs0 | where: "scenario", sc.id | first %}
### Ente {{ sc.id }} ({{ sc.utenti }} utenti)

Microsoft 365: **{{ m.centrale.viste.lock_in.per_utente_anno }} €/utente/anno** a 5 anni nella vista lock-in; uscire da Microsoft 365 alla fine del periodo costerebbe circa **{{ m.centrale.uscita_a_fine_periodo | divided_by: sc.utenti }} € per utente** (stima centrale del piano di uscita).

| alternativa | pilastro | **lock-in, 5 anni** | prudente, 5 anni | prudente, 10 anni | ricorrenti, anno 1 |
|---|---|---|---|---|---|
{% assign r5 = t.risultati | where: "scenario", sc.id | where: "anni", 5 %}{% assign r10 = t.risultati | where: "scenario", sc.id | where: "anni", 10 %}{% for r in r5 %}{% if r.soluzione != "M365" %}{% assign x10 = r10 | where: "soluzione", r.soluzione | where: "pilastro", r.pilastro | first %}{% assign a1 = r.centrale.ricorrenti_anno1 %}| {{ r.soluzione }} | {{ r.pilastro | replace: "_", " " }} | **{{ r.centrale.viste.lock_in.per_utente_anno }} €** | {{ r.centrale.viste.prudente.per_utente_anno }} € | {{ x10.centrale.viste.prudente.per_utente_anno }} € | {{ a1["licenze e abbonamenti"] | plus: a1.infrastruttura | plus: a1["servizi di gestione"] | plus: a1.sicurezza | plus: a1["personale interno"] | divided_by: sc.utenti }} € |
{% endif %}{% endfor %}
| **Microsoft 365** | SaaS | **{{ m.centrale.viste.lock_in.per_utente_anno }} €** | {{ m.centrale.viste.prudente.per_utente_anno }} € | {% assign m10 = r10 | where: "soluzione", "M365" | first %}{{ m10.centrale.viste.prudente.per_utente_anno }} € | {% assign a1 = m.centrale.ricorrenti_anno1 %}{{ a1["licenze e abbonamenti"] | plus: a1.infrastruttura | plus: a1["servizi di gestione"] | plus: a1.sicurezza | plus: a1["personale interno"] | divided_by: sc.utenti }} € |
{% endfor %}

Valori centrali in €/utente/anno; i casi basso e alto e tutte le voci sono nei [dati]({{ site.repo }}/blob/main/docs/_data/tco_m365.json). Il caso «alto» mette insieme tutti i valori alti: è un limite, non lo scenario più probabile.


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
