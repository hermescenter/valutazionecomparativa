#!/usr/bin/env python3
"""Esporta per il sito la selezione delle alternative open source (#85): dati/riferimenti/selezione/registro.yaml -> docs/_data/selezione.json.
Le misure si rifanno con dati/riferimenti/selezione/misura.py (rete, circa 1,5 ore) e valuta.py (senza rete)."""
import json
from pathlib import Path
import yaml
R = Path(__file__).resolve().parents[2]
d = yaml.safe_load((R / "dati/riferimenti/selezione/registro.yaml").read_text(encoding="utf-8"))
cand = d["candidati"] if isinstance(d["candidati"], list) else list(d["candidati"].values())
uscita = {"data": str(d["data"]), "cancelli": d["cancelli"], "pesi": d["pesi"], "nomi_criteri": d.get("nomi_criteri", {}),
          "suite": d["classifica_suite"], "componenti": d["classifica_componenti"], "attuali_10": d["attuali_10"],
          "esclusi": [{"id": c["id"], "nome": c["nome"], "cancelli_falliti": c.get("cancelli_falliti", [])} for c in cand if not c.get("supera_cancelli")],
          "n_candidati": len(cand), "n_superano": sum(1 for c in cand if c.get("supera_cancelli")), "n_voci_registro": len(d["registro"])}
(R / "docs/_data/selezione.json").write_text(json.dumps(uscita, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print(uscita["n_candidati"], "candidati,", uscita["n_superano"], "superano i cancelli,", uscita["n_voci_registro"], "voci di registro")
