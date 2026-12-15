#!/usr/bin/env python3
"""Classifica dei prodotti software proprietari per spesa, dai CIG ANAC (#74). Versione 0.2 del 15/12/2026.

Legge la copia completa dei CIG ANAC di analisi-spesa-ict (senza modificarla), applica il dizionario
strumenti/riferimenti/prodotti.yaml all'oggetto della gara e del lotto e somma gli importi per prodotto.

Regole:
- CIG pubblicati dal 2024, non cancellati, contati una volta sola (l'ultimo file vince);
- «massimale»: CIG di un accordo quadro o di una convenzione senza CIG padre (tetto, non spesa);
  «acquisto»: tutti gli altri (anche i contratti derivati da un accordo quadro). La classifica usa gli acquisti;
- un CIG che cita più prodotti conta per ciascuno (segnato in `multi`); la voce «altro» di un produttore
  vale solo se non c'è una voce specifica dello stesso produttore;
- formazione e corsi si contano a parte (`euro_formazione`), non negli acquisti;
- importi corretti con la tavola dei tetti e degli errori d'importo di analisi-spesa-ict (tetti-cig-v2.csv,
  colonna euro_netti): un CIG segnato «tetto» o «errore-importo» vale 0 negli acquisti (riuso, niente regole doppie);
- i CIG di Consip e dei soggetti aggregatori che istituiscono una convenzione o un accordo quadro sono massimali;
- i CIG ancora sopra 50 M€ dopo le correzioni sono elencati in lavoro/riferimenti/da-verificare.csv.
Due fasi: la lettura dei CIG (lenta, ~30 minuti) scrive lavoro/riferimenti/candidati.csv; la somma riparte da lì.
Uso: python3 strumenti/riferimenti/classifica.py [--dal 2024] [--rileggi]
"""
import argparse, csv, collections, json, re, sys, unicodedata
from pathlib import Path
import yaml

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent.parent
SPESA = Path("/home/mxmap.it/analisi-spesa-ict")
CIG_DIR = SPESA / "lavoro/cig_completo"
TETTI = SPESA / "esiti/2026-11-18/imbuto/tetti-cig-v2.csv"
CAMPI = ["cig", "anno_pubblicazione", "oggetto_gara", "oggetto_lotto", "importo_lotto", "modalita_realizzazione",
         "cig_accordo_quadro", "denominazione_amministrazione_appaltante", "cf_amministrazione_appaltante", "cod_cpv"]
CENTRALI = re.compile(r"\bCONSIP\b|SOGGETTO AGGREGATORE|CENTRALE (DI|UNICA DI) COMMITTENZA|\bARIA S\.?P\.?A|\bSORESA\b|\bINTERCENT|\bSCR PIEMONTE|\bESTAR\b|\bARCA\b|\bCRUI\b|CONFERENZA DEI RETTORI")
ISTITUISCE = re.compile(r"PER LE PUBBLICHE AMMINISTRAZIONI|CONVENZIONE PER LA FORNITURA|ACCORDO QUADRO|MULTIBRAND|SISTEMA DINAMICO")
csv.field_size_limit(10**8)


def norma(t):
    return unicodedata.normalize("NFKD", t.upper()).encode("ascii", "ignore").decode()


def importo(x):
    try:
        return float((x or "0").replace(",", "."))
    except ValueError:
        return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dal", type=int, default=2024)
    ap.add_argument("--rileggi", action="store_true", help="rilegge i CIG ANAC (lento) invece di candidati.csv")
    a = ap.parse_args()
    lav = RADICE / "lavoro/riferimenti"
    lav.mkdir(parents=True, exist_ok=True)
    cand = lav / "candidati.csv"
    conf = yaml.safe_load((QUI / "prodotti.yaml").read_text())
    P = conf["prodotti"]
    RETT = {x["cig"]: x for x in conf.get("rettifiche") or []}
    for p in P:
        p["rx"] = re.compile(p["re"])
        p["rx_no"] = re.compile(p["escludi"]) if p.get("escludi") else None
    filtro = re.compile("|".join(f"(?:{p['re']})" for p in P))
    formazione = re.compile(r"\bFORMAZIONE\b|\bCORS[OI]\b|\bCERTIFICAZIONE\s+(PROFESSIONALE|DEL\s+PERSONALE)\b|\bADDESTRAMENTO\b")
    if a.rileggi or not cand.exists():
        file = sorted(f for f in CIG_DIR.glob("*.csv")
                      if re.search(r"(20(2[4-9]))", f.name) and int(re.search(r"(20\d\d)", f.name).group(1)) >= a.dal)
        trovati = {}
        for f in file:
            with f.open(encoding="utf-8", errors="replace", newline="") as h:
                for r in csv.DictReader(h, delimiter=";"):
                    testo = norma((r.get("oggetto_gara") or "") + " | " + (r.get("oggetto_lotto") or ""))
                    if not filtro.search(testo):
                        continue
                    try:
                        if int(r.get("anno_pubblicazione") or 0) < a.dal:
                            continue
                    except ValueError:
                        continue
                    if (r.get("COD_MOTIVO_CANCELLAZIONE") or "").strip():
                        trovati.pop(r["cig"], None)
                        continue
                    trovati[r["cig"]] = (r, testo)
            print(f.name, len(trovati), file=sys.stderr, flush=True)
        with cand.open("w", newline="", encoding="utf-8") as h:
            w = csv.DictWriter(h, fieldnames=CAMPI, extrasaction="ignore")
            w.writeheader()
            for r, _ in trovati.values():
                w.writerow(r)
    trovati = {}
    with cand.open(encoding="utf-8", newline="") as h:
        for r in csv.DictReader(h):
            trovati[r["cig"]] = (r, norma((r.get("oggetto_gara") or "") + " | " + (r.get("oggetto_lotto") or "")))
    tetti = {r["cig"]: r for r in csv.DictReader(TETTI.open(encoding="utf-8"))} if TETTI.exists() else {}
    verificare = []

    agg = {p["id"]: collections.Counter() for p in P}
    enti = {p["id"]: set() for p in P}
    esempi = {p["id"]: [] for p in P}
    dettaglio = []
    for cig, (r, testo) in trovati.items():
        ok = [p for p in P if p["rx"].search(testo) and not (p["rx_no"] and p["rx_no"].search(testo))]
        specifici = {p["produttore"] for p in ok if not p["id"].endswith("-altro") and p["famiglia"] != "multiprodotto"}
        ok = [p for p in ok if not ((p["id"].endswith("-altro") or p["famiglia"] == "multiprodotto") and p["produttore"] in specifici)]
        if not ok:
            continue
        mod = norma(r.get("modalita_realizzazione") or "")
        senza_padre = not (r.get("cig_accordo_quadro") or "").strip()
        ente = norma(r.get("denominazione_amministrazione_appaltante") or "")
        massimale = senza_padre and ("ACCORDO QUADRO" in mod or "CONVENZIONE" in mod or
                                     (CENTRALI.search(ente) and "ADESIONE" not in testo and
                                      (ISTITUISCE.search(testo) or "CONFERENZA DEI RETTORI" in ente)))
        form = bool(formazione.search(testo))
        euro = importo(r.get("importo_lotto"))
        t = tetti.get(cig)
        corretto = ""
        if t and not massimale:
            netti = importo(t.get("euro_netti"))
            if abs(netti - euro) > 1:
                corretto = t.get("classe", "")
            euro = netti
        if cig in RETT:
            euro, corretto = float(RETT[cig]["euro"]), "rettifica"
        voce = "massimale" if massimale else ("formazione" if form else "acquisto")
        if voce == "acquisto" and euro > 50e6:
            verificare.append({"cig": cig, "importo": euro, "ente": r.get("denominazione_amministrazione_appaltante"),
                               "prodotti": " ".join(p["id"] for p in ok), "oggetto": testo[:200]})
        for p in ok:
            c = agg[p["id"]]
            c[f"n_{voce}"] += 1
            c[f"euro_{voce}"] += euro
            if len(ok) > 1:
                c["multi"] += 1
            if voce == "acquisto":
                enti[p["id"]].add(r.get("cf_amministrazione_appaltante"))
                esempi[p["id"]].append((euro, cig, r.get("denominazione_amministrazione_appaltante", "")[:60], testo[:160]))
        dettaglio.append({"cig": cig, "anno": r.get("anno_pubblicazione"), "prodotti": " ".join(p["id"] for p in ok), "voce": voce,
                          "importo": euro, "ente": r.get("denominazione_amministrazione_appaltante"),
                          "cf_ente": r.get("cf_amministrazione_appaltante"), "cpv": r.get("cod_cpv"),
                          "modalita": r.get("modalita_realizzazione"), "cig_accordo_quadro": r.get("cig_accordo_quadro"),
                          "corretto": corretto, "oggetto": testo[:300]})

    righe = []
    for p in P:
        c = agg[p["id"]]
        righe.append({"id": p["id"], "nome": p["nome"], "produttore": p["produttore"], "famiglia": p["famiglia"],
                      "euro_acquisti": round(c["euro_acquisto"]), "n_acquisti": c["n_acquisto"], "n_enti": len(enti[p["id"]] - {None, ""}),
                      "euro_massimali": round(c["euro_massimale"]), "n_massimali": c["n_massimale"],
                      "euro_formazione": round(c["euro_formazione"]), "n_formazione": c["n_formazione"],
                      "cig_multiprodotto": c["multi"], "nota": p.get("nota", "")})
    righe.sort(key=lambda x: -x["euro_acquisti"])
    out = RADICE / "dati/riferimenti"
    out.mkdir(parents=True, exist_ok=True)
    with (out / "classifica.csv").open("w", newline="", encoding="utf-8") as h:
        h.write(f"# Classifica dei prodotti software proprietari per spesa (#74), Valutazione Comparativa, CC BY-SA 4.0. "
                f"Fonte: dati aperti ANAC dei CIG pubblicati dal {a.dal}. Generato da strumenti/riferimenti/classifica.py 0.2; importi corretti con tetti-cig-v2.csv di analisi-spesa-ict. "
                f"Ricerca di testo sull'oggetto: stima, non certificazione.\n")
        w = csv.DictWriter(h, fieldnames=list(righe[0]))
        w.writeheader(); w.writerows(righe)
    with (lav / "da-verificare.csv").open("w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=["cig", "importo", "ente", "prodotti", "oggetto"])
        w.writeheader(); w.writerows(sorted(verificare, key=lambda x: -x["importo"]))
    with (lav / "classifica-cig.csv").open("w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=list(dettaglio[0]))
        w.writeheader(); w.writerows(dettaglio)
    (lav / "esempi.json").write_text(json.dumps({k: sorted(v, reverse=True)[:15] for k, v in esempi.items()}, ensure_ascii=False, indent=1))
    for x in righe:
        print(f"{x['euro_acquisti']/1e6:9.1f} M€ {x['n_acquisti']:6d} CIG {x['n_enti']:5d} enti | massimali {x['euro_massimali']/1e6:8.1f} M€ | {x['nome']}")


if __name__ == "__main__":
    main()
