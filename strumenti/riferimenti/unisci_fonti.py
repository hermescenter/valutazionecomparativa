#!/usr/bin/env python3
"""Unisce in dati/riferimenti/fonti.yaml le fonti raccolte in file YAML di ricerca (#81).

Uso: python3 strumenti/riferimenti/unisci_fonti.py lavoro/riferimenti/kb/casi-nord.yaml [...]
- id nuovo: la fonte si aggiunge;
- id già presente: i campi nuovi si aggiungono; le liste (numeri, dati_costo, citazioni, altri_url) si allungano
  senza doppioni; i campi già valorizzati restano e il nuovo valore va in «note_di_verifica» per la revisione umana.
Il file si riscrive in forma canonica (l'intestazione resta). Poi si lancia strumenti/riferimenti/fonti.py.
"""
import sys
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
P = R / "dati/riferimenti/fonti.yaml"
testo = P.read_text(encoding="utf-8")
intestazione = testo.split("\nversione:")[0] + "\n"
base = yaml.safe_load(testo)
per_id = {f["id"]: f for f in base["fonti"]}
LISTE = ("numeri", "dati_costo", "citazioni", "altri_url", "metodo", "copre")

aggiunte, aggiornate = 0, []
for nome in sys.argv[1:]:
    for x in yaml.safe_load(Path(nome).read_text(encoding="utf-8")).get("fonti", []):
        if x["id"] not in per_id:
            base["fonti"].append(x); per_id[x["id"]] = x; aggiunte += 1
            continue
        f = per_id[x["id"]]
        for k, v in x.items():
            if k == "id" or v in (None, "", []):
                continue
            if k in LISTE:
                f[k] = (f.get(k) or []) + [e for e in v if e not in (f.get(k) or [])]
            elif k not in f or f[k] in (None, "", []):
                f[k] = v
            elif f[k] != v:
                f.setdefault("note_di_verifica", []).append(f"{k} (da {Path(nome).name}): {v}")
        aggiornate.append(x["id"])

class Dumper(yaml.SafeDumper):
    pass
def stringa(d, s):
    lungo = len(s) > 60 or any(c in s for c in ":#'\"{}[],&*!|>%@`")
    return d.represent_scalar("tag:yaml.org,2002:str", s, style='"' if lungo else None)
Dumper.add_representer(str, stringa)
corpo = yaml.dump({k: v for k, v in base.items()}, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=10_000)
P.write_text(intestazione + corpo, encoding="utf-8")
print(f"{aggiunte} fonti aggiunte; aggiornate: {', '.join(aggiornate) or 'nessuna'}")
