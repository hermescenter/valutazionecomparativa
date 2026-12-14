#!/usr/bin/env python3
"""Primi numeri del corpo degli atti (#53): da dati/export/corpo.csv a docs/_data/corpo.json (pagina docs/numeri.md).

Conta solo i CIG con un atto che cita il CIG (esito_recupero = atto) e, per i numeri principali, solo quelli del campione
stratificato (fonte = campione): le altre fonti non sono casuali e stanno in una tabella a parte.
I segnali sono ricerche di testo (strumenti/corpo/corpo.py, «segnali»): dicono se l'atto CITA qualcosa, non se la
valutazione è stata fatta bene. Uso: python3 strumenti/corpo/numeri.py
"""
import collections
import csv
import datetime as dt
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CSV = REPO / "dati/export/corpo.csv"
OUT = REPO / "docs/_data/corpo.json"
SEGNALI = ["art68", "valutazione_comparativa", "riuso_catalogo", "comma_1ter", "open_source"]
MACRO = {"Piemonte": "Nord-Ovest", "Valle": "Nord-Ovest", "Lombardia": "Nord-Ovest", "Liguria": "Nord-Ovest",
         "Trentino": "Nord-Est", "Veneto": "Nord-Est", "Friuli": "Nord-Est", "Emilia": "Nord-Est",
         "Toscana": "Centro", "Umbria": "Centro", "Marche": "Centro", "Lazio": "Centro",
         "Abruzzo": "Sud", "Molise": "Sud", "Campania": "Sud", "Puglia": "Sud", "Basilicata": "Sud", "Calabria": "Sud",
         "Sicilia": "Isole", "Sardegna": "Isole"}
NOMI_CAT = {}


def pct(a, b):
    return round(100 * a / b, 1) if b else 0.0


def macro(r):
    return next((v for k, v in MACRO.items() if (r or "").startswith(k)), "non nota")


def tabella(rr, chiave, minimo=1, massimo=None):
    g = collections.defaultdict(list)
    for r in rr:
        g[chiave(r) or "non noto"].append(r)
    out = []
    for k, v in sorted(g.items(), key=lambda kv: -len(kv[1])):
        if len(v) < minimo:
            continue
        d = {"voce": NOMI_CAT.get(k, k), "atti": len(v)}
        for s in SEGNALI:
            n = sum(1 for r in v if r[s] == "1")
            d[s] = n
            d[s + "_pct"] = pct(n, len(v))
        out.append(d)
    return out[:massimo] if massimo else out


def main():
    import yaml
    cats = yaml.safe_load((REPO / "strumenti/corpo/categorie.yaml").read_text(encoding="utf-8"))
    NOMI_CAT.update({c["codice"]: c["nome"] for c in cats["categorie"]})
    righe = [r for r in csv.DictReader(l for l in open(CSV, encoding="utf-8") if not l.startswith("#"))]
    cercati = [r for r in righe if r["fonte"] == "campione"]
    tutti = [r for r in righe if r["esito_recupero"] == "atto"]
    # i numeri principali valgono solo per il campione: i documenti della base dati sono stati raccolti proprio
    # perché parlano di valutazione comparativa, quelli dell'Osservatorio con ricerche mirate (soprattutto cloud)
    atti = [r for r in tutti if r["fonte"] == "campione"]
    esiti = collections.Counter(r["esito_recupero"] for r in cercati)
    tot = {s: sum(1 for r in atti if r[s] == "1") for s in SEGNALI}
    almeno = sum(1 for r in atti if r["art68"] == "1" or r["valutazione_comparativa"] == "1")
    d = {
        "aggiornato": dt.date.today().isoformat(),
        "cig_nel_corpo": len(righe),
        "cig_cercati": len(cercati),
        "cig_con_atto": len(atti),
        "recupero_pct": pct(sum(1 for r in cercati if r["esito_recupero"] == "atto"), len(cercati)),
        "esiti": [{"esito": k, "cig": v, "pct": pct(v, len(cercati))} for k, v in esiti.most_common()],
        "cig_con_atto_tutte_le_fonti": len(tutti),
        "per_fonte": tabella(tutti, lambda r: {"campione": "campione stratificato", "spesa_ict": "atti già scaricati dall'Osservatorio sulla spesa ICT",
                                                "base_dati": "documenti della nostra base dati (raccolti perché parlano di valutazione comparativa)"}.get(r["fonte"], r["fonte"])),
        "segnali": {s: {"n": n, "pct": pct(n, len(atti))} for s, n in tot.items()},
        "art68_o_valutazione": {"n": almeno, "pct": pct(almeno, len(atti))},
        "importo_atti": round(sum(float(r["importo"] or 0) for r in atti)),
        "per_categoria": tabella(atti, lambda r: r["categoria"]),
        "per_classe": tabella(atti, lambda r: r["classe"]),
        "per_tipo_ente": tabella(atti, lambda r: r["tipo_ente"], massimo=12),
        "per_area": tabella(atti, lambda r: macro(r["regione"])),
        "per_fornitore": tabella(atti, lambda r: r["fornitore"].upper()[:60], minimo=3, massimo=15),
        "per_tipo_atto": tabella(atti, lambda r: r["tipo_atto"]),
    }
    OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"numeri: {len(atti)} CIG con atto, art. 68 {tot['art68']} ({d['segnali']['art68']['pct']} %), "
          f"valutazione comparativa {tot['valutazione_comparativa']} ({d['segnali']['valutazione_comparativa']['pct']} %), "
          f"recupero {d['recupero_pct']} % su {len(cercati)} CIG cercati -> {OUT.relative_to(REPO)}")


if __name__ == "__main__":
    main()
