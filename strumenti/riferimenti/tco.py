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
if MODO == "armonizzato":
    for s in sol:
        if not s["soluzione"].get("incumbente"):
            s["economia"] = {**s["economia"], **ARM}
G = dict(inc["generali"].get("parametri", {}), orizzonte_anni=inc["generali"]["orizzonte_anni"])
CASI = ("basso", "centrale", "alto")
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

def calcola(s, utenti, caso):
    e, nome = s["economia"], s["soluzione"]["id"]
    g = {k: v(G[k], f"generali.{k}", caso) for k in ("costo_giornata_persona", "costo_fte_anno", "tasso_sconto", "orizzonte_anni")}
    anni, gg = int(g["orizzonte_anni"]), g["costo_giornata_persona"]
    p = {k: v(x, f"{nome}.{k}", caso) for k, x in e.items() if k != "uscita" and isinstance(x, dict) and "centrale" in x}
    ric = {
        "licenze e abbonamenti": p.get("canone_utente_anno", 0) * utenti,
        "ospitalità e infrastruttura": p.get("ospitalita_utente_anno", 0) * utenti,
        "supporto e assistenza": p.get("supporto_utente_anno", 0) * utenti,
        "gestione interna": p.get("fte_gestione_per_1000", 0) * utenti / 1000 * g["costo_fte_anno"],
        "sicurezza e conformità aggiuntive": p.get("sicurezza_utente_anno", 0) * utenti,
    }
    fatt = sum(1 / (1 + g["tasso_sconto"]) ** t for t in range(1, anni + 1))
    entra = {}
    if not s["soluzione"].get("incumbente"):
        canone_inc = v(inc["economia"]["canone_utente_anno"], "incumbente.canone_utente_anno", caso)
        entra = {
            "migrazione dei dati": p.get("migrazione_utente", 0) * utenti,
            "formazione": p.get("giorni_formazione_utente", 0) * utenti * gg,
            "progetto e integrazione": (p.get("giorni_progetto_fissi", 0) + p.get("giorni_progetto_per_1000", 0) * utenti / 1000) * gg,
            "calo di produttività": p.get("ore_produttivita_persa_utente", 0) * utenti * gg / 8,
            "doppio esercizio": p.get("mesi_doppio_esercizio", 0) / 12 * canone_inc * utenti,
        }
    usc = {}
    for cat, x in (e.get("uscita") or {}).items():
        if not (isinstance(x, dict) and "centrale" in x):
            continue  # note di sintesi, non parametri
        val = v(x, f"{nome}.uscita.{cat}", caso)
        u = str(x.get("unita", ""))
        usc[cat] = val * utenti * gg if "giorni" in u else val * utenti
    tot = sum(ric.values()) * fatt + sum(entra.values())
    # LG AgID e circ. 63/2013: il TCO comprende il costo di uscita; lo si mette alla fine dell'orizzonte, attualizzato
    usc_att = sum(usc.values()) / (1 + g["tasso_sconto"]) ** anni
    return {"ricorrenti_anno": {k: round(x) for k, x in ric.items()}, "una_tantum_ingresso": {k: round(x) for k, x in entra.items()},
            "totale_attualizzato": round(tot), "per_utente_anno": round(tot / utenti / anni),
            "uscita": {k: round(x) for k, x in usc.items()}, "uscita_totale": round(sum(usc.values())),
            "uscita_per_utente": round(sum(usc.values()) / utenti),
            "totale_con_uscita": round(tot + usc_att), "per_utente_anno_con_uscita": round((tot + usc_att) / utenti / anni)}

ris = []
for sc in scenari["scenari"]:
    for s in sol:
        r = {"scenario": sc["id"], "utenti": sc["utenti"], "soluzione": s["soluzione"]["id"], "nome": s["soluzione"]["nome"]}
        for caso in CASI:
            r[caso] = calcola(s, sc["utenti"], caso)
        ris.append(r)
if errori:
    sys.exit("\n".join(sorted(set(errori))))
out = {"modo": MODO, "armonizzazione": ARM, "aggiornato": scenari["aggiornato"], "orizzonte_anni": int(G["orizzonte_anni"]["centrale"]), "scenari": scenari["scenari"],
       "soluzioni": [{"id": s["soluzione"]["id"], "nome": s["soluzione"]["nome"], "incumbente": bool(s["soluzione"].get("incumbente")),
                      "qualita_parametri": qualita(s["economia"])} for s in sol],
       "risultati": ris}
(R / f"docs/_data/tco_{doc}{'' if MODO == 'armonizzato' else '_dossier'}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
for r in ris:
    c = r["centrale"]
    print(f"{r['scenario']:8} {r['nome'][:34]:34} TCO {r['basso']['totale_attualizzato']:>12,} {c['totale_attualizzato']:>12,} {r['alto']['totale_attualizzato']:>12,}  €/u/a {c['per_utente_anno']:>5}  uscita/u {c['uscita_per_utente']:>5}  con uscita €/u/a {c['per_utente_anno_con_uscita']:>5}")
