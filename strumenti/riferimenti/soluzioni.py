#!/usr/bin/env python3
"""Somma la classifica per soluzione (dati/riferimenti/soluzioni.yaml) e scrive docs/_data/riferimenti.json (#73, #74).
Versione 0.1 del 15/12/2026. Uso: python3 strumenti/riferimenti/soluzioni.py (dopo classifica.py)."""
import csv, json
from datetime import date
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
righe = {r["id"]: r for r in csv.DictReader(l for l in (R / "dati/riferimenti/classifica.csv").open(encoding="utf-8") if not l.startswith("#"))}
conf = yaml.safe_load((R / "dati/riferimenti/soluzioni.yaml").read_text(encoding="utf-8"))
somma = lambda ps, k: sum(int(righe[p][k]) for p in ps)
sol = [{"id": s["id"], "nome": s["nome"], "richiesta": bool(s.get("richiesta")), "nota": s.get("nota", ""),
        "alternative": s["alternative"], "euro": somma(s["prodotti"], "euro_acquisti"), "cig": somma(s["prodotti"], "n_acquisti"),
        "massimali": somma(s["prodotti"], "euro_massimali")} for s in conf["soluzioni"]]
sol.sort(key=lambda x: -x["euro"])
for i, s in enumerate(sol, 1):
    s["n"] = i
    s["euro_m"] = f"{s['euro'] / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
fuori = [{"voci": ", ".join(righe[p]["nome"] for p in f["prodotti"]),
          "euro_m": f"{somma(f['prodotti'], 'euro_acquisti') / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", "."),
          "motivo": f["motivo"]} for f in conf["fuori"]]
(R / "docs/_data/riferimenti.json").write_text(json.dumps(
    {"aggiornato": date.today().strftime("%d/%m/%Y"), "nota_ea": conf["nota_ea"], "soluzioni": sol, "fuori": fuori,
     "totale_m": f"{sum(s['euro'] for s in sol) / 1e6:,.0f}".replace(",", ".")}, ensure_ascii=False, indent=1), encoding="utf-8")
for s in sol:
    print(s["n"], s["euro_m"], s["nome"])
