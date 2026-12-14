"""Controlli deterministici sulle analisi LLM (strumenti/analisi_llm.py)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "strumenti"))
import analisi_llm as A  # noqa: E402


def scheda(reqs, scelta="proprietario"):
    ids = A.schema_ids()
    righe = {i: {"id": i, "applicabile": False, "presenza": "non_applicabile", "qualita": None, "citazione": "", "nota": ""} for i in ids}
    righe.update({r["id"]: r for r in reqs})
    return {"categoria_scelta": scelta, "completezza": "valutazione_nel_documento", "requisiti": list(righe.values())}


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


C = "Si è consultato il catalogo Developers Italia"


def test_tre_fasi_sommarie_conforme_formale():
    s = scheda([r("B1", 1, C), r("C2", 1, C), r("D1", 1, C), r("A3", 1, C), r("E1", 1, C), r("E3", 0), r("F3", 0)])
    calc, _ = A.controlla(s, TESTO)
    assert calc["conformita_formale"] == "conforme" and calc["fasi_mancanti"] == []
    assert calc["fasi"]["esigenze"] == {"presente": True, "sforzo": "sommario"}
    assert calc["merito"] == "basso" and calc["essenziali_mancanti"] == ["E3", "F3"]


def test_fase_di_rito_non_conforme_formale():
    s = scheda([r("B1", 2, C), r("C2", 0), r("A3", 2, C)], scelta="open_source")
    calc, _ = A.controlla(s, TESTO)
    assert calc["conformita_formale"] == "non_conforme" and calc["fasi_mancanti"] == ["riuso_open_source"]
    assert calc["fasi"]["riuso_open_source"]["sforzo"] == "assente"


def test_sforzo_documentato():
    s = scheda([r("B1", 3, C), r("B4", 2, C), r("C2", 3, C), r("A3", 3, C)], scelta="riuso")
    calc, _ = A.controlla(s, TESTO)
    assert calc["fasi"]["esigenze"]["sforzo"] == "documentato" and calc["fasi"]["riuso_open_source"]["sforzo"] == "documentato"


def test_merito_sale_con_riuso_ma_essenziale_a_zero_lo_limita():
    base = [r("B1", 2, C), r("C2", 2, C), r("A3", 2, C), r("F1", 1, C)]
    assert A.controlla(scheda(base, scelta="riuso"), TESTO)[0]["merito"] == "alto"
    assert A.controlla(scheda(base, scelta="misto"), TESTO)[0]["merito"] == "medio"
    calc, _ = A.controlla(scheda(base + [r("C4", 0)], scelta="riuso"), TESTO)
    assert calc["merito"] == "medio" and calc["essenziali_mancanti"] == ["C4"]


def test_proprietario_senza_ricerca_merito_basso():
    s = scheda([r("B1", 3, C), r("C2", 0), r("D1", 0), r("A3", 3, C), r("E1", 3, C), r("E3", 3, C), r("F1", 3, C), r("F2", 3, C), r("F3", 3, C)])
    assert A.controlla(s, TESTO)[0]["merito"] == "basso"


def test_rinvio_ad_altro_atto_non_determinabile():
    s = scheda([r("A3", 0)])
    s["completezza"] = "valutazione_in_altro_atto"
    calc, _ = A.controlla(s, TESTO)
    assert calc["conformita_formale"] == "non_determinabile" and calc["merito"] == "non_determinabile"


def test_fase_non_applicabile_non_conta():
    s = scheda([r("B1", 1, C), r("A3", 1, C)])  # C2 e D1 non si applicano (atto anteriore alle LG)
    calc, _ = A.controlla(s, TESTO)
    assert calc["fasi"]["riuso_open_source"] == {"presente": None, "sforzo": "non_applicabile"}
    assert calc["conformita_formale"] == "conforme"


def test_f3_essenziale_solo_per_proprietario():
    s = scheda([r("A3", 2, C), r("F3", 0)], scelta="riuso")
    calc, _ = A.controlla(s, TESTO)
    assert "F3" not in calc["essenziali_mancanti"]


def test_marchio_senza_motivazione_non_conforme_formale():
    s = scheda([r("B1", 2, C), r("B4", 0), r("C2", 2, C), r("D1", 1, C), r("A3", 2, C), r("E1", 1, C)])
    calc, _ = A.controlla(s, TESTO)
    assert calc["fasi_mancanti"] == ["esigenze"] and calc["conformita_formale"] == "non_conforme"
