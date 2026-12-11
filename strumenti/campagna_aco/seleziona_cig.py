#!/usr/bin/env python3
"""Campagna «valutazione comparativa» su Accesso Civico Online: enti e CIG dai dati dell'Osservatorio ICT (#19, #21).
Versione 0.1 (11/12/2026). NESSUNA RICHIESTA, NESSUN INVIO: sceglie i CIG e prepara le righe della campagna.

Decisione di Fabio dell'11/12/2026 (DECISIONI.md D-29): a tutti gli enti che dal 2024 a oggi hanno acquistato software,
anche in cloud / SaaS, si chiede la valutazione comparativa (art. 68 CAD) per al massimo 10 CIG per ente.

Passi (regola in strumenti/campagna_aco/regola.yaml):
1. CIG ICT dell'Osservatorio (lavoro/imbuto/ict.csv) dal 2024, classificati come acquisto di software per CPV o per
   il servizio riconosciuto dal marchio; esclusi i CIG padre di accordi quadro;
2. una passata in streaming sui CIG della BDNCP di ANAC (mirror dell'Osservatorio: annuali 2024-2025 e aggiornamenti
   mensili, vince l'ultima versione) per codice fiscale della stazione appaltante, oggetto e cancellazioni;
3. stazione appaltante -> ente destinatario con le regole dell'Osservatorio (IndicePA, indicepa-expand, MEF, ambito
   soggettivo, PEC: funzioni `perimetro` e `_ente` di tools/verifiche/campagne_accesso_civico_ict.py, riusate e non
   copiate); un ente che non rientra nell'accesso civico (art. 2-bis d.lgs. 33/2013) è uno scarto con motivo;
4. per ente fino a 10 CIG: prima le acquisizioni (priorità 1), poi supporto e manutenzione; a parità l'importo più alto.

Uscite in lavoro/campagna-aco/<DATA>/ (DATA = oggi o il primo argomento):
  riepilogo.json   numeri per classe, enti, scarti per motivo, sha256 degli ingressi
  richieste.csv.gz una riga per ente (codice IPA, PEC, CIG scelti, CIG esclusi dal tetto, importi)
  righe-aco.csv.gz una riga per CIG nel formato delle righe di Accesso Civico Online (codice_ipa, cig, oggetto_gara, anno_gara)
  scarti.csv.gz    CIG non richiesti con il motivo
Uso: python3 strumenti/campagna_aco/seleziona_cig.py [DATA]
"""
import collections
import csv
import datetime as dt
import glob
import gzip
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

import yaml

VERSIONE = "0.1"
QUI = Path(__file__).resolve().parent
R = QUI.parents[1]
REGOLA = QUI / "regola.yaml"
csv.field_size_limit(10 ** 9)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def num(s):
    try:
        return float(s or 0)
    except ValueError:
        return 0.0


def classe(regola, r):
    """-> codice della classe di software del CIG (riga di ict.csv) o None."""
    cpv = re.sub(r"[^0-9]", "", r.get("cod_cpv") or "")
    for c in regola["classi"]:
        if r.get("servizio") and r["servizio"] in c.get("servizio", []):
            return c["codice"]
        if any(cpv.startswith(p) for p in c.get("cpv", [])) and not any(cpv.startswith(p) for p in c.get("cpv_esclusi", [])):
            return c["codice"]
    return None


def cig_software(regola, ict, conta):
    out = {}
    for r in csv.DictReader(open(ict, encoding="utf-8")):
        if (r["anno"] or "0") < str(regola["anno_da"]):
            continue
        k = classe(regola, r)
        if not k:
            continue
        if r["strato"] in regola["strati_esclusi"]:
            conta[f"escluso: strato {r['strato']}"] += 1
            continue
        out[r["cig"]] = {"cig": r["cig"], "anno": r["anno"], "classe": k, "importo": num(r["importo"]),
                         "cpv": r["cod_cpv"], "servizio": r["servizio"], "provider": r["provider"],
                         "stazione": r["stazione_appaltante"], "testo": (r["testo"] or "").split(" | ")[0][:200]}
    return out


def zip_bdncp(bd, anno_da):
    zz = []
    for a in range(anno_da, 2026):
        zz += sorted(glob.glob(str(bd / f"cig-{a}/filesystem/cig_csv_*.zip")))
    zz += sorted(glob.glob(str(bd / "cig/filesystem/*-cig_csv.zip")))   # aggiornamenti mensili, vincono
    return zz


def righe_zip(z):
    zf = zipfile.ZipFile(z)
    m = next(i for i in zf.namelist() if i.endswith(".csv"))
    yield from csv.DictReader(io.TextIOWrapper(zf.open(m), encoding="utf-8-sig", errors="replace"), delimiter=";")


def bdncp(zz, cigs):
    ult = {}
    for z in zz:
        print("BDNCP", Path(z).name, len(ult), file=sys.stderr, flush=True)
        for r in righe_zip(z):
            c = r.get("cig", "")
            if c in cigs:
                ult[c] = {"cf": (r.get("cf_amministrazione_appaltante") or "").strip(),
                          "denominazione": (r.get("denominazione_amministrazione_appaltante") or "").strip(),
                          "oggetto": (r.get("oggetto_lotto") or r.get("oggetto_gara") or "").strip(),
                          "data": (r.get("data_pubblicazione") or "")[:10],
                          "cancellato": bool((r.get("COD_MOTIVO_CANCELLAZIONE") or "").strip()),
                          "file": Path(z).name}
    return ult


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    regola = yaml.safe_load(REGOLA.read_text(encoding="utf-8"))
    oss = Path(regola["osservatorio"])
    sys.path.insert(0, str(oss / "tools/verifiche"))
    import campagne_accesso_civico_ict as cai  # noqa: E402  (regole dell'Osservatorio sull'ente destinatario)

    ingressi, conta = {}, collections.Counter()
    ict = oss / regola["ict"]
    ingressi[regola["ict"]] = sha(ict)
    ingressi["regola.yaml"] = sha(REGOLA)
    sw = cig_software(regola, ict, conta)
    print("CIG di software:", len(sw), file=sys.stderr)
    zz = zip_bdncp(cai.BD, regola["anno_da"])
    bd = bdncp(zz, set(sw))
    ingressi["bdncp"] = [{"file": Path(z).name, "byte": Path(z).stat().st_size} for z in zz]

    prog = cai.programma()
    P = cai.perimetro(prog, ingressi)
    priorita = {c["codice"]: c["priorita"] for c in regola["classi"]}
    per_ente, enti, scarti = collections.defaultdict(list), {}, []
    for c, u in sw.items():
        b = bd.get(c)
        if not b:
            scarti.append(dict(u, motivo="CIG non trovato nei file BDNCP del mirror"))
            continue
        if b["cancellato"]:
            scarti.append(dict(u, motivo="CIG cancellato in BDNCP"))
            continue
        if u["importo"] < regola["importo_min"]:
            scarti.append(dict(u, motivo="sotto l'importo minimo"))
            continue
        u = dict(u, oggetto=b["oggetto"] or u["testo"], data=b["data"], cf_sa=b["cf"])
        e, mot = cai._ente(P, prog, b["cf"], b["denominazione"])
        if mot:
            scarti.append(dict(u, ente=(e or {}).get("ente") or b["denominazione"], motivo=mot))
            continue
        if not e.get("codice_ipa"):
            scarti.append(dict(u, ente=e.get("ente", ""), motivo="ente fuori IndicePA: Accesso Civico Online richiede il codice IPA"))
            continue
        if not e.get("pec"):
            scarti.append(dict(u, ente=e.get("ente", ""), motivo="ente senza PEC nota"))
            continue
        enti[e["codice_ipa"]] = e
        per_ente[e["codice_ipa"]].append(u)

    richieste, righe = [], []
    for ci, uu in sorted(per_ente.items()):
        uu.sort(key=lambda u: (priorita[u["classe"]], -u["importo"], u["cig"]))
        scelti, resto = uu[:regola["max_cig_per_ente"]], uu[regola["max_cig_per_ente"]:]
        e = enti[ci]
        richieste.append({"codice_ipa": ci, "cf": e["cf"], "ente": e["ente"], "pec": e["pec"], "categoria": e.get("categoria", ""),
                          "base": e.get("base", ""), "n_cig_software": len(uu), "n_cig_scelti": len(scelti),
                          "cig": " ".join(u["cig"] for u in scelti),
                          "classi": " ".join(sorted({u["classe"] for u in scelti})),
                          "importo_scelti": round(sum(u["importo"] for u in scelti), 2),
                          "importo_tutti": round(sum(u["importo"] for u in uu), 2),
                          "cig_oltre_tetto": " ".join(u["cig"] for u in resto)})
        for u in scelti:
            righe.append({"codice_ipa": ci, "cig": u["cig"], "oggetto_gara": u["oggetto"][:200], "anno_gara": u["anno"],
                          "classe": u["classe"], "importo": round(u["importo"], 2)})

    out = R / "lavoro/campagna-aco" / data
    out.mkdir(parents=True, exist_ok=True)

    def scrivi(nome, rr):
        with gzip.open(out / nome, "wt", encoding="utf-8", newline="") as f:
            if rr:
                w = csv.DictWriter(f, list(rr[0].keys()) + [k for k in {k for x in rr for k in x} if k not in rr[0]])
                w.writeheader()
                w.writerows(rr)
    scrivi("richieste.csv.gz", richieste)
    scrivi("righe-aco.csv.gz", righe)
    scrivi("scarti.csv.gz", scarti)

    pc = collections.Counter(u["classe"] for u in sw.values())
    sc = collections.Counter(s["motivo"].split(" (")[0].split(":")[0] for s in scarti)
    nc = collections.Counter(min(r["n_cig_software"], 11) for r in richieste)
    riep = {
        "versione": VERSIONE, "data": data, "creato": dt.datetime.now().isoformat(timespec="seconds"),
        "regola": regola["versione"], "anno_da": regola["anno_da"], "max_cig_per_ente": regola["max_cig_per_ente"],
        "ultimo_aggiornamento_bdncp": Path(zz[-1]).name if zz else None,
        "cig_software": len(sw), "cig_software_per_classe": dict(pc.most_common()),
        "esclusi_prima": dict(conta),
        "enti": len(richieste), "cig_richiesti": len(righe),
        "cig_richiesti_per_classe": dict(collections.Counter(r["classe"] for r in righe).most_common()),
        "enti_per_numero_di_cig_software": {("11+" if k == 11 else str(k)): v for k, v in sorted(nc.items())},
        "enti_con_cig_oltre_tetto": sum(1 for r in richieste if r["cig_oltre_tetto"]),
        "enti_per_categoria": dict(collections.Counter(r["categoria"] for r in richieste).most_common()),
        "importo_richiesto": round(sum(r["importo_scelti"] for r in richieste), 2),
        "importo_software_enti": round(sum(r["importo_tutti"] for r in richieste), 2),
        "cig_scartati": len(scarti), "scarti_per_motivo": dict(sc.most_common()),
        "enti_scartati_fuori_indicepa": len({s.get("cf_sa") for s in scarti if s["motivo"].startswith("ente fuori IndicePA")}),
        "risoluzione_enti": dict(P["risolti"].most_common()),
        "ingressi": ingressi,
    }
    (out / "riepilogo.json").write_text(json.dumps(riep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in riep.items() if k not in ("ingressi", "risoluzione_enti")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
