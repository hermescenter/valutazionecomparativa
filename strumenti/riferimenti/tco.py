#!/usr/bin/env python3
"""Modello di costo complessivo (TCO) e di costo di uscita per i documenti di riferimento (#77, #75, #81).

Legge, per il documento <doc> (oggi: m365):
- dati/riferimenti/<doc>/soluzioni/*.yaml: un file per soluzione (l'incumbente e le alternative), blocco «economia»;
  il file dell'incumbente ha anche il blocco «generali» (costo di una giornata, costo di un FTE, tasso di sconto, orizzonte);
- dati/riferimenti/<doc>/scenari.yaml: taglie di ente.
Scrive docs/_data/tco_<doc>.json.  Uso: python3 strumenti/riferimenti/tco.py m365

Struttura (dalle fonti, vedi docs/riferimenti/fonti.html):
- voci ricorrenti e una tantum come Eraneos per DVS (CH-DVS-ERANEOS, § 3.2.5): niente «illusione della licenza»;
- il costo d'ingresso si conta solo per chi lascia l'incumbente; il costo di uscita appartiene al sistema che si lascia
  (UNU-MERIT 2006, p. 98) ed è calcolato a parte per ogni soluzione con le 8 categorie di Digdir (NO-DIGDIR-EXIT);
- valori attuali con il tasso di sconto; tre casi (basso, centrale, alto) per ogni parametro.
Ogni parametro porta fonte, autorevolezza e tipo di cifra; il risultato dice quanti parametri sono ipotesi.
"""
import json, sys
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
doc = next((a for a in sys.argv[1:] if not a.startswith("--")), "m365")
D = R / f"dati/riferimenti/{doc}"
sol = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((D / "soluzioni").glob("*.yaml"))]
scenari = yaml.safe_load((D / "scenari.yaml").read_text(encoding="utf-8"))
inc = next(s for s in sol if s["soluzione"].get("incumbente"))
ARM = yaml.safe_load((D / "armonizzazione.yaml").read_text(encoding="utf-8"))["comuni_alternative"] if (D / "armonizzazione.yaml").exists() else {}
MODO = "dossier" if "--dossier" in sys.argv else "armonizzato"
G = dict(inc["generali"].get("parametri", {}), orizzonte_anni=inc["generali"]["orizzonte_anni"])
CASI = ("basso", "centrale", "alto")
# Profilo di paese (#84): nucleo UE, Italia come estensione. Senza --paese=XX si usano i parametri nazionali italiani
# di M365.yaml (RGS). Con --paese=XX il costo del lavoro viene da Eurostat lc_lci_lev (NACE O; se manca, il proxy del paese).
PAESE = next((a.split("=", 1)[1].upper() for a in sys.argv if a.startswith("--paese=")), "IT")
if PAESE != "IT":
    P = yaml.safe_load((R / "dati/riferimenti/paesi.yaml").read_text(encoding="utf-8"))
    prof = P["ue"] if PAESE == "UE" else P["paesi"][PAESE]
    ora = float(prof["costo_orario_pa"]["valore"])
    ORE_GIORNO, ORE_ANNO = 7.2, 1600  # ipotesi dichiarate: 36 ore settimanali; ore lavorate davvero in un anno
    fonte = {"tipo_cifra": "dichiarata", "fonte": "EU-EUROSTAT-LC-LCI-LEV", "autorevolezza": "A"}
    G["costo_giornata_persona"] = {**fonte, **{c: ora * ORE_GIORNO for c in CASI}, "nota": f"Eurostat lc_lci_lev, {PAESE}, {ora} €/ora × {ORE_GIORNO} ore"}
    G["costo_fte_anno"] = {**fonte, **{c: ora * ORE_ANNO for c in CASI}, "nota": f"Eurostat lc_lci_lev, {PAESE}, {ora} €/ora × {ORE_ANNO} ore (ipotesi)"}
TIPI = {"misurata", "dichiarata", "stimata", "preventivo", "listino", "base d'asta", "offerta", "aggiudicata", "ipotesi"}
errori = []

def v(p, nome, caso):
    if not isinstance(p, dict) or any(k not in p for k in CASI + ("tipo_cifra",)):
        errori.append(f"{nome}: parametro incompleto"); return 0
    if p["tipo_cifra"] not in TIPI:
        errori.append(f"{nome}: tipo_cifra {p['tipo_cifra']}")
    if p["tipo_cifra"] != "ipotesi" and not (p.get("fonte") or p.get("fonte_url")):
        errori.append(f"{nome}: cifra senza fonte")
    if p["tipo_cifra"] != "ipotesi" and p.get("autorevolezza") == "D":
        errori.append(f"{nome}: fonte D non può reggere una cifra (D-40)")
    return float(p[caso] or 0)

def qualita(e):
    """Quanti parametri sono sostenuti da fonti A/B, quanti C, quanti ipotesi."""
    par = [p for k, p in e.items() if k != "uscita" and isinstance(p, dict)] + [x for x in (e.get("uscita") or {}).values() if isinstance(x, dict) and "centrale" in x]
    c = {"A/B": 0, "C": 0, "ipotesi": 0}
    for p in par:
        if p.get("tipo_cifra") == "ipotesi": c["ipotesi"] += 1
        elif p.get("autorevolezza") in ("A", "B"): c["A/B"] += 1
        else: c["C"] += 1
    return c

def parametri(e, nome, caso, taglia):
    out = {}
    for k, x in e.items():
        if k in ("uscita", "modalita") or not isinstance(x, dict):
            continue
        if "per_taglia" in x:
            if taglia not in x["per_taglia"]:
                errori.append(f"{nome}.{k}: per_taglia senza {taglia}"); continue
            x = x["per_taglia"][taglia]
        if "centrale" in x:
            out[k] = v(x, f"{nome}.{k}", caso)
    return out

def calcola(s, e, utenti, taglia, caso, anni):
    """e = blocco economico (con la modalità già applicata). Restituisce le tre viste del TCO."""
    nome = s["soluzione"]["id"]
    g = {k: v(G[k], f"generali.{k}", caso) for k in ("costo_giornata_persona", "costo_fte_anno", "tasso_sconto", "costo_giornata_esterna")}
    gg, r, ge = g["costo_giornata_persona"], g["tasso_sconto"], g["costo_giornata_esterna"]
    p = parametri(e, nome, caso, taglia)
    ric = {
        "licenze e abbonamenti": p.get("canone_utente_anno", 0) * utenti,
        "ospitalità e infrastruttura": p.get("ospitalita_utente_anno", 0) * utenti,
        "supporto e assistenza": p.get("supporto_utente_anno", 0) * utenti,
        "gestione interna": p.get("fte_gestione_per_1000", 0) * utenti / 1000 * g["costo_fte_anno"],
        "sicurezza e conformità aggiuntive": p.get("sicurezza_utente_anno", 0) * utenti,
    }
    # rincari documentati dei listini dell'incumbente (licenze e sicurezza vendute dal produttore), anno per anno
    if s["soluzione"].get("incumbente") and "rincaro_annuo_incumbente" not in G:
        errori.append("generali.rincaro_annuo_incumbente mancante (audit M-1)")
    esc = v(G["rincaro_annuo_incumbente"], "generali.rincaro_annuo_incumbente", caso) if s["soluzione"].get("incumbente") and "rincaro_annuo_incumbente" in G else 0.0
    soggetti = ric["licenze e abbonamenti"] + ric["sicurezza e conformità aggiuntive"]
    altri = sum(ric.values()) - soggetti
    ricorrenti = sum((soggetti * (1 + esc) ** (t - 1) + altri) / (1 + r) ** t for t in range(1, anni + 1))
    entra = {}
    if not s["soluzione"].get("incumbente"):
        canone_inc = v(inc["economia"]["canone_utente_anno"], "incumbente.canone_utente_anno", caso)
        entra = {
            "migrazione dei dati": p.get("migrazione_utente", 0) * utenti,
            "formazione": p.get("giorni_formazione_utente", 0) * utenti * gg,
            "progetto e integrazione": (p.get("giorni_progetto_fissi", 0) + p.get("giorni_progetto_per_1000", 0) * utenti / 1000) * ge,  # tariffe esterne (audit M-5)
            "calo di produttività": p.get("ore_produttivita_persa_utente", 0) * utenti * gg / 8,
            "doppio esercizio": p.get("mesi_doppio_esercizio", 0) / 12 * canone_inc * utenti,
        }
    usc = {}
    for cat, x in (e.get("uscita") or {}).items():
        if not (isinstance(x, dict) and "centrale" in x):
            continue  # note di sintesi, non parametri
        val = v(x, f"{nome}.uscita.{cat}", caso)
        usc[cat] = val * utenti * gg if "giorni" in str(x.get("unita", "")) else val * utenti
    usc_att = sum(usc.values()) / (1 + r) ** anni
    ing = sum(entra.values())
    viste = {
        # A. lock-in all'incumbente (UNU-MERIT 2006 p. 98; Teknologirådet 2002): il costo di passaggio è il costo di uscita
        #    del sistema che si lascia; ogni soluzione porta il proprio costo di uscita a fine periodo
        "lock_in": ricorrenti + usc_att,
        # B. prudente: il passaggio pesa sull'alternativa, più il costo di uscita di ciascuna (LG AgID, circ. 63/2013)
        "prudente": ricorrenti + ing + usc_att,
        # C. senza costo di uscita (solo come confronto)
        "senza_uscita": ricorrenti + ing,  # «Microsoft 365 per sempre»: non è un risultato (audit M-4)
    }
    return {"ricorrenti_anno": {k: round(x) for k, x in ric.items()}, "rincaro_annuo": esc,
            "una_tantum_ingresso": {k: round(x) for k, x in entra.items()}, "ingresso_totale": round(ing),
            "uscita": {k: round(x) for k, x in usc.items()}, "uscita_totale": round(sum(usc.values())), "uscita_per_utente": round(sum(usc.values()) / utenti),
            "viste": {k: {"totale": round(x), "per_utente_anno": round(x / utenti / anni)} for k, x in viste.items()}}

def varianti(s):
    e = s["economia"]
    base = {k: x for k, x in e.items() if k != "modalita"}
    out = [("predefinita", base)]
    for nome, par in (e.get("modalita") or {}).items():
        if isinstance(par, dict):
            out.append((nome, {**base, **{k: x for k, x in par.items() if isinstance(x, dict)}}))
    return out

ORIZZONTI = [5, 7, 10]
ris = []
for anni in ORIZZONTI:
    for sc in scenari["scenari"]:
        for s in sol:
            for mod, e in varianti(s):
                if MODO == "armonizzato" and not s["soluzione"].get("incumbente"):
                    e = {**e, **ARM}
                r = {"anni": anni, "scenario": sc["id"], "utenti": sc["utenti"], "soluzione": s["soluzione"]["id"], "nome": s["soluzione"]["nome"], "modalita": mod}
                for caso in CASI:
                    r[caso] = calcola(s, e, sc["utenti"], sc["id"], caso, anni)
                ris.append(r)
if errori:
    sys.exit("\n".join(sorted(set(errori))))
out = {"paese": PAESE, "modo": MODO, "armonizzazione": ARM, "aggiornato": scenari["aggiornato"], "orizzonti": ORIZZONTI, "viste": {"lock_in": "il costo di passaggio è il costo di uscita del sistema che si lascia (UNU-MERIT 2006, p. 98); ogni soluzione porta il proprio costo di uscita", "prudente": "il passaggio pesa sull'alternativa, più il costo di uscita di ciascuna", "senza_uscita": "solo per confronto"}, "scenari": scenari["scenari"],
       "soluzioni": [{"id": s["soluzione"]["id"], "nome": s["soluzione"]["nome"], "incumbente": bool(s["soluzione"].get("incumbente")),
                      "qualita_parametri": qualita(s["economia"])} for s in sol],
       "risultati": ris}
(R / f"docs/_data/tco_{doc}{'' if MODO == 'armonizzato' else '_dossier'}{'' if PAESE == 'IT' else '_' + PAESE.lower()}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
for r in ris:
    if r["anni"] != 5 and "--tutti" not in sys.argv:
        continue
    c = r["centrale"]["viste"]
    print(f"{r['anni']:2}a {r['scenario']:8} {r['nome'][:30]:30} {r['modalita'][:16]:16} €/u/a lock-in {c['lock_in']['per_utente_anno']:>5}  prudente {c['prudente']['per_utente_anno']:>5}  senza uscita {c['senza_uscita']['per_utente_anno']:>5}")
