---
title: "About this project (English)"
description: "Valutazione Comparativa explained in English: an open project that helps Italian public administrations carry out and publish the comparative evaluation of software required by Article 68 of the Italian Digital Administration Code, favouring reuse and open source. The site itself is in Italian."
lang: en
last_modified_at: 2026-12-21
---
{% assign c = site.data.corpo %}{% assign f = site.data.fonti %}
# Valutazione Comparativa: the project in English

<div class="vc-missione mb-4" markdown="1">
**This page is the only English page of the site.** Valutazione Comparativa works for Italian public administrations, under Italian law, so **everything else on this site, the data and the documents are in Italian**. This page explains what the project is, what it does and where to find things, so that English speakers can follow it, reuse it or get in touch.
</div>

## What it is

**Valutazione Comparativa** (Italian for *comparative evaluation*) is an open initiative promoted by [Hermes Center](https://hermescenter.org/), an Italian non-profit for transparency and digital rights.

In Italy, before buying software, a public administration must compare the possible solutions and give reasons for its choice: first **reuse** of software already owned by another administration, then **open source**, and only if neither fits, **proprietary** software. This is required by **Article 68 of the Digital Administration Code** (*Codice dell'amministrazione digitale*, CAD) and detailed in the **AgID guidelines** on software acquisition and reuse (AgID is the national digital agency). Today there is no obligation to publish this evaluation, so it is hard to know whether it is done, and how well. A pending reform of the CAD would make publication mandatory, following a standard model.

The project's mission: give public administrations the tools to carry out these evaluations well, in line with reuse, open source and economic efficiency; measure what they actually do; and build and share open knowledge. **We do not sell software and we do not replace the administrations' choices.**

## What it does

1. **Database of evaluations.** We look for comparative evaluations published by Italian public bodies, in their transparency sections and procurement acts, and keep them in an open database with the source of each document.
2. **Measuring.** We link software purchases recorded by the national anti-corruption authority (ANAC, procurement codes called CIG) to the acts that decide them, and measure how many cite Article 68 or contain a real comparison{% if c.cig_nel_corpo %} ({{ c.cig_nel_corpo }} purchases in the current corpus){% endif %}.
3. **Requirements and quality scale.** A set of requirements, derived from the CAD and the AgID guidelines, defines what a good comparative evaluation contains, with a 0–3 quality scale. It is used both to assess existing documents and to write new ones.
4. **Instructions for AI assistants.** «Skills» (instructions for large language models) that assess an evaluation against the law and the guidelines, and help write a new one. Results are always reviewed by people.
5. **Reference evaluations.** Ready-made, fully sourced comparative evaluations for the proprietary suites public bodies buy most, starting with **Microsoft 365** and then **Google Workspace**. The Microsoft 365 draft compares it, requirement by requirement, with ten open source alternatives (Nextcloud, openDesk, the Schleswig-Holstein stack, La Suite numérique, Open-Xchange, Zimbra, ONLYOFFICE, Twake, Carbonio, BlueMind). It also computes the total cost of ownership for three deployment models (on premises, rented infrastructure, software as a service) and the cost of leaving Microsoft 365, using a detailed 17-phase exit plan.
6. **Knowledge base of sources.** {% if f.conteggi %}{{ f.conteggi.fonti }} sources from {{ f.conteggi.paesi }} countries{% else %}A growing set of sources{% endif %} on Microsoft 365, Google Workspace, migrations, costs and exit: laws, court and authority decisions, audit reports, parliamentary records, studies. Each is graded A–D for authority and checked against the original, with page and quotation.
7. **Open source selection method.** Alternatives are chosen with recognised open source evaluation frameworks (QSOS, OpenBRR, OSMM, CHAOSS community-health metrics, OpenSSF Scorecard, ISO/IEC 25010, alongside the AgID guidelines), with exclusion gates and a public register of every decision.
8. **Freedom of information requests.** Using [Accesso Civico Online](https://github.com/hermescenter/accessociviconline), a Hermes Center tool, we will ask public bodies for evaluations they have not published. No request is sent without legal review and Hermes Center's approval.
9. **Community.** A Telegram group, a public activity log and public tickets.

## How it works

- **Everything is public**: code, data, decisions with date and reason, and one GitHub ticket per piece of work, in the [repository]({{ site.repo }}).
- **Sources first**: every statement about law or data has a link to a primary source, or is marked *[da verificare]* (to be verified).
- **Open licences**: code under [GNU AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html); data, texts and documentation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); logo and images under CC BY 4.0.
- **Not only Italy**: several EU member states have similar rules on evaluating software before buying it. Our analysis of the European situation (in Italian) is on the page [In Europa]({{ '/europa.html' | relative_url }}). The methods and much of the evidence used here, from Swiss, German, French, Dutch and Nordic sources, are not specific to Italy.

## What you will find on the site (in Italian)

| page | what it contains |
|---|---|
| [Home]({{ '/' | relative_url }}) | mission, lines of work, objectives |
| [Chi siamo]({{ '/chi-siamo.html' | relative_url }}) | who we are, supporting organisations, licences, projects we reuse |
| [Roadmap]({{ '/roadmap.html' | relative_url }}) | phases and status of every objective |
| [Base dati]({{ '/base-dati.html' | relative_url }}) | the database of evaluations and purchases |
| [Numeri]({{ '/numeri.html' | relative_url }}) | first measurements |
| [Cruscotto]({{ '/cruscotto.html' | relative_url }}) | dashboard |
| [Requisiti]({{ '/requisiti.html' | relative_url }}) | requirements and quality scale for an evaluation |
| [Skill]({{ '/skill.html' | relative_url }}) | instructions for AI assistants |
| [Documenti di riferimento]({{ '/riferimenti.html' | relative_url }}) | programme of reference evaluations |
| [Microsoft 365]({{ '/riferimenti/microsoft-365.html' | relative_url }}) | the Microsoft 365 reference evaluation (draft) |
| [Fonti e metodo]({{ '/riferimenti/fonti.html' | relative_url }}) | the knowledge base of sources |
| [Selezione]({{ '/riferimenti/selezione.html' | relative_url }}) | open source selection method and register |
| [Fonti e norme]({{ '/ricerca/fonti.html' | relative_url }}) | Italian legal framework |
| [In Europa]({{ '/europa.html' | relative_url }}) | the European picture |
| [Registro]({{ '/registro.html' | relative_url }}) | public activity log |
| [Comunità]({{ '/comunita.html' | relative_url }}) and [Aderisci]({{ '/aderisci.html' | relative_url }}) | community and how organisations can support the project |

The structured data (YAML, JSON, CSV) in the [repository]({{ site.repo }}) has Italian field names and texts. Automatic translation works reasonably well on the pages and on the data.

## Contact

- Open a ticket on [GitHub]({{ site.repo }}/issues) (English is fine).
{% if site.telegram != "" %}- Join the [Telegram group]({{ site.telegram }}) (Italian-speaking).{% endif %}
- Hermes Center: [hermescenter.org](https://hermescenter.org/).
