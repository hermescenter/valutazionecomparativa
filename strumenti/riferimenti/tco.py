#!/usr/bin/env python3
"""Modello di costo complessivo (TCO) e di costo di uscita, versione 2 (#77, #83, #84; decisioni D-40, D-42).

Ingressi (dati/riferimenti/<doc>/):
- modello/<ID>.yaml: una soluzione per file nello schema canonico (lavoro/riferimenti/kb/SCHEMA-CANONICO.md):
  tre pilastri (in_casa, iaas, saas) con voci ricorrenti e una tantum per taglia; fattori degli strumenti di importazione
  sulle fasi del piano di uscita da Microsoft 365; giornate per chiudere i requisiti del nucleo;
- modello/generali.yaml: costo della giornata interna ed esterna, costo di un FTE, tasso di sconto, andamento dell'infrastruttura;
- uscita-m365.yaml: piano di uscita da Microsoft 365 in 17 fasi, con giornate e voci per taglia e livello (prudente);
- soluzioni/<ID>.yaml: blocco «economia.uscita» (8 categorie Digdir) per il costo di uscita DALLE alternative;
- scenari.yaml: taglie (piccolo 50, medio 500, grande 5.000).

Regole (fonti in docs/riferimenti/fonti.html):
- stessi perimetri: Microsoft 365 = Office 365 E3 più ciò che serve per i dati critici (D-42); postazioni fuori perimetro;
- in casa e IaaS hanno la stessa gestione; cambia solo l'infrastruttura (precisazione di Fabio, D-42);
- tutti i tassi di crescita sono REALI (audit M-1); valori attuali al tasso reale;
- il costo di passaggio da Microsoft 365 a X = piano di uscita, con le fasi ridotte o aumentate dagli strumenti di importazione
  di X; lo stesso evento nelle tre viste (audit M-4); il costo di uscita appartiene al sistema che si lascia (UNU-MERIT 2006, p. 98).
Viste: lock_in (principale), prudente, m365_per_sempre (solo confronto: addebita il passaggio solo all'alternativa).
Uso: python3 strumenti/riferimenti/tco.py m365 [--paese=XX] [--tutti]
"""
import json, sys
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
doc = next((a for a in sys.argv[1:] if not a.startswith("--")), "m365")
D = R / f"dati/riferimenti/{doc}"
CASI = ("basso", "centrale", "alto")
TAGLIE = {"piccolo": "50", "medio": "500", "grande": "5000"}
TIPI = {"misurata", "dichiarata", "stimata", "preventivo", "listino", "base d'asta", "offerta", "aggiudicata", "ipotesi"}
errori = []

leggi = lambda p: yaml.safe_load(p.read_text(encoding="utf-8"))
sol = {p.stem: leggi(p) for p in sorted((D / "modello").glob("*.yaml")) if p.stem != "generali"}
dossier = {p.stem: leggi(p) for p in sorted((D / "soluzioni").glob("*.yaml"))}
G = leggi(D / "modello/generali.yaml")["parametri"]
piano = leggi(D / "uscita-m365.yaml")
scenari = leggi(D / "scenari.yaml")

PAESE = next((a.split("=", 1)[1].upper() for a in sys.argv if a.startswith("--paese=")), "IT")
if PAESE != "IT":
    P = leggi(R / "dati/riferimenti/paesi.yaml")
    prof = P["ue"] if PAESE == "UE" else P["paesi"][PAESE]
    ora = float(prof["costo_orario_pa"]["valore"])
    base = {"tipo_cifra": "dichiarata", "fonte": "EU-EUROSTAT-LC-LCI-LEV", "autorevolezza": "A"}
    G["costo_giornata_persona"] = {**base, **{c: ora * 7.2 for c in CASI}}
    G["costo_fte_anno"] = {**base, **{c: ora * 1600 for c in CASI}}
    # giornata esterna: la tariffa europea del piano di uscita (Eraneos), finché non c'è un dato per paese
    G["costo_giornata_esterna"] = {**piano["parametri_comuni"]["costo_gp"], "tipo_cifra": "stimata", "fonte": "CH-DVS-ERANEOS", "autorevolezza": "B"}

def num(p, nome, caso, taglia=None):
    """Valore di un parametro per caso e taglia, con i controlli di D-40."""
    if p is None:
        return 0.0
    if "per_taglia" in p:
        t = p["per_taglia"].get(taglia) or p["per_taglia"].get(TAGLIE.get(taglia, ""))
        if t is None:
            errori.append(f"{nome}: manca la taglia {taglia}"); return 0.0
        q = {**p, **t}
    else:
        q = p
    if any(k not in q for k in CASI):
        errori.append(f"{nome}: parametro incompleto"); return 0.0
    tc = q.get("tipo_cifra")
    if tc and tc not in TIPI:
        errori.append(f"{nome}: tipo_cifra {tc}")
    if tc and tc != "ipotesi" and not (q.get("fonte") or q.get("fonte_url")):
        errori.append(f"{nome}: cifra senza fonte")
    if tc and tc != "ipotesi" and q.get("autorevolezza") == "D":
        errori.append(f"{nome}: fonte D (D-40)")
    return float(q[caso] or 0)

def g(k, caso):
    return num(G[k], f"generali.{k}", caso)

def piano_taglia(taglia, caso):
    return piano["scenari"]["risultati"][int(TAGLIE[taglia])][caso]

def passaggio(sid, taglia, caso):
    """Costo di passare da Microsoft 365 alla soluzione sid (per sid = M365: piano di uscita senza riduzioni)."""
    pt = piano_taglia(taglia, caso)
    pc = piano["parametri_comuni"]
    gp_piano, gu_piano = float(pc["costo_gp"][caso]), float(pc["costo_gu"][caso])
    ge, gg = g("costo_giornata_esterna", caso), g("costo_giornata_persona", caso)
    fasi = pt["fasi_giorni_persona"]
    fatt = {f: float(((sol.get(sid) or {}).get("ingresso_da_m365") or {}).get(f, {}).get("fattore", 1.0)) for f in fasi}
    quota = sum(fasi[f] * fatt[f] for f in fasi) / sum(fasi.values())
    v = pt["voci_eur"]
    voci = {
        "progetto (fasi del piano di uscita)": v["progetto_gp"] * quota * ge / gp_piano,
        "tempo degli utenti (formazione e apprendimento)": v["tempo_utenti"] * gg / gu_piano,
        "docenza": v["docenza"],
        "doppie licenze durante il passaggio": v["doppie_licenze"],
        "licenze residue": v["licenze_residue"],
        "strumenti e archivio": v["strumenti"] + v["archivio_un_anno"],
    }
    return voci, quota

def ricorrenti(sid, pil, taglia, caso, anni, r):
    """Valore attuale dei costi ricorrenti di un pilastro."""
    s = sol[sid]
    p = s["pilastri"][pil]
    u = scenari_utenti[taglia]
    rv = p["ricorrenti"]
    pre = f"{sid}.{pil}"
    canone = num(rv.get("canone"), f"{pre}.canone", caso, taglia) * u
    infra = num(rv.get("infrastruttura"), f"{pre}.infrastruttura", caso, taglia) * u
    serv = num(rv.get("servizi_gestione"), f"{pre}.servizi_gestione", caso, taglia) * u
    sic = num(rv.get("sicurezza"), f"{pre}.sicurezza", caso, taglia) * u
    pers = num(rv.get("personale_fte"), f"{pre}.personale_fte", caso, taglia) * g("costo_fte_anno", caso)
    e_lic = num(s.get("rincaro_licenze"), f"{sid}.rincaro_licenze", caso) if sid == "M365" else 0.0
    e_inf = g("andamento_infrastruttura", caso)
    # per Microsoft 365 la sicurezza (passaggio a E5) è una licenza Microsoft: segue il rincaro delle licenze
    lic = canone + (sic if sid == "M365" else 0)
    altri = serv + pers + (0 if sid == "M365" else sic)
    pv = sum((lic * (1 + e_lic) ** (t - 1) + infra * (1 + e_inf) ** (t - 1) + altri) / (1 + r) ** t for t in range(1, anni + 1))
    anno1 = {"licenze e abbonamenti": canone, "infrastruttura": infra, "servizi di gestione": serv,
             "sicurezza": sic, "personale interno": pers}
    return pv, {k: round(x) for k, x in anno1.items()}

def uscita_da(sid, taglia, caso):
    """Costo di uscita dalla soluzione alla fine del periodo."""
    if sid == "M365":
        voci, _ = passaggio("M365", taglia, caso)
        return sum(voci.values())
    u, gg = scenari_utenti[taglia], g("costo_giornata_persona", caso)
    tot = 0.0
    for cat, x in ((dossier.get(sid) or {}).get("economia", {}).get("uscita") or {}).items():
        if isinstance(x, dict) and ("centrale" in x or "per_taglia" in x):
            val = num(x, f"{sid}.uscita.{cat}", caso, taglia)
            tot += val * u * gg if "giorni" in str(x.get("unita", "")) else val * u
    return tot

def una_tantum(sid, pil, taglia, caso):
    """Adozione della piattaforma (oltre al piano di passaggio) e chiusura dei requisiti del nucleo."""
    s, ge = sol[sid], g("costo_giornata_esterna", caso)
    ut = s["pilastri"][pil].get("una_tantum") or {}
    pt = piano_taglia(taglia, caso)
    # le giornate di progetto della piattaforma si sovrappongono alle fasi F03 e F04 del piano: si conta la parte in più
    gior = num(ut.get("progetto_giorni"), f"{sid}.{pil}.progetto_giorni", caso, taglia)
    gior = max(0.0, gior - pt["fasi_giorni_persona"].get("F03", 0) - pt["fasi_giorni_persona"].get("F04", 0))
    hw = num(ut.get("hardware_iniziale"), f"{sid}.{pil}.hardware_iniziale", caso, taglia)
    nuc = num((s.get("nucleo_integrazione") or {}).get("giorni"), f"{sid}.nucleo_integrazione", caso, taglia)
    return {"adozione della piattaforma": gior * ge, "hardware iniziale": hw, "chiusura dei requisiti del nucleo": nuc * ge}

scenari_utenti = {s["id"]: s["utenti"] for s in scenari["scenari"]}
ORIZZONTI = [5, 7, 10]
ris = []
for anni in ORIZZONTI:
    for taglia, u in scenari_utenti.items():
        for sid, s in sol.items():
            for pil, p in s["pilastri"].items():
                if not p.get("disponibile"):
                    continue
                riga = {"anni": anni, "scenario": taglia, "utenti": u, "soluzione": sid, "nome": s["nome"], "pilastro": pil}
                for caso in CASI:
                    r = g("tasso_sconto", caso)
                    pv, anno1 = ricorrenti(sid, pil, taglia, caso, anni, r)
                    usc_fine = uscita_da(sid, taglia, caso)
                    usc = usc_fine / (1 + r) ** anni
                    if sid == "M365":
                        ing, quota, ut = {}, 1.0, {}
                        viste = {"lock_in": pv + usc, "prudente": pv + usc, "m365_per_sempre": pv}
                    else:
                        ing, quota = passaggio(sid, taglia, caso)
                        ut = una_tantum(sid, pil, taglia, caso)
                        viste = {"lock_in": pv + sum(ut.values()) + usc,   # il passaggio è l'uscita di Microsoft 365
                                 "prudente": pv + sum(ing.values()) + sum(ut.values()) + usc,
                                 "m365_per_sempre": pv + sum(ing.values()) + sum(ut.values())}
                    riga[caso] = {"ricorrenti_anno1": anno1, "passaggio": {k: round(x) for k, x in ing.items()},
                                  "quota_fasi_con_strumenti": round(quota, 3), "una_tantum": {k: round(x) for k, x in ut.items()},
                                  "uscita_a_fine_periodo": round(usc_fine),
                                  "viste": {k: {"totale": round(x), "per_utente_anno": round(x / u / anni)} for k, x in viste.items()}}
                ris.append(riga)
if errori:
    sys.exit("\n".join(sorted(set(errori))[:80]))
out = {"versione": 2, "paese": PAESE, "orizzonti": ORIZZONTI, "scenari": scenari["scenari"],
       "viste": {"lock_in": "principale: il passaggio è il costo di uscita di Microsoft 365 (UNU-MERIT 2006, p. 98); ogni soluzione porta il proprio costo di uscita a fine periodo",
                 "prudente": "il passaggio pesa anche sull'alternativa, più il costo di uscita di ciascuna",
                 "m365_per_sempre": "solo per confronto: addebita il passaggio all'alternativa e ignora che anche restare lascia un costo di uscita"},
       "soluzioni": [{"id": k, "nome": v["nome"], "pilastri": [p for p, x in v["pilastri"].items() if x.get("disponibile")]} for k, v in sol.items()],
       "risultati": ris}
(R / f"docs/_data/tco_{doc}{'' if PAESE == 'IT' else '_' + PAESE.lower()}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for x in ris:
    if x["anni"] != 5 and "--tutti" not in sys.argv:
        continue
    c = x["centrale"]["viste"]
    print(f"{x['anni']:2}a {x['scenario']:7} {x['soluzione']:11} {x['pilastro']:7} lock-in {c['lock_in']['per_utente_anno']:>6}  prudente {c['prudente']['per_utente_anno']:>6}  per sempre {c['m365_per_sempre']['per_utente_anno']:>6}")
