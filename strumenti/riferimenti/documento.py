#!/usr/bin/env python3
"""Compone i dati del documento di riferimento <doc> per il sito (#77).

Legge dati/riferimenti/<doc>/requisiti.yaml e dati/riferimenti/<doc>/soluzioni/*.yaml (scheda, matrice, economia),
controlla che ogni soluzione abbia una voce per ogni requisito e che ogni stato positivo abbia una fonte,
scrive docs/_data/doc_<doc>.json (la pagina lo legge insieme a tco_<doc>.json).
Uso: python3 strumenti/riferimenti/documento.py m365
"""
import json, sys
from collections import Counter
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
doc = sys.argv[1] if len(sys.argv) > 1 else "m365"
D = R / f"dati/riferimenti/{doc}"
req = yaml.safe_load((D / "requisiti.yaml").read_text(encoding="utf-8"))
sol = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((D / "soluzioni").glob("*.yaml"))]
alt = [s for s in sol if not s["soluzione"].get("incumbente")]
STATI = ["nella_suite", "componente_open_terzi", "componente_comunita", "parziale", "non_disponibile", "non_verificato"]
COPERTO = {"nella_suite", "componente_open_terzi", "componente_comunita"}
errori = []

righe = []
for r in req["requisiti"]:
    riga = {"id": r["id"], "area": r["area"], "requisito": r["requisito"], "priorita": r["priorita_pa"] if isinstance(r["priorita_pa"], str) else r["priorita_pa"].get("livello"), "classe": r.get("classe", ""),
            "m365": r.get("dettaglio", ""), "fonte_m365": (r.get("fonte_m365") or [{}])[0].get("url", ""), "prova": r.get("misurabile", ""), "soluzioni": {}}
    for s in alt:
        sid = s["soluzione"]["id"]
        m = s["matrice"].get(r["id"])
        if not m:
            errori.append(f"{sid}: manca {r['id']}"); continue
        if m["stato"] not in STATI:
            errori.append(f"{sid}.{r['id']}: stato {m['stato']}")
        f = m.get("fonti") or []
        if m["stato"] in COPERTO | {"parziale"} and not f:
            errori.append(f"{sid}.{r['id']}: stato {m['stato']} senza fonte")
        if f and all(x.get("autorevolezza") == "D" for x in f) and m["stato"] != "non_verificato":
            errori.append(f"{sid}.{r['id']}: solo fonti D (D-40)")
        riga["soluzioni"][sid] = {"stato": m["stato"], "come": m.get("come", ""),
                                 "fonti": [{"url": x.get("url", ""), "aut": x.get("autorevolezza", ""), "rif": x.get("rif", "")} for x in f[:3]]}
    righe.append(riga)

def conta(sid, filtro=lambda r: True):
    c = Counter(r["soluzioni"][sid]["stato"] for r in righe if filtro(r) and sid in r["soluzioni"])
    return {s: c.get(s, 0) for s in STATI} | {"coperti": sum(c.get(s, 0) for s in COPERTO)}

aree = list(dict.fromkeys(r["area"] for r in righe))
# verifica del nucleo contro la definizione del requisito (D-42): «si» = soddisfa il nucleo anche se lo stato pieno è parziale
NV = yaml.safe_load((D / "nucleo-verifica.yaml").read_text(encoding="utf-8")) if (D / "nucleo-verifica.yaml").exists() else {}
def nucleo(sid):
    cop = [r for r in righe if r["classe"] == "nucleo" and r["soluzioni"].get(sid, {}).get("stato") in COPERTO]
    v = NV.get(sid) or {}
    si = [k for k, x in v.items() if str(x.get("nucleo_soddisfatto")).lower() in ("si", "sì", "true")]
    no = [k for k, x in v.items() if str(x.get("nucleo_soddisfatto")).lower() in ("no", "false")]
    nv = [k for k, x in v.items() if str(x.get("nucleo_soddisfatto")).lower() == "non_verificato"]
    for r in righe:
        x = v.get(r["id"])
        if x and sid in r["soluzioni"]:
            r["soluzioni"][sid]["nucleo"] = str(x.get("nucleo_soddisfatto"))
            r["soluzioni"][sid]["nucleo_motivo"] = x.get("motivo", "")
            se = x.get("se_no") or {}
            if se:
                r["soluzioni"][sid]["come_coprirlo"] = se.get("come_coprirlo", "")
    return {"soddisfatti": len(cop) + len(si), "non_soddisfatti": len(no), "non_verificati": len(nv), "elenco_no": no}
sintesi = []
for s in alt:
    sid = s["soluzione"]["id"]
    sintesi.append({"id": sid, "nome": s["soluzione"]["nome"], "tutti": conta(sid), "essenziali": conta(sid, lambda r: r["priorita"] == "essenziale"),
                    "nucleo": conta(sid, lambda r: r["classe"] == "nucleo"), "ancillari": conta(sid, lambda r: r["classe"] == "ancillare"),
                    "per_area": {a: conta(sid, lambda r, a=a: r["area"] == a) for a in aree}, "nucleo_verificato": nucleo(sid)})
if errori:
    sys.exit("\n".join(errori[:60]) + f"\n… {len(errori)} errori")
out = {"titolo": req.get("titolo"), "n_requisiti": len(righe), "n_essenziali": sum(r["priorita"] == "essenziale" for r in righe), "n_nucleo": sum(r["classe"] == "nucleo" for r in righe),
       "n_ancillari": sum(r["classe"] == "ancillare" for r in righe), "n_fuori": sum(r["classe"] == "fuori_perimetro" for r in righe),
       "aree": aree, "stati": STATI, "sintesi": sintesi, "requisiti": righe,
       "schede": [{"id": s["soluzione"]["id"], "nome": s["soluzione"]["nome"], "versione": s["soluzione"].get("versione_valutata", ""),
                   "componenti": s["soluzione"].get("componenti", []), "scheda": s.get("scheda", {})} for s in alt]}
(R / f"docs/_data/doc_{doc}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
for x in sintesi:
    t, e = x["tutti"], x["essenziali"]
    n = x["nucleo_verificato"]
    print(f"NUCLEO soddisfatto {n['soddisfatti']:2}/{out['n_nucleo']} no {n['non_soddisfatti']:2} da provare {n['non_verificati']:2} | ", end="")
    print(f"{x['nome'][:40]:40} coperti {t['coperti']:3}/{len(righe)}  parziali {t['parziale']:3}  no {t['non_disponibile']:3}  ?{t['non_verificato']:3} | essenziali coperti {e['coperti']:2}/{out['n_essenziali']} parziali {e['parziale']}")
