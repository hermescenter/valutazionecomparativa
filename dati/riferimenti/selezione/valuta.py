#!/usr/bin/env python3
"""Applica il metodo di selezione (metodo.md) ai candidati e scrive il registro (#77).

Uso:  python3 dati/riferimenti/selezione/valuta.py
Legge: candidati.yaml, dati-manuali.yaml, misure.json (da misura.py), adozione.yaml
Scrive: registro.yaml, registro.md

Soglie e pesi sono quelli di metodo.md § 3-4, fissati prima di calcolare i punteggi.
"""
import datetime as dt
import json
import os
from collections import defaultdict

import yaml

QUI = os.path.dirname(os.path.abspath(__file__))
AUTORE = "analisi automatica + verifica"

# ---------------- soglie dei cancelli (metodo.md § 3) ----------------
SOGLIA_CONTRIB_COMUNITA = 10     # G4, via della comunità: contributori attivi in 12 mesi ...
SOGLIA_ORG_COMUNITA = 2          # ... di almeno 2 organizzazioni con >= 5% dei commit
SOGLIA_CONTRIB_ENTE = 3          # G4, via dell'ente: almeno 3 contributori attivi
SOGLIA_RILASCI = 1               # G3: almeno un rilascio stabile negli ultimi 12 mesi

# ---------------- pesi (metodo.md § 4) ----------------
PESI = {
    "P1": 20,  # copertura funzionale di una suite
    "P2": 10,  # maturità e cadenza dei rilasci
    "P3": 15,  # salute della comunità e bus factor
    "P4": 10,  # organizzazioni dietro e loro solidità
    "P5": 10,  # sicurezza
    "P6": 10,  # adozione su scala (fonti A/B)
    "P7": 10,  # licenza e apertura (open core)
    "P8": 5,   # governance UE / sovranità
    "P9": 5,   # supporto e ospitalità (UE; Italia/ACN)
    "P10": 5,  # accessibilità e documentazione
}
NOMI = {
    "P1": "copertura funzionale", "P2": "maturità e rilasci", "P3": "comunità e bus factor",
    "P4": "organizzazioni dietro", "P5": "sicurezza", "P6": "adozione A/B", "P7": "licenza e apertura",
    "P8": "governance UE", "P9": "supporto e ospitalità", "P10": "accessibilità e documentazione",
}
GATE_NOMI = {
    "G0": "perimetro: server installabile in proprio",
    "G1": "licenza OSI del nucleo",
    "G2": "codice della versione corrente pubblico",
    "G3": "almeno un rilascio negli ultimi 12 mesi",
    "G4": "sostenibilità: contributori e organizzazioni, o ente con offerta di supporto",
    "G5": "politica di sicurezza / processo per le vulnerabilità pubblicato",
    "G6": "adozione reale documentata da almeno una fonte A o B",
}


def carica():
    with open(os.path.join(QUI, "candidati.yaml")) as f:
        repos = {c["id"]: c.get("repos", []) for c in yaml.safe_load(f)["candidati"]}
    with open(os.path.join(QUI, "dati-manuali.yaml")) as f:
        man = {c["id"]: c for c in yaml.safe_load(f)["candidati"]}
    with open(os.path.join(QUI, "misure.json")) as f:
        mis = json.load(f)
    ado = {}
    p = os.path.join(QUI, "adozione.yaml")
    if os.path.exists(p):
        with open(p) as f:
            for a in (yaml.safe_load(f) or {}).get("adozione", []) or []:
                ado[a["candidato"]] = a
    return repos, man, mis, ado


def oggi(mis):
    date = [v.get("data_misura") for v in mis.values() if v.get("data_misura")]
    return max(date) if date else dt.date.today().isoformat()


def giorni_fa(data, rif):
    if not data:
        return None
    return (dt.date.fromisoformat(rif) - dt.date.fromisoformat(data[:10])).days


# ---------------- sintesi delle misure di un candidato ----------------
def sintesi(cid, mis, rif):
    m = mis.get(cid) or {}
    rs = [r for r in m.get("repos", []) if not r.get("errore")]
    agg = m.get("aggregato") or {}
    s = {"repos": [r.get("url") or r.get("repo") for r in rs], "data_misura": m.get("data_misura")}
    if not rs:
        s["misurabile"] = False
        return s
    s["misurabile"] = True
    s["archiviati"] = sum(1 for r in rs if r.get("archiviato"))
    s["tutti_archiviati"] = s["archiviati"] == len(rs)
    s["rilasci_12m"] = max((r.get("rilasci_12m") or 0) for r in rs)
    ult = [r.get("ultimo_rilascio") for r in rs if r.get("ultimo_rilascio")]
    s["ultimo_rilascio"] = max(ult) if ult else None
    s["ultimo_rilascio_tag"] = next((r.get("ultimo_rilascio_tag") for r in rs if r.get("ultimo_rilascio") == s["ultimo_rilascio"]), None)
    s["giorni_da_ultimo_rilascio"] = giorni_fa(s["ultimo_rilascio"], rif)
    inizi = [x for r in rs for x in (r.get("creato"), r.get("primo_rilascio_visto")) if x]
    s["primo_segno"] = min(inizi)[:10] if inizi else None
    s["ultimo_commit"] = max((r.get("ultimo_push") or "")[:10] for r in rs) or None
    s["commit_12m"] = agg.get("commit_umani_12m")
    s["contributori_12m"] = agg.get("contributori_attivi_12m")
    s["contributori_5commit"] = agg.get("contributori_con_almeno_5_commit")
    s["bus_factor"] = agg.get("bus_factor")
    s["elephant_factor"] = agg.get("elephant_factor")
    s["org_note"] = agg.get("organizzazioni_note")
    s["org_5pc"] = agg.get("organizzazioni_con_almeno_5pc")
    s["quota_org_ignota"] = agg.get("quota_commit_org_ignota")
    s["prima_org"] = agg.get("prima_org")
    s["quota_prima_org"] = agg.get("quota_prima_org")
    s["prime_org"] = agg.get("prime_org")
    s["politica_sicurezza_github"] = any(r.get("politica_sicurezza") for r in rs)
    s["politica_sicurezza_url"] = next((r.get("politica_sicurezza_url") for r in rs if r.get("politica_sicurezza")), None)
    sc = [r["scorecard"]["punteggio"] for r in rs if r.get("scorecard") and r["scorecard"].get("punteggio") is not None]
    s["scorecard"] = round(sum(sc) / len(sc), 1) if sc else None
    s["scorecard_dettaglio"] = {r.get("repo"): (r.get("scorecard") or {}).get("punteggio") for r in rs}
    s["scorecard_data"] = max((r["scorecard"].get("data") or "") for r in rs if r.get("scorecard")) if sc else None
    adv = [r.get("avvisi_sicurezza_24m") for r in rs if r.get("avvisi_sicurezza_24m") is not None]
    s["avvisi_ghsa_24m"] = sum(adv) if adv else None
    s["avvisi_ghsa_totale"] = sum(r.get("avvisi_sicurezza_pubblicati") or 0 for r in rs)
    bp = [r.get("best_practices") for r in rs if (r.get("best_practices") or {}).get("trovato")]
    livelli = {"in_progress": 0, "passing": 1, "silver": 2, "gold": 3}
    s["best_practices"] = max((b.get("livello") for b in bp), key=lambda x: livelli.get(x, -1)) if bp else None
    s["best_practices_url"] = next((b.get("url") for b in bp if b.get("livello") == s["best_practices"]), None)
    iss = [(r.get("issue_aperte_12m"), r.get("issue_aperte_12m_poi_chiuse")) for r in rs if r.get("issue_aperte_12m")]
    if iss:
        a = sum(x[0] for x in iss)
        c = sum(x[1] for x in iss)
        s["issue_12m"] = a
        s["issue_12m_chiuse_pc"] = round(100 * c / a) if a else None
    s["licenze_misurate"] = sorted({r.get("licenza_spdx") or "nessuna" for r in rs})
    s["stelle"] = sum(r.get("stelle") or 0 for r in rs)
    return s


# ---------------- cancelli ----------------
def gate_singolo(cid, man, s, ado, rif):
    d = man[cid]
    g = {}
    # G0
    if d.get("escluso_a_priori"):
        g["G0"] = (False, d["escluso_a_priori"])
    else:
        g["G0"] = (True, "Il server si può installare in proprio con il codice pubblicato.")
    # G1
    lic = d.get("licenza", {})
    g["G1"] = (bool(lic.get("osi")), f"Licenza del nucleo: {lic.get('spdx')} (misurata: {', '.join(s.get('licenze_misurate', []) or ['n/d'])}).")
    # G2
    cp = (d.get("codice_pubblico") or {})
    es = str(cp.get("esito"))
    if es == "no" or (s.get("misurabile") is False and d.get("tipo") != "integrata"):
        g["G2"] = (False, cp.get("nota") or "Nessun repository pubblico misurabile.")
    elif s.get("tutti_archiviati"):
        g["G2"] = (False, "Tutti i repository misurati sono archiviati: la versione corrente non è sviluppata in pubblico.")
    else:
        g["G2"] = (True, (cp.get("nota") or "") + (" [con riserva]" if es == "parziale" else ""))
    # G3
    if s.get("misurabile"):
        n = s.get("rilasci_12m") or 0
        g["G3"] = (n >= SOGLIA_RILASCI, f"{n} rilasci stabili negli ultimi 12 mesi; ultimo {s.get('ultimo_rilascio')} ({s.get('ultimo_rilascio_tag')})." + (f" Fonte verificata a mano: {s['rilasci_fonte']}" if s.get("rilasci_fonte") else ""))
    else:
        g["G3"] = (False, "Non misurabile: nessun repository pubblico.")
    # G4
    if s.get("misurabile"):
        c = s.get("contributori_12m") or 0
        o = s.get("org_5pc") or 0
        ente = d.get("ente") or {}
        via_com = c >= SOGLIA_CONTRIB_COMUNITA and o >= SOGLIA_ORG_COMUNITA
        via_ente = bool(ente.get("supporto_url")) and ente.get("tipo") != "comunità" and c >= SOGLIA_CONTRIB_ENTE
        mot = f"{c} contributori attivi in 12 mesi, {o} organizzazioni con almeno il 5% dei commit (commit di organizzazione ignota: {s.get('quota_org_ignota')}); ente: {ente.get('nome')}, offerta di supporto: {ente.get('supporto_url') or 'nessuna'}."
        g["G4"] = (via_com or via_ente, ("Via della comunità. " if via_com else ("Via dell'ente. " if via_ente else "")) + mot)
    else:
        g["G4"] = (False, "Non misurabile.")
    # G5
    url = d.get("sicurezza_url")
    if s.get("politica_sicurezza_github"):
        g["G5"] = (True, f"Politica di sicurezza su GitHub: {s.get('politica_sicurezza_url')}.")
    elif url:
        g["G5"] = (True, f"{url}. {d.get('sicurezza_nota') or ''}".strip())
    else:
        g["G5"] = (False, d.get("sicurezza_nota") or "Nessuna politica di sicurezza su GitHub né pagina o security.txt del produttore trovati.")
    # G6
    a = ado.get(cid)
    if a is None:
        g["G6"] = (False, "Nessuna prova di adozione registrata (adozione.yaml).")
    else:
        prove_ab = [p for p in a.get("prove", []) or [] if str(p.get("autorevolezza")) in ("A", "B")]
        ok = str(a.get("esito_gate")) == "superato" and bool(prove_ab)
        mig = migliore_prova(prove_ab)
        txt = f"{len(prove_ab)} prove A/B" + (f"; la più forte: {mig.get('ente')} ({mig.get('tipo_atto')}, {mig.get('autorevolezza')}{', ' + str(mig.get('utenti')) + ' utenti' if mig.get('utenti') else ''})" if mig else "") + ". " + (a.get("nota") or "")
        g["G6"] = (ok, txt.strip())
    return g


def migliore_prova(prove):
    if not prove:
        return None
    return sorted(prove, key=lambda p: (-(p.get("utenti") or 0), str(p.get("autorevolezza"))))[0]


# ---------------- punteggi (0-5) ----------------
def p2(s, rif):
    if not s.get("misurabile"):
        return 0, "non misurabile"
    anni = (dt.date.fromisoformat(rif) - dt.date.fromisoformat(s["primo_segno"])).days / 365.25 if s.get("primo_segno") else 0
    a = 2 if anni >= 10 else 1.5 if anni >= 5 else 1 if anni >= 2 else 0.5
    n = s.get("rilasci_12m") or 0
    r = 2 if n >= 6 else 1.5 if n >= 3 else 1 if n >= 1 else 0
    gg = s.get("giorni_da_ultimo_rilascio")
    q = 1 if gg is not None and gg <= 90 else 0.5 if gg is not None and gg <= 180 else 0
    return a + r + q, f"età {anni:.0f} anni ({a}); {n} rilasci in 12 mesi ({r}); ultimo rilascio {gg} giorni fa ({q})"


def p3(s):
    if not s.get("misurabile"):
        return 0, "non misurabile"
    c = s.get("contributori_12m") or 0
    pc = 2 if c >= 200 else 1.5 if c >= 50 else 1 if c >= 20 else 0.5 if c >= 10 else 0
    b = s.get("bus_factor") or 0
    pb = 1.5 if b >= 10 else 1 if b >= 5 else 0.5 if b >= 3 else 0.25 if b >= 2 else 0
    ign = s.get("quota_org_ignota")
    o5 = s.get("org_5pc") or 0
    e = s.get("elephant_factor") or 0
    if ign is not None and ign <= 0.5:
        po = 1.5 if e >= 2 and o5 >= 2 else 1 if o5 >= 2 else 0.5 if (s.get("org_note") or 0) >= 5 else 0
        nota_o = "diversità misurata"
    else:
        po = 0.75 if o5 >= 2 else 0.25 if (s.get("org_note") or 0) >= 5 else 0
        nota_o = "diversità poco attendibile (più di metà dei commit senza organizzazione nota)"
    return pc + pb + po, f"{c} contributori ({pc}); bus factor {b} ({pb}); elephant factor {e}, {o5} org >=5% ({po}, {nota_o})"


def p5(s, d):
    parti = []
    if s.get("scorecard") is not None:
        sc = round(min(2.0, s["scorecard"] / 10 * 2), 2)
        parti.append(f"Scorecard {s['scorecard']} ({sc})")
    else:
        sc = 1.0
        parti.append("Scorecard non disponibile (repository fuori da GitHub o non analizzato): valore neutro 1,0 imputato")
    pol = 1 if (s.get("politica_sicurezza_github") or d.get("sicurezza_url")) else 0
    parti.append(f"politica di sicurezza ({pol})")
    adv = 1 if (s.get("avvisi_ghsa_24m") or 0) > 0 or d.get("avvisi_url") else 0
    parti.append(f"avvisi pubblicati: {s.get('avvisi_ghsa_24m')} GHSA in 24 mesi nei repository misurati" + (f", pagina degli avvisi {d.get('avvisi_url')}" if d.get("avvisi_url") else "") + f" ({adv})")
    bp = s.get("best_practices")
    pbp = 1 if bp in ("silver", "gold") else 0.5 if bp == "passing" else 0
    parti.append(f"OpenSSF Best Practices: {bp or 'nessun badge'} ({pbp})")
    return sc + pol + adv + pbp, "; ".join(parti)


def p6(cid, ado):
    a = ado.get(cid)
    if not a:
        return 0, "nessuna prova"
    prove = a.get("prove", []) or []
    ab = [p for p in prove if str(p.get("autorevolezza")) in ("A", "B")]
    if not ab:
        return (1 if prove else 0), ("solo fonti C/D" if prove else "nessuna prova")
    u = max((p.get("utenti") or 0) for p in ab)
    enti = {str(p.get("ente")) for p in ab}
    if u >= 10000:
        v = 5
    elif u >= 1000:
        v = 4
    else:
        v = 3 + (0.5 if len(enti) >= 2 else 0)
    return v, f"{len(ab)} prove A/B da {len(enti)} enti; massimo {u or 'n/d'} utenti in una fonte A/B"


def punteggi_singolo(cid, man, s, ado, rif):
    d = man[cid]
    cop = d.get("copertura") or {}
    v1 = round(sum(float(cop.get(k, 0)) for k in ("posta", "collab", "ufficio", "file", "identita")), 2)
    v2, n2 = p2(s, rif)
    v3, n3 = p3(s)
    v5, n5 = p5(s, d)
    v6, n6 = p6(cid, ado)
    acc = float((d.get("accessibilita") or {}).get("voto", 0)) + float((d.get("documentazione") or {}).get("voto", 0))
    return {
        "P1": (v1, "blocchi " + ", ".join(f"{k} {cop.get(k)}" for k in ("posta", "collab", "ufficio", "file", "identita"))),
        "P2": (v2, n2), "P3": (v3, n3),
        "P4": (float(d["ente"]["voto"]), d["ente"].get("nota") or d["ente"]["nome"]),
        "P5": (v5, n5), "P6": (v6, n6),
        "P7": (float(d["licenza"]["voto"]), d["licenza"].get("nota") or ""),
        "P8": (float(d["ue"]["voto"]), d["ue"].get("nota") or ""),
        "P9": (float(d["supporto"]["voto"]), d["supporto"].get("nota") or ""),
        "P10": (min(5.0, acc), f"accessibilità {(d.get('accessibilita') or {}).get('voto')}, documentazione {(d.get('documentazione') or {}).get('voto')}"),
    }


def totale(p, pesi):
    tw = sum(pesi.values())
    return round(sum(pesi[k] * p[k][0] / 5 for k in pesi) * 100 / tw, 1)


def main():
    repos, man, mis, ado = carica()
    rif = oggi(mis)
    sint = {cid: sintesi(cid, mis, rif) for cid in man}
    for cid, d in man.items():  # rilasci verificati a mano quando lo specchio pubblico non porta i tag
        rm = d.get("rilasci_manuali")
        if rm and sint[cid].get("misurabile"):
            sint[cid]["rilasci_12m_misurati"] = sint[cid].get("rilasci_12m")
            sint[cid]["rilasci_12m"] = rm["rilasci_12m"]
            sint[cid]["ultimo_rilascio"] = rm["ultimo"]
            sint[cid]["ultimo_rilascio_tag"] = rm.get("ultimo_tag")
            sint[cid]["giorni_da_ultimo_rilascio"] = giorni_fa(rm["ultimo"], rif)
            sint[cid]["rilasci_fonte"] = f"{rm['fonte']} — {rm.get('nota', '')}"
    gates = {cid: gate_singolo(cid, man, sint[cid], ado, rif) for cid in man}
    punti = {cid: punteggi_singolo(cid, man, sint[cid], ado, rif) for cid in man}

    # insiemi integrati: cancelli e punteggi P2, P3, P5 dai componenti essenziali (anello più debole per i cancelli)
    for cid, d in man.items():
        if d.get("tipo") != "integrata":
            continue
        ess = d.get("componenti_essenziali") or []
        for gk in ("G1", "G2", "G3", "G4", "G5"):
            caduti = [e for e in ess if not gates[e][gk][0]]
            proprio = gates[cid][gk] if sint[cid].get("misurabile") else (True, "nessun repository proprio di integrazione")
            ok = proprio[0] and not caduti
            gates[cid][gk] = (ok, f"Componenti essenziali {', '.join(ess)}: " + ("tutti superano" if not caduti else "non superano: " + ", ".join(caduti)) + f". Integrazione: {proprio[1]}")
        for pk in ("P2", "P3", "P5"):
            vals = [punti[e][pk][0] for e in ess]
            if sint[cid].get("misurabile"):
                vals.append(punti[cid][pk][0])
            punti[cid][pk] = (round(sum(vals) / len(vals), 2), f"media dei componenti essenziali{' e della distribuzione' if sint[cid].get('misurabile') else ''}: " + ", ".join(f"{e} {punti[e][pk][0]}" for e in ess) + (f", distribuzione {punti[cid][pk][0]}" if sint[cid].get("misurabile") else ""))

    risultati = {}
    for cid, d in man.items():
        g = gates[cid]
        passa = all(v[0] for v in g.values())
        risultati[cid] = {"id": cid, "nome": d["nome"], "tipo": d["tipo"], "supera_cancelli": passa,
                          "cancelli_falliti": [k for k, v in g.items() if not v[0]],
                          "totale": totale(punti[cid], PESI)}

    def classifica(pesi, solo_passati=True, tipi=("suite", "integrata")):
        el = [c for c in man if man[c]["tipo"] in tipi and (risultati[c]["supera_cancelli"] or not solo_passati)]
        return sorted(el, key=lambda c: -totale(punti[c], pesi))

    base = classifica(PESI)
    for i, c in enumerate(base, 1):
        risultati[c]["posto_suite"] = i
    comp = classifica(PESI, tipi=("componente",))
    for i, c in enumerate(comp, 1):
        risultati[c]["posto_componente"] = i

    # sensibilità
    scen = {"pesi uguali": {k: 10 for k in PESI}}
    for k in PESI:
        for f, et in ((1.2, "+20%"), (0.8, "-20%")):
            p = dict(PESI)
            p[k] = PESI[k] * f
            scen[f"{k} {et}"] = p
    sens = {}
    top_base = set(base[:12])
    for nome, p in scen.items():
        cl = classifica(p)
        sens[nome] = {"ordine": cl, "entra_nei_12": sorted(set(cl[:12]) - top_base), "esce_dai_12": sorted(top_base - set(cl[:12]))}
    for c in base:
        pos = [sens[n]["ordine"].index(c) + 1 for n in sens]
        risultati[c]["posto_min_max"] = [min(pos), max(pos)]
        risultati[c]["posto_pesi_uguali"] = sens["pesi uguali"]["ordine"].index(c) + 1
        risultati[c]["totale_pesi_uguali"] = totale(punti[c], scen["pesi uguali"])

    # registro delle voci {data, criterio, dato, esito, motivazione, autore}
    registro = []
    for cid, d in man.items():
        s = sint[cid]
        for gk, (ok, mot) in gates[cid].items():
            registro.append({"data": rif, "candidato": cid, "criterio": f"{gk} {GATE_NOMI[gk]}",
                             "dato": dato_gate(gk, s, d, ado.get(cid)), "esito": "superato" if ok else "non superato",
                             "motivazione": mot, "autore": AUTORE})
        for pk, (v, mot) in punti[cid].items():
            registro.append({"data": rif, "candidato": cid, "criterio": f"{pk} {NOMI[pk]} (peso {PESI[pk]})",
                             "dato": mot, "esito": f"{round(v, 2)}/5", "motivazione": motivazione_p(pk, d), "autore": AUTORE})

    attuali10 = ["nextcloud", "sh-stack", "opendesk", "carbonio", "lasuite", "onlyoffice", "openxchange", "zimbra", "twake", "bluemind"]
    finale_suite = base[:12]
    estesa = [c for c in base[12:20]]
    out = {
        "titolo": "Registro della selezione delle alternative open source a Microsoft 365 (#77)",
        "data": rif, "metodo": "dati/riferimenti/selezione/metodo.md",
        "soglie": {"G3_rilasci_12m": SOGLIA_RILASCI, "G4_contributori_via_comunita": SOGLIA_CONTRIB_COMUNITA,
                   "G4_organizzazioni_5pc_via_comunita": SOGLIA_ORG_COMUNITA, "G4_contributori_via_ente": SOGLIA_CONTRIB_ENTE},
        "pesi": PESI, "nomi_criteri": NOMI, "cancelli": GATE_NOMI,
        "candidati": [{
            **risultati[c],
            "misure": {k: v for k, v in sint[c].items() if k not in ("scorecard_dettaglio",)},
            "cancelli": {k: {"esito": "superato" if v[0] else "non superato", "motivazione": v[1]} for k, v in gates[c].items()},
            "punteggi": {k: {"voto": round(v[0], 2), "dato": v[1]} for k, v in punti[c].items()},
        } for c in man],
        "classifica_suite": [{"posto": i, "id": c, "nome": man[c]["nome"], "tipo": man[c]["tipo"], "totale": risultati[c]["totale"],
                              "pesi_uguali": risultati[c]["totale_pesi_uguali"], "posto_min_max": risultati[c]["posto_min_max"]}
                             for i, c in enumerate(base, 1)],
        "classifica_componenti": [{"posto": i, "id": c, "nome": man[c]["nome"], "totale": risultati[c]["totale"]} for i, c in enumerate(comp, 1)],
        "sensibilita": sens,
        "lista_finale": {"prime_12_suite": finale_suite, "estensione_fino_a_20": estesa,
                         "componenti_da_combinare": comp},
        "attuali_10": {c: {"supera_cancelli": risultati[c]["supera_cancelli"], "cancelli_falliti": risultati[c]["cancelli_falliti"],
                           "posto": risultati[c].get("posto_suite")} for c in attuali10},
        "registro": registro,
    }
    with open(os.path.join(QUI, "registro.yaml"), "w") as f:
        yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=140)
    scrivi_md(out, man, sint, gates, punti, risultati, base, comp, sens, attuali10)
    print("scritti registro.yaml e registro-tabelle.md (incluso in registro.md)")


def dato_gate(gk, s, d, a):
    if gk == "G1":
        return f"licenza dichiarata {d.get('licenza', {}).get('spdx')}; licenze nei repository {s.get('licenze_misurate')}"
    if gk == "G2":
        return f"repository {s.get('repos')}; ultimo commit {s.get('ultimo_commit')}"
    if gk == "G3":
        return f"rilasci_12m={s.get('rilasci_12m')}, ultimo={s.get('ultimo_rilascio')} ({s.get('ultimo_rilascio_tag')})"
    if gk == "G4":
        return f"contributori_12m={s.get('contributori_12m')}, org>=5%={s.get('org_5pc')}, bus_factor={s.get('bus_factor')}, elephant={s.get('elephant_factor')}, quota_org_ignota={s.get('quota_org_ignota')}"
    if gk == "G5":
        return f"policy GitHub={s.get('politica_sicurezza_github')}, url={s.get('politica_sicurezza_url') or d.get('sicurezza_url')}"
    if gk == "G6":
        return f"prove={len((a or {}).get('prove', []) or [])}, esito agente={((a or {}).get('esito_gate'))}"
    return d.get("escluso_a_priori") or "server pubblico"


def motivazione_p(pk, d):
    return {
        "P1": d.get("copertura_nota", ""), "P4": (d.get("ente") or {}).get("nota", ""),
        "P7": (d.get("licenza") or {}).get("nota", ""), "P8": (d.get("ue") or {}).get("nota", ""),
        "P9": (d.get("supporto") or {}).get("nota", ""), "P10": (d.get("accessibilita") or {}).get("nota", ""),
    }.get(pk, "regola di metodo.md § 4, calcolata da misure.json")


def f(x):
    return "" if x is None else (f"{x:.1f}".replace(".", ",") if isinstance(x, float) else str(x))


def scrivi_md(out, man, sint, gates, punti, risultati, base, comp, sens, attuali10):
    L = []
    L.append("# Registro della selezione delle alternative open source a Microsoft 365\n")
    L.append(f"Bozza di lavoro per #77. Misure e calcoli del **{out['data']}**, generati da `valuta.py` su `misure.json` (`misura.py`), `dati-manuali.yaml` e `adozione.yaml`. Metodo, cancelli e pesi: `metodo.md`. Il registro completo voce per voce è in `registro.yaml`.\n")
    L.append("## 1. Cancelli (pass/fail)\n")
    L.append("| Candidato | Tipo | " + " | ".join(out["cancelli"].keys()) + " | Esito |")
    L.append("|---|---|" + "---|" * len(out["cancelli"]) + "---|")
    for c in man:
        g = gates[c]
        L.append(f"| {man[c]['nome']} | {man[c]['tipo']} | " + " | ".join("sì" if g[k][0] else "**no**" for k in out["cancelli"]) +
                 f" | {'**supera**' if risultati[c]['supera_cancelli'] else 'escluso'} |")
    L.append("\nLegenda: " + "; ".join(f"{k} = {v}" for k, v in out["cancelli"].items()) + ".\n")
    L.append("### Motivi di esclusione\n")
    for c in man:
        if not risultati[c]["supera_cancelli"]:
            L.append(f"- **{man[c]['nome']}**: " + " ".join(f"{k}: {gates[c][k][1]}" for k in risultati[c]["cancelli_falliti"]))
    L.append("\n## 2. Misure principali\n")
    L.append("| Candidato | Rilasci 12m | Ultimo rilascio | Contributori 12m | Bus factor | Org ≥5% | Prima org (quota) | Org ignota | Scorecard | GHSA 24m | Best Practices | Issue 12m chiuse % |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in man:
        s = sint[c]
        if not s.get("misurabile"):
            L.append(f"| {man[c]['nome']} | n/d | | | | | | | | | | |")
            continue
        L.append(f"| {man[c]['nome']} | {s.get('rilasci_12m')} | {s.get('ultimo_rilascio')} | {s.get('contributori_12m')} | {s.get('bus_factor')} | {s.get('org_5pc')} | {s.get('prima_org')} ({f(s.get('quota_prima_org'))}) | {f(s.get('quota_org_ignota'))} | {f(s.get('scorecard'))} | {s.get('avvisi_ghsa_24m')} | {s.get('best_practices') or '–'} | {s.get('issue_12m_chiuse_pc', '')} |")
    L.append("\n## 3. Classifica delle suite e degli insiemi integrati che superano i cancelli\n")
    L.append("| Posto | Alternativa | Tipo | " + " | ".join(f"{k} ({PESI[k]})" for k in PESI) + " | **Totale** | Pesi uguali | Posto min–max (sensibilità) |")
    L.append("|---|---|---|" + "---|" * len(PESI) + "---|---|---|")
    for i, c in enumerate(base, 1):
        L.append(f"| {i} | {man[c]['nome']} | {man[c]['tipo']} | " + " | ".join(f(round(punti[c][k][0], 2) * 1.0) for k in PESI) +
                 f" | **{f(risultati[c]['totale'])}** | {f(risultati[c]['totale_pesi_uguali'])} | {risultati[c]['posto_min_max'][0]}–{risultati[c]['posto_min_max'][1]} |")
    L.append("\n## 4. Componenti da combinare (superano i cancelli)\n")
    L.append("| Posto | Componente | Totale | Blocchi coperti |")
    L.append("|---|---|---|---|")
    for i, c in enumerate(comp, 1):
        L.append(f"| {i} | {man[c]['nome']} | {f(risultati[c]['totale'])} | {punti[c]['P1'][1]} |")
    L.append("\n## 5. Prova di sensibilità\n")
    L.append("| Scenario | Entrano nelle prime 12 | Escono dalle prime 12 |")
    L.append("|---|---|---|")
    for n, v in sens.items():
        L.append(f"| {n} | {', '.join(v['entra_nei_12']) or '–'} | {', '.join(v['esce_dai_12']) or '–'} |")
    L.append("\n## 6. Le 10 alternative attuali alla prova dei cancelli\n")
    L.append("| Alternativa | Supera i cancelli | Cancelli falliti | Posto nella nuova classifica |")
    L.append("|---|---|---|---|")
    for c in attuali10:
        r = risultati[c]
        L.append(f"| {man[c]['nome']} | {'sì' if r['supera_cancelli'] else '**no**'} | {', '.join(r['cancelli_falliti']) or '–'} | {r.get('posto_suite') or '–'} |")
    L.append("\n## 7. Fuori per un solo cancello: punteggio indicativo\n")
    L.append("Solo per informazione: questi candidati **non** entrano in classifica. Il punteggio mostra dove starebbero se il cancello mancato venisse sanato (es. pubblicando una politica di sicurezza o trovando un atto di adozione).\n")
    L.append("| Candidato | Tipo | Cancello mancato | Punteggio indicativo |")
    L.append("|---|---|---|---|")
    for c in sorted(man, key=lambda c: -risultati[c]["totale"]):
        if len(risultati[c]["cancelli_falliti"]) == 1:
            L.append(f"| {man[c]['nome']} | {man[c]['tipo']} | {risultati[c]['cancelli_falliti'][0]} | {f(risultati[c]['totale'])} |")
    L.append("\n## 8. Effetto del cancello proposto G7 (non applicato)\n")
    L.append("G7 = nessuna funzione del nucleo dei requisiti solo nell'edizione proprietaria (metodo.md § 2). Stima con la regola P7 ≤ 2 (open core con funzioni essenziali chiuse), da confermare requisito per requisito:\n")
    g7 = [c for c in man if risultati[c]["supera_cancelli"] and float(man[c]["licenza"]["voto"]) <= 2]
    L.append("- uscirebbero: " + (", ".join(man[c]["nome"] for c in g7) or "nessuno") + ".")
    with open(os.path.join(QUI, "registro-tabelle.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    intro = os.path.join(QUI, "registro-intro.md")
    if os.path.exists(intro):
        with open(intro) as fh:
            testa = fh.read()
        corpo = "\n".join(L[1:])
        with open(os.path.join(QUI, "registro.md"), "w") as fh:
            fh.write(testa.rstrip() + "\n\n---\n\n# Tabelle generate da valuta.py\n" + corpo + "\n")


if __name__ == "__main__":
    main()
