"""Regola di selezione dei CIG della campagna FOIA in Accesso Civico Online (D-29, #19, #21)."""
import importlib.util
from pathlib import Path

import yaml

QUI = Path(__file__).resolve().parents[1] / "strumenti/campagna_aco"
spec = importlib.util.spec_from_file_location("seleziona_cig", QUI / "seleziona_cig.py")
sel = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sel)
REGOLA = yaml.safe_load((QUI / "regola.yaml").read_text(encoding="utf-8"))


def riga(cpv="", servizio=""):
    return {"cod_cpv": cpv, "servizio": servizio}


def test_classi_per_cpv():
    assert sel.classe(REGOLA, riga("48218000-9")) == "licenza"
    assert sel.classe(REGOLA, riga("72212000-4")) == "sviluppo"
    assert sel.classe(REGOLA, riga("72268000-1")) == "fornitura"
    assert sel.classe(REGOLA, riga("72416000-9")) == "cloud"
    assert sel.classe(REGOLA, riga("72267000-4")) == "manutenzione"
    assert sel.classe(REGOLA, riga("72261000-2")) == "supporto"


def test_server_e_non_software_esclusi():
    assert sel.classe(REGOLA, riga("48820000-2")) is None   # server
    assert sel.classe(REGOLA, riga("30213000-5")) is None   # personal computer
    assert sel.classe(REGOLA, riga("72500000-0")) is None   # servizi informatici generici


def test_marchio_vince_sul_cpv():
    assert sel.classe(REGOLA, riga("72000000-5", "cloud")) == "cloud"
    assert sel.classe(REGOLA, riga("72000000-5", "licenza")) == "licenza"


def r_cloud(testo, provider="", servizio="cloud"):
    return {"cod_cpv": "72000000", "servizio": servizio, "provider": provider, "testo": testo}


def test_saas_e_software_iaas_no():
    """D-30: il SaaS è software, il cloud senza software no."""
    assert sel.e_software_cloud(REGOLA, r_cloud("ACQUISTO LICENZE OFFICE 365", "Microsoft"), "cloud")
    assert sel.e_software_cloud(REGOLA, r_cloud("RINNOVO GOOGLE WORKSPACE 3 ANNI", "Google"), "cloud")
    assert not sel.e_software_cloud(REGOLA, r_cloud("RINNOVO N.8 ISTANZE RISERVATE AZURE", "Microsoft"), "cloud")
    assert not sel.e_software_cloud(REGOLA, r_cloud("SERVIZI CLOUD PROGETTO X", "TIM"), "cloud")
    assert not sel.e_software_cloud(REGOLA, r_cloud("MACCHINE VIRTUALI IN CLOUD", "", ""), "licenza")
    # una licenza «server» senza cloud resta software
    assert sel.e_software_cloud(REGOLA, {"cod_cpv": "48", "servizio": "", "testo": "LICENZE WINDOWS SERVER"}, "licenza")


def u(cig, imp, testo="", agg="", provider=""):
    x = {"cig": cig, "importo": imp, "testo_intero": testo, "aggiudicatari": agg, "provider": provider}
    x["famiglia"] = sel.famiglia(REGOLA, x)
    return x


def test_quote_poi_importo():
    """D-30: uno Microsoft, uno Google, uno per gestionale; il resto per importo."""
    uu = [u(f"X{i:02d}", 100000 - i) for i in range(12)]
    uu += [u("MS1", 500, "LICENZE OFFICE 365"), u("MS2", 900, "MICROSOFT TEAMS"),
           u("GO1", 300, "GOOGLE WORKSPACE"), u("HA1", 200, agg="HALLEY INFORMATICA S.R.L."),
           u("MA1", 250, agg="MAGGIOLI S.P.A.")]
    scelti, resto = sel.scegli(REGOLA, uu)
    cig = [x["cig"] for x in scelti]
    assert len(scelti) == REGOLA["max_cig_per_ente"]
    assert cig[:4] == ["MS2", "GO1", "MA1", "HA1"]        # il Microsoft più costoso, poi gestionali per importo
    assert cig[4:] == [f"X{i:02d}" for i in range(6)]     # poi solo importo
    assert "MS1" in {x["cig"] for x in resto}


def test_poche_voci_tutte_scelte():
    scelti, resto = sel.scegli(REGOLA, [u("A", 10), u("B", 20)])
    assert [x["cig"] for x in scelti] == ["B", "A"] and not resto


def test_categoria_e_schema_per_aco():
    cat = yaml.safe_load((QUI / "categoria.yaml").read_text(encoding="utf-8"))
    assert cat["formato"] == "aco.categoria-richiesta/1"
    assert cat["variabili_obbligatorie"] == ["cig"]
    assert 1 <= len(cat["documenti_richiesti"]) <= 5
    sch = yaml.safe_load((QUI / "estrazione.yaml").read_text(encoding="utf-8"))
    assert sch["formato"] == "aco.schema-estrazione/1"
    assert cat["codice"] in sch["applica_a"]["categorie"]
    nomi = {c["nome"] for c in sch["campi"]}
    assert all(set(d["campi"]) <= nomi for d in sch["domande"])
