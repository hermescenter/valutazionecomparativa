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
