#!/usr/bin/env python3
"""Copia docs/requisiti.md (senza front matter e sintassi Jekyll) negli skill per LLM
e ne ricava docs/_data/requisiti.json (id, testo breve, livello, bloccante) per il cruscotto.

Uso: python3 strumenti/aggiorna_skill.py [--controlla]   (con --controlla esce con errore se le copie sono vecchie)
"""
import json
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
SRC = R / "docs/requisiti.md"
DEST = [R / "skill/analisi-valutazione-comparativa/requisiti.md", R / "skill/produzione-valutazione-comparativa/requisiti.md"]


def testo():
    t = SRC.read_text(encoding="utf-8")
    t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
    t = re.sub(r"\]\((ricerca/[^)]+|requisiti\.html)\)", lambda m: "](https://valutazionecomparativa.it/" + m.group(1) + ")", t)
    return "<!-- copia generata da docs/requisiti.md con strumenti/aggiorna_skill.py: non modificare qui -->\n" + t.lstrip()


def elenco():
    """Righe delle tabelle dei requisiti: | **ID** ⛔ | testo | livello | ... |"""
    out = []
    for riga in SRC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\*\*([A-H]\d+)\*\*\s*(⛔)?\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|", riga)
        if not m:
            continue
        idr, bl, txt, terza = m.groups()
        txt = re.sub(r"\*\*|`", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", txt))
        livello = "OPZIONALE" if idr.startswith("H") else re.sub(r"\*\*", "", terza)
        breve = re.split(r"(?<=\.)(?<!es\.)\s(?=[A-ZÈ«])", txt, maxsplit=1)[0]
        out.append({"id": idr, "bloccante": bool(bl), "livello": livello, "breve": breve, "testo": txt})
    return out


def main():
    dati = json.dumps({"requisiti": elenco()}, ensure_ascii=False, indent=1) + "\n"
    dj = R / "docs/_data/requisiti.json"
    t, vecchie = testo(), []
    if "--controlla" in sys.argv:
        if not dj.exists() or dj.read_text(encoding="utf-8") != dati:
            vecchie.append(str(dj.relative_to(R)))
    else:
        dj.write_text(dati, encoding="utf-8")
    for d in DEST:
        if "--controlla" in sys.argv:
            if not d.exists() or d.read_text(encoding="utf-8") != t:
                vecchie.append(str(d.relative_to(R)))
        else:
            d.write_text(t, encoding="utf-8")
    if vecchie:
        print("skill non allineati a docs/requisiti.md:", ", ".join(vecchie), "→ python3 strumenti/aggiorna_skill.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
