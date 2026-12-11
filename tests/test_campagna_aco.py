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


def test_tetto_e_priorita():
    assert REGOLA["max_cig_per_ente"] == 10
    pr = {c["codice"]: c["priorita"] for c in REGOLA["classi"]}
    assert pr["licenza"] < pr["manutenzione"] and pr["cloud"] < pr["supporto"]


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
