#!/usr/bin/env python3
"""Modello di costo complessivo (TCO) e di costo di uscita per i documenti di riferimento (#77, #75, #81).

Legge dati/riferimenti/<documento>/tco.yaml e scrive docs/_data/tco_<documento>.json.
Uso: python3 strumenti/riferimenti/tco.py m365

Struttura del modello (dalle fonti, vedi docs/riferimenti/fonti.html):
- voci ricorrenti e una tantum secondo Eraneos per DVS (CH-DVS-ERANEOS, § 3.2.5): niente «illusione della licenza»;
- costo di uscita con le 8 categorie di Digdir (NO-DIGDIR-EXIT);
- costo per postazione come la Cour des comptes (FR-COUR-COMPTES).
Ogni parametro ha tre valori (basso, centrale, alto), la fonte e il tipo di cifra. Il risultato è un intervallo, non un numero solo.
"""
import json, sys
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
doc = sys.argv[1] if len(sys.argv) > 1 else "m365"
m = yaml.safe_load((R / f"dati/riferimenti/{doc}/tco.yaml").read_text(encoding="utf-8"))
fonti = {f["id"] for f in yaml.safe_load((R / "dati/riferimenti/fonti.yaml").read_text(encoding="utf-8"))["fonti"]}

TIPI = {"misurata", "dichiarata", "stimata", "preventivo", "listino", "base d'asta", "offerta", "aggiudicata", "ipotesi"}
errori = []
def valore(p, nome, caso):
    """p = {basso, centrale, alto, fonte, tipo_cifra}; restituisce il valore del caso."""
    for k in ("basso", "centrale", "alto", "tipo_cifra"):
        if k not in p:
            errori.append(f"{nome}: manca {k}")
            return 0
    if p["tipo_cifra"] not in TIPI:
        errori.append(f"{nome}: tipo_cifra {p['tipo_cifra']}")
    if p["tipo_cifra"] != "ipotesi" and p.get("fonte") not in fonti:
        errori.append(f"{nome}: fonte {p.get('fonte')} non in fonti.yaml")
    return p[caso]

g = m["generali"]          # parametri comuni: costo giornata, ore annue, tasso di sconto, orizzonte
anni = g["orizzonte_anni"]

def attualizza(flusso_annuo, tasso):
    return sum(flusso_annuo / (1 + tasso) ** t for t in range(1, anni + 1))

def calcola(sol, utenti, caso, da_m365):
    gv = {k: valore(v, f"generali.{k}", caso) for k, v in g["parametri"].items()}
    p = {k: valore(v, f"{sol['id']}.{k}", caso) for k, v in sol["parametri"].items()}
    gg = gv["costo_giornata_persona"]
    fte = gv["costo_fte_anno"]
    # ricorrenti, per anno
    ric = {
        "licenze e abbonamenti": p["canone_utente_anno"] * utenti,
        "ospitalità e infrastruttura": p.get("ospitalita_utente_anno", 0) * utenti,
        "supporto e assistenza": p.get("supporto_utente_anno", 0) * utenti,
        "gestione interna": p.get("fte_gestione_per_1000", 0) * utenti / 1000 * fte,
        "sicurezza e conformità aggiuntive": p.get("sicurezza_utente_anno", 0) * utenti,
    }
    # una tantum, all'ingresso (solo se si parte da Microsoft 365 e si cambia)
    entra = {}
    if da_m365 and sol["id"] != "m365":
        entra = {
            "migrazione dei dati": p.get("migrazione_utente", 0) * utenti,
            "formazione": p.get("giorni_formazione_utente", 0) * utenti * gg,
            "progetto e integrazione": p.get("giorni_progetto_fissi", 0) * gg + p.get("giorni_progetto_per_1000", 0) * utenti / 1000 * gg,
            "calo di produttività": p.get("ore_produttivita_persa_utente", 0) * utenti * gg / 8,
            "doppio esercizio": p.get("mesi_doppio_esercizio", 0) / 12 * gv["canone_m365_utente_anno"] * utenti,
        }
    tot_ric = attualizza(sum(ric.values()), gv["tasso_sconto"])
    tot = tot_ric + sum(entra.values())
    return {"ricorrenti_anno": {k: round(v) for k, v in ric.items()},
            "una_tantum": {k: round(v) for k, v in entra.items()},
            "totale": round(tot), "per_utente_anno": round(tot / utenti / anni)}

def uscita(sol, utenti, caso):
    """Costo di uscita dalla soluzione alla fine dell'orizzonte, con le 8 categorie di Digdir."""
    gg = valore(g["parametri"]["costo_giornata_persona"], "generali.costo_giornata_persona", caso)
    u = sol.get("uscita", {})
    voci = {}
    for cat, par in u.items():
        v = valore(par, f"{sol['id']}.uscita.{cat}", caso)
        voci[cat] = round(v * utenti * gg) if par.get("unita") == "giorni_per_utente" else round(v * utenti)
    return {"voci": voci, "totale": sum(voci.values())}

risultati = []
for s in m["scenari"]:
    for sol in m["soluzioni"]:
        for da in (True, False):
            r = {"scenario": s["id"], "utenti": s["utenti"], "soluzione": sol["id"], "nome": sol["nome"], "da_m365": da}
            for caso in ("basso", "centrale", "alto"):
                r[caso] = calcola(sol, s["utenti"], caso, da)
                r[caso]["uscita"] = uscita(sol, s["utenti"], caso)
            risultati.append(r)
if errori:
    sys.exit("\n".join(sorted(set(errori))))
(R / f"docs/_data/tco_{doc}.json").write_text(json.dumps(
    {"versione": m["versione"], "aggiornato": m["aggiornato"], "orizzonte_anni": anni,
     "scenari": m["scenari"], "soluzioni": [{"id": x["id"], "nome": x["nome"]} for x in m["soluzioni"]],
     "risultati": risultati}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
for r in risultati:
    if r["da_m365"]:
        print(f"{r['scenario']:8} {r['nome']:28} {r['basso']['totale']:>12,} {r['centrale']['totale']:>12,} {r['alto']['totale']:>12,}  uscita {r['centrale']['uscita']['totale']:>11,}")
