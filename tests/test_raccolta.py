"""Test del classificatore di raccolta/vc_raccolta.py (python3 -m pytest)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "raccolta"))
import vc_raccolta as vc  # noqa: E402

LEGGE = """Codice dell'amministrazione digitale
CAD - Decreto Legislativo 7 marzo 2005, n. 82
Articolo 68.
Analisi comparativa delle soluzioni.
1. Le pubbliche amministrazioni acquisiscono programmi informatici ... a seguito di una valutazione
comparativa di tipo tecnico ed economico ... riuso ... software libero ... cloud ... 1-ter ..."""

VALUTAZIONE = """COMUNE DI ESEMPIO - Determinazione dirigenziale n. 123 del 4/3/2025
Oggetto: valutazione comparativa ai sensi dell'art. 68 del d.lgs. 82/2005 (CAD) per la fornitura del software
di protocollo informatico. CIG B1234567AB.
Sono state esaminate le soluzioni individuate: Soluzione A riuso dal catalogo Developers Italia;
Soluzione B software open source; Soluzione C Maggioli in cloud. Costo complessivo (TCO) euro 12.000,00.
Ai sensi del comma 1-ter si motiva ..."""


def classe(testo):
    punti, segnali = vc.valuta(testo)
    prove = vc.concretezza(testo)
    if re.search(vc.NORMATIVO, testo, re.I | re.M):
        return "testo_normativo"
    if punti >= 7 and "valutazione comparativa" in segnali and len(prove) >= 2:
        return "valutazione_comparativa"
    return "candidato" if punti >= 4 else "non_pertinente"


def test_testo_di_legge_non_e_una_valutazione():
    assert classe(LEGGE) == "testo_normativo"


def test_valutazione_reale_riconosciuta():
    assert classe(VALUTAZIONE) == "valutazione_comparativa"
    assert set(vc.concretezza(VALUTAZIONE)) >= {"CIG", "importi in euro", "atto numerato"}


def test_cig_estratto():
    assert vc.CIG_RE.findall(VALUTAZIONE) == ["B1234567AB"]


def test_testo_estraneo():
    assert classe("Avviso di gara per la manutenzione del verde pubblico") == "non_pertinente"
