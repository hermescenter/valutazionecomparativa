#!/usr/bin/env python3
"""Controlla la base dati delle fonti dei documenti di riferimento e la esporta per il sito (#80, #76).

Legge dati/riferimenti/fonti.yaml, verifica campi e valori ammessi, scrive docs/_data/fonti.json.
Uso: python3 strumenti/riferimenti/fonti.py
"""
import json, re, sys
from collections import Counter
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
base = yaml.safe_load((R / "dati/riferimenti/fonti.yaml").read_text(encoding="utf-8"))

AMBITI = {a["id"]: a for a in base["ambiti"]}
METODO = base["metodo"]  # componenti del metodo: sigla -> nome
INDIPENDENZA = set(base["indipendenza"])
COPRE = {"m365", "gw"}
TIPI_CIFRA = {"misurata", "dichiarata", "stimata", "preventivo", "listino", "base d'asta", "offerta", "aggiudicata"}
AUTOREVOLEZZA = {"A": "norma, decisione, atto ufficiale, organo di controllo", "B": "studio pubblico o accademico con metodo esplicito", "C": "documentazione del produttore sul proprio prodotto", "D": "stampa, associazioni, studi pagati da un produttore"}
OBBLIGATORI = ["autorevolezza", "id", "titolo", "ente", "paese", "data", "url", "tipo", "indipendenza", "ambito", "copre", "metodo", "verificato", "sintesi", "uso"]

errori, ids = [], Counter()
for f in base["fonti"]:
    fid = f.get("id", "?")
    ids[fid] += 1
    for k in OBBLIGATORI:
        if k not in f or (k != "copre" and f[k] in (None, "", [])):
            errori.append(f"{fid}: manca {k}")
    if f.get("ambito") not in AMBITI:
        errori.append(f"{fid}: ambito sconosciuto {f.get('ambito')}")
    if f.get("indipendenza") not in INDIPENDENZA:
        errori.append(f"{fid}: indipendenza sconosciuta {f.get('indipendenza')}")
    if not set(f.get("copre", [])) <= COPRE:
        errori.append(f"{fid}: copre ammette solo {sorted(COPRE)}")
    if not set(f.get("metodo", [])) <= set(METODO):
        errori.append(f"{fid}: componente del metodo sconosciuta in {f.get('metodo')}")
    for u in [f.get("url", "")] + [a["url"] for a in f.get("altri_url", [])]:
        if not re.match(r"https://", u or ""):
            errori.append(f"{fid}: url non https: {u}")
    for c in f.get("dati_costo", []) or []:
        for k in ("voce", "valore", "unita", "tipo_cifra"):
            if c.get(k) in (None, ""):
                errori.append(f"{fid}: dati_costo senza {k}: {c}")
        if c.get("tipo_cifra") and c["tipo_cifra"] not in TIPI_CIFRA:
            errori.append(f"{fid}: tipo_cifra sconosciuto {c['tipo_cifra']}")
    if f.get("autorevolezza") not in AUTOREVOLEZZA:
        errori.append(f"{fid}: autorevolezza deve essere A, B, C o D")
    if f.get("verificato") is False and f.get("autorevolezza") != "D":
        errori.append(f"{fid}: una fonte non verificata sull'originale è al massimo D")
    v = f.get("verificato")
    if v is not False and not re.match(r"\d{4}-\d{2}-\d{2}$", str(v)):
        errori.append(f"{fid}: verificato deve essere una data AAAA-MM-GG oppure false")
errori += [f"{i}: id ripetuto" for i, n in ids.items() if n > 1]
if errori:
    sys.exit("\n".join(errori))

def gg(d):
    d = str(d)
    return "/".join(reversed(d.split("-")))

fonti = []
for f in base["fonti"]:
    f = dict(f)
    f["verificato_il"] = gg(f["verificato"]) if f["verificato"] else ""
    f["data_it"] = gg(f["data"])
    f["metodo_nomi"] = [METODO[m] for m in f["metodo"]]
    fonti.append(f)

uscita = {
    "versione": base["versione"], "aggiornato": gg(base["aggiornato"]),
    "metodo": METODO, "ambiti": base["ambiti"], "autorevolezza": AUTOREVOLEZZA,
    "fonti": fonti,
    "conteggi": {"fonti": len(fonti), "verificate": sum(1 for f in fonti if f["verificato"]),
                 "paesi": len({f["paese"] for f in fonti}),
                 "per_autorevolezza": {k: sum(1 for f in fonti if f["autorevolezza"] == k) for k in AUTOREVOLEZZA}},
}
(R / "docs/_data/fonti.json").write_text(json.dumps(uscita, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
c = uscita["conteggi"]
print(f"{c['fonti']} fonti, {c['verificate']} verificate, {c['paesi']} paesi -> docs/_data/fonti.json")
