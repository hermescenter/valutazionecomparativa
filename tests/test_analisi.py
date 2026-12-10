"""Controlli deterministici sulle analisi LLM (strumenti/analisi_llm.py)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "strumenti"))
import analisi_llm as A  # noqa: E402


def scheda(reqs, scelta="proprietario"):
    ids = A.schema_ids()
    righe = {i: {"id": i, "applicabile": False, "presenza": "non_applicabile", "qualita": None, "citazione": "", "nota": ""} for i in ids}
    righe.update({r["id"]: r for r in reqs})
    return {"categoria_scelta": scelta, "motivo_non_valutabile": None, "requisiti": list(righe.values())}


def r(i, q, cit=""):
    pres = {0: "assente", 1: "parziale", 2: "presente", 3: "presente"}[q]
    return {"id": i, "applicabile": True, "presenza": pres, "qualita": q, "citazione": cit, "nota": ""}


TESTO = "Oggetto: AGGIORNAMENTO LICENZE - DITTA X SRL -\nEURO 1.708,00\nSi è consultato il catalogo Developers Italia in data 3 marzo, senza risultati utili per la contabi-\nlità comunale."


def test_citazione_trovata_con_a_capo_e_sillabazione():
    s = scheda([r("C2", 2, "consultato il catalogo Developers Italia in data 3 marzo, senza risultati utili per la contabilità comunale"),
                r("A1", 1, "AGGIORNAMENTO LICENZE - DITTA X SRL - EURO 1.708,00")])
    _, problemi = A.controlla(s, TESTO)
    assert not [p for p in problemi if "citazione" in p]


def test_citazione_inventata_segnalata():
    s = scheda([r("C2", 2, "è stata svolta una ricerca approfondita su Developers Italia e sul catalogo europeo")])
    _, problemi = A.controlla(s, TESTO)
    assert any(p.startswith("C2: citazione non trovata") for p in problemi)


def test_bloccante_a_zero_non_conforme():
    s = scheda([r("A3", 0), r("B1", 3, "Si è consultato il catalogo Developers Italia")])
    calc, _ = A.controlla(s, TESTO)
    assert calc["esito"] == "non_conforme" and calc["bloccanti_mancanti"] == ["A3"]


def test_f3_bloccante_solo_per_proprietario():
    s = scheda([r("A3", 2, "Si è consultato il catalogo Developers Italia"), r("F3", 0)], scelta="riuso")
    calc, _ = A.controlla(s, TESTO)
    assert "F3" not in calc["bloccanti_mancanti"]
