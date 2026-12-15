#!/usr/bin/env python3
"""Genera il kit di identità di Valutazione Comparativa.

Scrive i sorgenti SVG in docs/brand/ e i PNG in docs/brand/png/ (ImageMagick `convert`),
poi copia favicon, logo e anteprima Open Graph in docs/assets/.
I PNG si rendono con Chrome/Chromium headless e il carattere Titillium Web della copia locale
di Bootstrap Italia (docs/assets/vendor/bootstrap-italia/fonts); ImageMagick serve solo per ridimensionare.

Uso:  python3 docs/brand/genera.py
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

QUI = Path(__file__).resolve().parent
DOCS = QUI.parent
PNG = QUI / "png"
ASSETS = DOCS / "assets"
FONTS = DOCS / "assets/vendor/bootstrap-italia/fonts"

BLU, BLU_SCURO, NOTTE, AZZURRO, VERDE = "#0066CC", "#004D99", "#17324D", "#E6F0FA", "#008055"
FONT = "Titillium Web, DejaVu Sans, sans-serif"
NOME, MOTTO = "Valutazione Comparativa", "Valutazione tecnica del software negli acquisti PA (art. 68 CAD)"
SITO = "valutazionecomparativa.it"
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "chromium"
COPERTINE = (("copertina-x-mastodon", 1500, 500), ("copertina-linkedin", 1584, 396),
             ("copertina-facebook", 1640, 624), ("copertina-youtube", 2560, 1440),
             ("anteprima-github", 1280, 640), ("anteprima-social", 1200, 630),
             ("telegram-bot-descrizione", 640, 360))
FONTFACE = "".join(
    f"@font-face{{font-family:'Titillium Web';font-weight:{p};src:url('{(FONTS / f'titillium-web-v10-latin-ext_latin-{n}.ttf').as_uri()}')}}"
    for p, n in ((300, "300"), (400, "regular"), (600, "600"), (700, "700")))


def simbolo(carta, accento=VERDE, inchiostro=BLU):
    """Il simbolo (64x64, senza sfondo): un documento di procedura con il codice </> e una
    matrice comparativa a due colonne (soluzione A in grigio, soluzione B con le spunte verdi).
    `carta` è il colore del foglio, `inchiostro` quello di codice e criteri (di solito lo sfondo)."""
    scuro = carta.lower() != "#fff"
    piega = "#4D94DB" if scuro else "#CFE0F3"
    grigio = "#7FB2E5" if scuro else "#C5CED8"
    righe = (30, 39, 48)
    criteri = "".join(f'<rect x="17" y="{y - 1.5}" width="12" height="3" rx="1.5"/>' for y in righe)
    puntiA = "".join(f'<circle cx="35" cy="{y}" r="3"/>' for y in righe)
    puntiB = "".join(f'<circle cx="44" cy="{y}" r="3.6"/>' for y in righe)
    spunte = "".join(f"M42.3 {y + .1}l1.2 1.2 2.3-2.6" for y in righe)
    return f"""<path d="M14 9h26l10 10v36a2 2 0 0 1-2 2H14a2 2 0 0 1-2-2V11a2 2 0 0 1 2-2z" fill="{carta}"/>
<path d="M40 9v8a2 2 0 0 0 2 2h8" fill="{piega}"/>
<g fill="none" stroke="{inchiostro}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 14.5l-3.5 3.5 3.5 3.5M30 14.5l3.5 3.5-3.5 3.5M27 13.5l-3 9"/></g>
<g fill="{inchiostro}">{criteri}</g><g fill="{grigio}">{puntiA}</g><g fill="{accento}">{puntiB}</g>
<path d="{spunte}" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>"""


def svg(w, h, corpo, label=NOME, vb=None):
    vb = vb or f"0 0 {w} {h}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" '
            f'role="img" aria-label="{label}">\n{corpo}\n</svg>\n')


def marchio(x, y, scala, fondo=BLU, linea="#fff"):
    """Logo completo (quadrato arrotondato + bilancia) posizionato e scalato."""
    return (f'<g transform="translate({x},{y}) scale({scala})"><rect width="64" height="64" rx="14" fill="{fondo}"/>'
            f'{simbolo(linea, VERDE, fondo)}</g>')


def testo(x, y, s, size, colore, peso=700, ancora="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{peso}" '
            f'fill="{colore}" text-anchor="{ancora}">{s}</text>')


def copertina(w, h, scala_logo=None):
    """Fascia blu con logo negativo, nome, motto e dominio, centrata in verticale."""
    m = scala_logo or min(h / 160, w * 0.9 / (5.0 * 64))
    lato = 64 * m
    x0 = max(w * 0.05, (w - 4.6 * lato) / 2)  # logo + spazio + testo (circa 3 lati in Titillium)
    y0 = (h - lato) / 2
    tx = x0 + lato + 0.55 * lato
    corpo = [f'<rect width="{w}" height="{h}" fill="{BLU}"/>',
             f'<rect y="{h - h * 0.11:.0f}" width="{w}" height="{h * 0.11:.0f}" fill="{BLU_SCURO}"/>',
             marchio(x0, y0, m, "#fff", BLU),
             testo(tx, y0 + lato * 0.48, NOME, 0.30 * lato, "#fff"),
             testo(tx, y0 + lato * 0.80, MOTTO, 0.13 * lato, AZZURRO, 400),
             testo(w / 2, h - h * 0.035, SITO + " · Hermes Center", h * 0.045, "#fff", 600, "middle")]
    return svg(w, h, "\n".join(corpo))


def avatar(bot=False):
    """Avatar quadrato 640: il simbolo sta nel cerchio di ritaglio di Telegram."""
    k = 1.0 if bot else 1.12  # il simbolo (bbox 38x48 su 64) resta ben dentro il cerchio di Telegram
    dy = -6 if bot else 0
    corpo = (f'<rect width="100" height="100" fill="{BLU}"/>'
             f'<g transform="translate({50 - 31 * k:.2f},{50 - 33 * k + dy:.2f}) scale({k})">'
             f'{simbolo("#fff", VERDE, BLU)}</g>')
    if bot:
        corpo += (f'<rect x="35" y="76" width="30" height="13" rx="6.5" fill="{VERDE}"/>'
                  f'<text x="50" y="85.6" font-family="{FONT}" font-size="9" font-weight="700" fill="#fff" '
                  f'text-anchor="middle">BOT</text>')
    return svg(640, 640, corpo, vb="0 0 100 100")


def scrivi(nome, contenuto):
    (QUI / nome).write_text(contenuto, encoding="utf-8")



# ── Anteprima social in stile rivista (#72) ─────────────────────────────────────────────────────────
# Regola del 15/12/2026 per tutti i progetti: anteprima evocativa e autorevole, nella lingua del sito.
# Stile ripreso da hermescenter/opensource1st scripts/og/og_langs.py: carta calda, caratteri con grazie, filetti.
# A destra la «matrice» dei 23 requisiti per fase, con i requisiti essenziali cerchiati: viene da docs/_data/requisiti.json.
CARTA, INCH, SPENTO, FILETTO = "#F6F2EA", "#22201C", "#5F5A52", "#B9B2A6"
FASI_OG = (("Esigenze", ("B1", "B4", "B5"), "#B7792A"),
           ("Riuso e open source", ("C2", "C3", "C4", "D1", "D3", "D4", "D6"), "#1F3A5F"),
           ("Scelta della soluzione", ("A3", "E1", "E2", "E3", "F1", "F2", "F3", "F6", "G1"), "#5E7F5A"),
           ("Documento", ("A1", "A5", "G3", "G5"), "#D9D3C7"))
SERIF = '"C059","Bitstream Charter","Nimbus Roman","DejaVu Serif",serif'


# etichette brevi dei requisiti per l'anteprima: i codici da soli non si capivano (commento di Carlo Piana, #73)
ETICHETTE_OG = {
    "B1": "fabbisogno", "B4": "niente marchi", "B5": "costo del cambio",
    "C2": "prima il riuso", "C3": "qualità dei candidati", "C4": "scarti motivati", "D1": "poi l'open source",
    "D3": "catalogo europeo", "D4": "licenza", "D6": "anche come servizio",
    "A3": "confronto vero", "E1": "proprietario solo se serve", "E2": "fare o comprare", "E3": "requisiti di ammissione",
    "F1": "criteri di legge", "F2": "costo complessivo", "F3": "costo di uscita", "F6": "cloud qualificato",
    "G1": "decisione coerente",
    "A1": "chi decide e cosa", "A5": "pubblicazione", "G3": "codice della PA", "G5": "quando rifarla",
}


def anteprima_rivista(w, h):
    import html as H
    import json
    req = {r["id"]: r for r in json.loads((DOCS / "_data/requisiti.json").read_text(encoding="utf-8"))["requisiti"]}
    m = re.search(r"\*\*Versione ([\d.]+) del ([\d/]+)", (DOCS / "requisiti.md").read_text(encoding="utf-8"))
    ver = f"requisiti {m.group(1)} del {m.group(2)}" if m else ""
    righe = []
    for nome, ids, col in FASI_OG:
        celle = "".join(
            f'<i class="{"ess" if req.get(i, {}).get("bloccante") else ""}">{H.escape(ETICHETTE_OG[i])}</i>'
            for i in ids)
        righe.append(f'<div class="riga" style="border-left:7px solid {col}"><b>{H.escape(nome)}</b>'
                     f'<div class="celle">{celle}</div></div>')
    css = f"""*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{w}px;height:{h}px;overflow:hidden}}
body{{background:{CARTA};color:{INCH};font-family:{SERIF};position:relative}}
.cornice{{position:absolute;inset:22px;border:1.5px solid {INCH}}}.cornice:after{{content:"";position:absolute;inset:5px;border:.8px solid {FILETTO}}}
.l{{position:absolute;left:66px;top:58px;width:{w*0.44:.0f}px;bottom:84px;display:flex;flex-direction:column}}
.testata{{font-size:21px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;display:flex;gap:14px;align-items:baseline;white-space:nowrap}}
.testata span{{font-weight:400;letter-spacing:.06em;color:{SPENTO};font-size:17px;text-transform:none;font-style:italic}}
.filetto{{border-top:2.2px solid {INCH};border-bottom:.8px solid {INCH};padding-top:3px;margin:16px 0 24px}}
h1{{font-size:46px;font-weight:700;line-height:1.08;text-wrap:balance}}
.k{{margin-top:20px;font-style:italic;font-size:23px;color:{SPENTO};line-height:1.3;text-wrap:balance}}
.tre{{margin-top:auto;border-top:.8px solid {FILETTO};padding-top:12px;font-size:19px;line-height:1.45}}
.tre em{{color:{SPENTO}}}
.piede{{position:absolute;left:66px;right:66px;bottom:38px;font-size:16.5px;color:{SPENTO};display:flex;justify-content:space-between;letter-spacing:.03em}}
.m{{position:absolute;right:58px;top:60px;width:{w*0.43:.0f}px}}
.m .tit{{font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:{SPENTO};border-bottom:.8px solid {FILETTO};padding-bottom:7px;margin-bottom:11px}}
.riga{{margin-bottom:10px;padding-left:11px}}.riga b{{display:block;font-size:16px;font-weight:700;margin-bottom:5px}}
.celle{{display:flex;flex-wrap:wrap;gap:5px 6px}}
.celle i{{font-style:normal;font-size:15.5px;line-height:1;padding:4px 7px;border:.8px solid {FILETTO};background:#FFFDF8}}
.celle i.ess{{border:2px solid {INCH};font-weight:700}}
.m .nota{{font-size:14px;color:{SPENTO};margin-top:2px;display:flex;align-items:center;gap:8px}}
.m .nota i{{display:inline-block;width:18px;height:13px;border:2px solid {INCH}}}"""
    return (f'<!doctype html><html lang="it"><head><meta charset="utf-8"><style>{FONTFACE}{css}</style></head><body>'
            f'<div class="cornice"></div><div class="l"><div class="testata">Valutazione Comparativa</div>'
            f'<div class="filetto"></div><h1>La valutazione comparativa del software nella PA</h1>'
            f'<p class="k">Art. 68 del Codice dell’amministrazione digitale:<br>prima il riuso e il software libero</p>'
            f'<div class="tre">Per ogni documento tre risposte: <em>completezza</em>,<br><em>conformità formale</em> alle Linee guida AgID, <em>merito</em>.</div></div>'
            f'<div class="m"><div class="tit">Che cosa si controlla: 23 requisiti in 4 fasi</div>{"".join(righe)}'
            f'<div class="nota"><i></i>in grassetto i requisiti essenziali</div></div>'
            f'<div class="piede"><span>{SITO} · base dati aperta · skill per LLM · Hermes Center</span><span>{H.escape(ver)}</span></div>'
            '</body></html>')


def rendi_anteprime():
    """Scrive png/anteprima-social.png (1200x630) e png/anteprima-github.png (1280x640) nello stile rivista."""
    with tempfile.TemporaryDirectory() as tmp:
        for nome, w, h in (("anteprima-social", 1200, 630), ("anteprima-github", 1280, 640)):
            pagina = Path(tmp) / f"{nome}.html"
            pagina.write_text(anteprima_rivista(w, h), encoding="utf-8")
            subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", f"--window-size={w},{h}", f"--screenshot={PNG / (nome + '.png')}",
                            pagina.as_uri()], check=True, capture_output=True)

def main():
    scrivi("logo.svg", svg(64, 64, f'<rect width="64" height="64" rx="14" fill="{BLU}"/>\n' + simbolo("#fff", VERDE, BLU)))
    scrivi("logo-negativo.svg", svg(64, 64, f'<rect width="64" height="64" rx="14" fill="#fff"/>\n' + simbolo(BLU, VERDE, "#fff")))
    scrivi("simbolo-blu.svg", svg(64, 64, simbolo(BLU, VERDE, "#fff")))
    scrivi("simbolo-bianco.svg", svg(64, 64, simbolo("#fff", VERDE, BLU)))
    for nome, fondo, col, logo_f, logo_l, sub in (("logotipo.svg", "none", NOTTE, BLU, "#fff", "#5C6F82"),
                                                  ("logotipo-negativo.svg", NOTTE, "#fff", "#fff", BLU, AZZURRO)):
        corpo = (f'<rect width="760" height="140" fill="{fondo}"/>' if fondo != "none" else "") + \
            marchio(20, 20, 100 / 64, logo_f, logo_l) + testo(140, 72, NOME, 46, col if fondo == "none" else "#fff") + \
            testo(141, 108, "Strumenti, dati e comunità per l'art. 68 del CAD", 22, sub, 400)
        scrivi(nome, svg(760, 140, corpo))
    scrivi("avatar-canale.svg", avatar(False))
    scrivi("avatar-bot.svg", avatar(True))
    for nome, w, h in COPERTINE:
        scala = {"copertina-youtube": 4.2, "copertina-linkedin": 2.2, "telegram-bot-descrizione": 1.55}.get(nome)
        scrivi(f"{nome}.svg", copertina(w, h, scala))

    # PNG con Titillium Web dalla copia locale
    PNG.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        def chrome(sorgente, uscita, w, h, trasparente=False):
            """Rende un SVG in PNG con Chrome headless e Titillium Web locale (ImageMagick lo ignorava)."""
            pagina = tmp / (uscita + ".html")
            pagina.write_text(
                "<!doctype html><meta charset=utf-8><style>" + FONTFACE +
                f"html,body{{margin:0;background:transparent}}img{{display:block;width:{w}px;height:{h}px}}</style>"
                f"<img src='{(QUI / sorgente).as_uri()}'>", encoding="utf-8")
            # l'SVG in <img> non vede i font della pagina: lo si incorpora inline
            svgtxt = (QUI / sorgente).read_text(encoding="utf-8")
            svgtxt = re.sub(r'width="[^"]+" height="[^"]+" viewBox', f'width="{w}" height="{h}" viewBox', svgtxt, count=1)
            pagina.write_text("<!doctype html><meta charset=utf-8><style>" + FONTFACE +
                              "html,body{margin:0;background:transparent;overflow:hidden}svg{display:block}</style>" + svgtxt,
                              encoding="utf-8")
            cmd = [CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                   "--force-device-scale-factor=1", f"--window-size={w},{h}", f"--screenshot={PNG / uscita}"]
            if trasparente:
                cmd.append("--default-background-color=00000000")
            subprocess.run(cmd + [pagina.as_uri()], check=True, capture_output=True)

        def c(*a):
            subprocess.run(["convert", *map(str, a)], check=True, cwd=PNG)

        chrome("logo.svg", "logo-1024.png", 1024, 1024, True)
        for s in (16, 32, 48, 64, 128, 180, 192, 256, 512):
            c("logo-1024.png", "-resize", f"{s}x{s}", f"logo-{s}.png")
        c("logo-16.png", "logo-32.png", "logo-48.png", "favicon.ico")
        for f in ("avatar-canale", "avatar-bot"):
            chrome(f"{f}.svg", f"{f}-640.png", 640, 640)
            c(f"{f}-640.png", "-resize", "512x512", f"{f}-512.png")
        chrome("avatar-canale.svg", "profilo-1080.png", 1080, 1080)
        c("profilo-1080.png", "-resize", "400x400", "profilo-400.png")
        for f in ("logotipo", "logotipo-negativo"):
            chrome(f"{f}.svg", f"{f}.png", 1520, 280, True)
        for f in ("logo-negativo", "simbolo-blu", "simbolo-bianco"):
            chrome(f"{f}.svg", f"{f}.png", 400, 400, True)
        for f, w, h in COPERTINE:
            chrome(f"{f}.svg", f"{f}.png", w, h)

    rendi_anteprime()  # sostituisce le due anteprime piatte con quelle in stile rivista (#72)

    # file usati dal sito
    shutil.copy(QUI / "logo.svg", ASSETS / "logo.svg")
    shutil.copy(QUI / "logotipo-negativo.svg", ASSETS / "logotipo-negativo.svg")
    shutil.copy(PNG / "logo-32.png", ASSETS / "favicon-32.png")
    shutil.copy(PNG / "logo-180.png", ASSETS / "apple-touch-icon.png")
    shutil.copy(PNG / "logo-512.png", ASSETS / "logo-512.png")
    shutil.copy(PNG / "anteprima-social.png", ASSETS / "og.png")
    shutil.copy(PNG / "favicon.ico", DOCS / "favicon.ico")
    print("kit generato in", QUI)


if __name__ == "__main__":
    main()
