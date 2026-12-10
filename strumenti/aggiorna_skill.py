#!/usr/bin/env python3
"""Copia docs/requisiti.md (senza front matter e sintassi Jekyll) negli skill per LLM.

Uso: python3 strumenti/aggiorna_skill.py [--controlla]   (con --controlla esce con errore se le copie sono vecchie)
"""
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


def main():
    t, vecchie = testo(), []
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
