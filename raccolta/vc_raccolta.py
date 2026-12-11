#!/usr/bin/env python3
"""Raccolta dei documenti di valutazione comparativa (art. 68 CAD) pubblicati dalle PA.

Crawler del progetto Valutazione Comparativa (obiettivi #2 e #3, ticket #15 e #16).

Flusso:
  semi importa FILE.csv   importa URL di partenza (ricerca web, segnalazioni, crawler dei siti)
  scarica                 scarica i semi (una richiesta ogni N secondi per sito). I semi sono atti pubblicati
                          per obbligo di legge: se robots.txt li esclude si scaricano lo stesso e il divieto
                          si registra (art. 9, c. 1, d.lgs. 33/2013 vieta filtri ai motori di ricerca
                          in «Amministrazione trasparente»). Se il server rifiuta (403, TLS, rete) riprova con
                          raccolta/rete/scarica.mjs: Chrome dal server, poi Chrome dalla connessione residenziale
                          (via registrata in `accesso`); niente CAPTCHA, login o moduli;
                          da una pagina HTML segue i link a documenti (PDF, DOC, ODT…) che
                          sembrano valutazioni comparative, un solo livello
  analizza                estrae il testo (pdftotext, OCR con tesseract se serve), riconosce i documenti
                          di valutazione comparativa e ne estrae i metadati (CIG, date, fornitori, esito)
  esporta                 scrive dati/export/documenti.csv e .json e docs/_data/documenti.json per il sito
  stato                   conteggi

Base dati: SQLite in $VC_DATI/valutazioni.sqlite; file originali in $VC_DATI/archivio/<sha256[:2]>/<sha256>.<ext>
(predefinito $VC_DATI = ~/dati, fuori da git). Nel repository vanno solo le esportazioni dei metadati.

Uso: python3 raccolta/vc_raccolta.py [--dati DIR] COMANDO ...
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.robotparser
from pathlib import Path

import requests
from bs4 import BeautifulSoup

VERSIONE = "0.2"
UA = f"ValutazioneComparativaBot/{VERSIONE} (+https://valutazionecomparativa.it/crawler.html)"
REPO = Path(__file__).resolve().parent.parent
PAUSA = 5.0            # secondi fra due richieste allo stesso sito
MAX_BYTE = 40_000_000  # file più grandi si saltano
TIMEOUT = 60
EST_DOC = (".pdf", ".doc", ".docx", ".odt", ".rtf", ".p7m", ".zip")
PAROLE_LINK = re.compile(r"valutazion|comparativ|art\.?\s*68|analisi|relazione|determin|allegat|riuso|software", re.I)

SCHEMA = """
CREATE TABLE IF NOT EXISTS semi(
  url TEXT PRIMARY KEY, ente TEXT, tipo_ente TEXT, titolo TEXT, data_documento TEXT, tipo_documento TEXT,
  oggetto_software TEXT, fornitore_scelto TEXT, esito TEXT, note TEXT, fonte TEXT, importato_il TEXT,
  stato TEXT DEFAULT 'da_scaricare', ultimo_tentativo TEXT, errore TEXT);
CREATE TABLE IF NOT EXISTS file(
  sha256 TEXT PRIMARY KEY, percorso TEXT, mime TEXT, byte INTEGER, primo_url TEXT, scaricato_il TEXT);
CREATE TABLE IF NOT EXISTS url_file(
  url TEXT, sha256 TEXT, seme TEXT, scaricato_il TEXT, PRIMARY KEY(url, sha256));
CREATE TABLE IF NOT EXISTS accesso(
  url TEXT PRIMARY KEY, via TEXT, visto_il TEXT);
CREATE TABLE IF NOT EXISTS robots_vieta(
  url TEXT PRIMARY KEY, sito TEXT, visto_il TEXT);
CREATE TABLE IF NOT EXISTS documenti(
  sha256 TEXT PRIMARY KEY, url TEXT, seme TEXT, ente TEXT, tipo_ente TEXT, titolo TEXT,
  data_documento TEXT, tipo_documento TEXT, oggetto_software TEXT, fornitore_scelto TEXT, esito TEXT,
  pagine INTEGER, caratteri INTEGER, ocr INTEGER, punteggio INTEGER, classe TEXT,
  segnali TEXT, cig TEXT, fornitori_citati TEXT, riferimenti TEXT, estratto TEXT, analizzato_il TEXT,
  revisione TEXT, note TEXT);
"""

# segnali per riconoscere una valutazione comparativa (peso, nome, espressione)
SEGNALI = [
    (4, "valutazione comparativa", r"valutazion[ei]\s+comparativ[ae]"),
    (3, "art. 68 CAD", r"art(?:icolo|\.)?\s*68[^0-9]{0,60}(?:c\.?a\.?d\.?|82\s*/\s*2005|amministrazione digitale)"),
    (2, "analisi comparativa", r"analisi\s+comparativ[ae]"),
    (2, "riuso", r"\briuso\b"),
    (2, "software libero / open source", r"software\s+libero|open[\s-]?source|codice\s+sorgente\s+aperto"),
    (2, "catalogo Developers Italia", r"developers\.italia|catalogo\s+(?:del\s+)?(?:software|riuso)|catalogo\s+agid"),
    (1, "Linee guida AgID", r"linee\s+guida[^.]{0,80}(?:acquisizione|riuso)[^.]{0,40}software"),
    (1, "TCO / costo complessivo", r"\btco\b|costo\s+(?:complessivo|totale)"),
    (1, "comma 1-ter", r"1[\s-]*ter"),
    (1, "interoperabilità / formati aperti", r"interoperabilit|formati?\s+apert"),
    (1, "cloud", r"\bcloud\b|saas|iaas|paas"),
    (1, "catalogo europeo", r"interoperable\s+europe|joinup|catalogo\s+europeo|eu[\s-]oss"),
]
FORNITORI = {
    "Microsoft": r"\bmicrosoft\b|office\s*365|microsoft\s*365|\bazure\b|teams\b",
    "Google": r"\bgoogle\b|workspace|gmail",
    "Amazon": r"\bamazon\b|\baws\b",
    "Oracle": r"\boracle\b",
    "SAP": r"\bsap\b",
    "Zucchetti": r"zucchetti",
    "Maggioli": r"maggioli",
    "Dedagroup": r"dedagroup|deda\s+next",
    "Halley": r"\bhalley\b",
    "Insiel": r"\binsiel\b",
    "LibreOffice": r"libreoffice|libre\s*office",
    "Nextcloud": r"nextcloud",
}
CIG_RE = re.compile(r"\bCIG\b[\s:.n°]*([A-Z0-9]{10})\b", re.I)
DATA_RE = re.compile(r"\b(\d{1,2})[./-](\d{1,2})[./-](20\d{2})\b")


def ora():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def apri(dati):
    dati.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(dati / "valutazioni.sqlite")
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    return db


# ---------------------------------------------------------------- semi
def cmd_semi_importa(db, a):
    n = 0
    for f in a.file:
        with open(f, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                url = (r.get("url") or "").strip()
                if not url.startswith("http"):
                    continue
                cur = db.execute("""INSERT OR IGNORE INTO semi(url,ente,tipo_ente,titolo,data_documento,tipo_documento,
                    oggetto_software,fornitore_scelto,esito,note,fonte,importato_il) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                           (url, r.get("ente"), r.get("tipo_ente"), r.get("titolo"), r.get("data_documento"),
                            r.get("tipo_documento"), r.get("oggetto_software"), r.get("fornitore_scelto"),
                            r.get("esito"), r.get("note"), Path(f).name, ora()))
                n += cur.rowcount
    db.commit()
    print(f"semi nuovi: {n}; totale semi: {db.execute('select count(*) from semi').fetchone()[0]}")


# ---------------------------------------------------------------- scarica
class Cortese:
    """Una sessione HTTP con una pausa per sito; legge robots.txt per registrare i divieti."""

    def __init__(self, pausa):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = UA
        self.pausa, self.ultimo, self.robots = pausa, {}, {}

    def permesso(self, url):
        p = urllib.parse.urlsplit(url)
        base = f"{p.scheme}://{p.netloc}"
        if base not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                r = self.s.get(base + "/robots.txt", timeout=20)
                rp.parse(r.text.splitlines() if r.status_code == 200 else [])
            except requests.RequestException:
                rp.parse([])
            self.robots[base] = rp
        return self.robots[base].can_fetch(UA, url)

    def get(self, url):
        host = urllib.parse.urlsplit(url).netloc
        attesa = self.ultimo.get(host, 0) + self.pausa - time.time()
        if attesa > 0:
            time.sleep(attesa)
        self.ultimo[host] = time.time()
        r = self.s.get(url, timeout=TIMEOUT, stream=True, allow_redirects=True)
        corpo = b""
        for pezzo in r.iter_content(65536):
            corpo += pezzo
            if len(corpo) > MAX_BYTE:
                raise ValueError(f"file oltre {MAX_BYTE} byte")
        return r, corpo


def estensione(url, mime, corpo):
    if corpo[:4] == b"%PDF":
        return ".pdf"
    if corpo[:2] == b"PK":
        low = url.lower()
        return next((e for e in (".docx", ".odt", ".zip") if low.endswith(e)), ".zip")
    if corpo[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        return ".doc"
    if "html" in (mime or "") or corpo.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
        return ".html"
    e = os.path.splitext(urllib.parse.urlsplit(url).path)[1].lower()
    return e if e in EST_DOC else ".bin"


def archivia(db, dati, url, seme, r, corpo):
    h = hashlib.sha256(corpo).hexdigest()
    ext = estensione(r.url, r.headers.get("content-type", ""), corpo)
    rel = Path("archivio") / h[:2] / (h + ext)
    dest = dati / rel
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(corpo)
    db.execute("INSERT OR IGNORE INTO file VALUES(?,?,?,?,?,?)",
               (h, str(rel), r.headers.get("content-type", ""), len(corpo), url, ora()))
    db.execute("INSERT OR IGNORE INTO url_file VALUES(?,?,?,?)", (url, h, seme, ora()))
    return h, ext


def cmd_scarica(db, a):
    web = Cortese(a.pausa)
    righe = db.execute("SELECT url FROM semi WHERE stato IN ('da_scaricare','errore','robots_nega') ORDER BY importato_il LIMIT ?",
                       (a.limite,)).fetchall()
    for i, (url,) in enumerate(righe, 1):
        try:
            if not web.permesso(url):  # atto pubblico: si scarica e si registra il divieto (art. 9 d.lgs. 33/2013)
                db.execute("INSERT OR REPLACE INTO robots_vieta VALUES(?,?,?)", (url, urllib.parse.urlsplit(url).netloc, ora()))
            r, corpo = web.get(url)
            if r.status_code != 200:
                raise ValueError(f"HTTP {r.status_code}")
            h, ext = archivia(db, a.dati, url, url, r, corpo)
            figli = 0
            if ext == ".html":
                pag = BeautifulSoup(corpo, "html.parser")
                for link in pag.find_all("a", href=True):
                    dest = urllib.parse.urljoin(r.url, link["href"])
                    testo = (link.get_text(" ", strip=True) + " " + dest)
                    if urllib.parse.urlsplit(dest).path.lower().endswith(EST_DOC) and PAROLE_LINK.search(testo) \
                            and figli < a.max_figli:
                        try:
                            r2, c2 = web.get(dest)
                            if r2.status_code == 200:
                                archivia(db, a.dati, dest, url, r2, c2)
                                if not web.permesso(dest):
                                    db.execute("INSERT OR REPLACE INTO robots_vieta VALUES(?,?,?)",
                                               (dest, urllib.parse.urlsplit(dest).netloc, ora()))
                                figli += 1
                        except (requests.RequestException, ValueError) as e:
                            print("   figlio non scaricato:", dest, e)
            db.execute("UPDATE semi SET stato='scaricato', ultimo_tentativo=?, errore=NULL WHERE url=?", (ora(), url))
            print(f"[{i}/{len(righe)}] ok {ext} {len(corpo)//1024} kB{f' + {figli} allegati' if figli else ''}: {url}")
        except (requests.RequestException, ValueError) as e:
            db.execute("UPDATE semi SET stato='errore', ultimo_tentativo=?, errore=? WHERE url=?", (ora(), str(e)[:300], url))
            print(f"[{i}/{len(righe)}] errore {e}: {url}")
        db.commit()
    if not a.senza_rete:
        scarica_con_rete(db, a, [u for (u,) in righe])


class Risposta:  # quel che serve ad archivia() di una risposta di requests
    def __init__(self, url, mime):
        self.url, self.headers = url, {"content-type": mime}


def scarica_con_rete(db, a, urls):
    """Riprova i semi falliti con Chrome dal server e poi da casa (raccolta/rete/scarica.mjs)."""
    falliti = [u for u in urls if db.execute("SELECT 1 FROM semi WHERE url=? AND stato='errore'", (u,)).fetchone()]
    if not falliti:
        return
    cartella = REPO / "raccolta/rete"
    if not (cartella / "node_modules").exists():
        print("rete: manca node_modules → cd raccolta/rete && npm install")
        return
    tmp = a.dati / "tmp-rete"
    print(f"rete: riprovo {len(falliti)} semi con Chrome (server, poi casa)")
    out = subprocess.run(["node", "scarica.mjs", "--out", str(tmp), *falliti], cwd=cartella,
                         capture_output=True, text=True, timeout=600 + 120 * len(falliti)).stdout
    for riga in out.splitlines():
        x = json.loads(riga)
        if not x.get("ok"):
            print("   rete: non scaricato", x["url"], x.get("tentativi"))
            continue
        f = Path(x["file"]) if Path(x["file"]).is_absolute() else cartella / x["file"]
        corpo = f.read_bytes()
        f.unlink()
        archivia(db, a.dati, x["url"], x["url"], Risposta(x["url_finale"], x["mime"]), corpo)
        db.execute("INSERT OR REPLACE INTO accesso VALUES(?,?,?)", (x["url"], x["via"], ora()))
        db.execute("UPDATE semi SET stato='scaricato', ultimo_tentativo=?, errore=NULL WHERE url=?", (ora(), x["url"]))
        print(f"   rete: ok via {x['via']} {len(corpo)//1024} kB: {x['url']}")
    db.commit()


# ---------------------------------------------------------------- analizza
def testo_di(percorso, ocr):
    """Restituisce (testo, pagine, usato_ocr)."""
    ext = percorso.suffix.lower()
    if ext == ".pdf":
        pag = 0
        try:
            info = subprocess.run(["pdfinfo", str(percorso)], capture_output=True, text=True, timeout=60).stdout
            m = re.search(r"Pages:\s+(\d+)", info)
            pag = int(m.group(1)) if m else 0
        except subprocess.SubprocessError:
            pass
        t = subprocess.run(["pdftotext", "-layout", str(percorso), "-"], capture_output=True, text=True,
                           timeout=300).stdout
        if len(t.strip()) < 200 and ocr and pag and pag <= 40:
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run(["pdftoppm", "-r", "200", "-png", str(percorso), f"{tmp}/p"], timeout=900, check=False)
                parti = []
                for img in sorted(Path(tmp).glob("p*.png")):
                    parti.append(subprocess.run(["tesseract", str(img), "-", "-l", "ita"], capture_output=True,
                                                text=True, timeout=300).stdout)
                return "\n".join(parti), pag, 1
        return t, pag, 0
    if ext == ".html":
        pag = BeautifulSoup(percorso.read_bytes(), "html.parser")
        for x in pag(["script", "style", "nav", "header", "footer"]):
            x.decompose()
        return pag.get_text("\n", strip=True), 1, 0
    if ext in (".docx", ".odt") and not shutil.which("soffice"):  # senza LibreOffice: XML dentro lo zip
        import zipfile
        with zipfile.ZipFile(percorso) as z:
            xml = z.read("word/document.xml" if ext == ".docx" else "content.xml").decode("utf-8", "replace")
        xml = re.sub(r"</(w:p|text:p|text:h)>", "\n", xml)
        return BeautifulSoup(xml, "html.parser").get_text(), 0, 0
    if ext in (".docx", ".odt", ".doc", ".rtf"):
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run(["soffice", "--headless", "--convert-to", "txt:Text", "--outdir", tmp, str(percorso)],
                               capture_output=True, timeout=300)
            out = list(Path(tmp).glob("*.txt"))
            return (out[0].read_text(errors="replace") if out else ""), 0, 0
    return "", 0, 0


def valuta(testo):
    t = testo.lower()
    punti, trovati = 0, []
    for peso, nome, rx in SEGNALI:
        if re.search(rx, t, re.I):
            punti += peso
            trovati.append(nome)
    return punti, trovati


CONCRETI = [
    ("CIG", r"\bCIG\b[\s:.n°]*[A-Z0-9]{10}\b"),
    ("importi in euro", r"(?:€|euro)\s*[0-9][0-9.]*,\d{2}|[0-9][0-9.]*,\d{2}\s*(?:€|euro)"),
    ("atto numerato", r"(?:determin(?:a|e|azione)|deliberazione|decreto\s+(?:dirigenziale|direttoriale|rettorale|sindacale|del\s+direttore))[^\n]{0,40}\bn(?:\.|°|um)\s*\d+"),
    ("prodotto o fornitore", "|".join(FORNITORI.values())),
    ("soluzioni confrontate", r"(?:soluzione|opzione|alternativa)\s+(?:a|b|1|2)\b[\s\S]{0,3000}(?:soluzione|opzione|alternativa)\s+(?:b|c|2|3)\b|(?:alternativ[ae]|soluzioni)\s+(?:individuat|esaminat|valutat|considerat|analizzat)"),
]
NORMATIVO = (r"\A[\s\S]{0,1500}(?:codice dell.amministrazione digitale|linee guida su acquisizione e riuso)"
             r"[\s\S]{0,800}^\s*(?:articolo|art\.)\s*68\b|capo\s+vi\b[\s\S]{0,300}sviluppo,\s*acquisizione\s+e\s+riuso")


def concretezza(testo):
    return [n for n, rx in CONCRETI if re.search(rx, testo, re.I)]


def esito_probabile(t):
    t = t.lower()
    if re.search(r"(?:si\s+)?(?:sceglie|individua|opta|adotta)[^.]{0,80}(?:riuso)", t):
        return "riuso"
    if re.search(r"(?:si\s+)?(?:sceglie|individua|opta|adotta)[^.]{0,80}(?:software\s+libero|open\s*source)", t):
        return "open_source"
    if re.search(r"1[\s-]*ter|impossibilit[aà][^.]{0,80}(?:riuso|open\s*source|software\s+libero)", t):
        return "proprietario"
    return ""


def cmd_analizza(db, a):
    righe = db.execute("""SELECT f.sha256, f.percorso, uf.url, uf.seme FROM file f JOIN url_file uf USING(sha256)
        WHERE f.sha256 NOT IN (SELECT sha256 FROM documenti) OR ? GROUP BY f.sha256""", (1 if a.tutti else 0,)).fetchall()
    for r in righe:
        p = a.dati / r["percorso"]
        try:
            testo, pagine, ocr = testo_di(p, not a.senza_ocr)
        except (subprocess.SubprocessError, OSError) as e:
            print("testo non estratto:", p.name, e)
            testo, pagine, ocr = "", 0, 0
        if testo:  # testo completo accanto al file: lo legge l'analisi LLM (analisi_llm.py) senza rifare l'OCR
            p.with_suffix(".txt").write_text(testo, encoding="utf-8")
        punti, segnali = valuta(testo)
        prove = concretezza(testo)
        normativo = bool(re.search(NORMATIVO, testo, re.I | re.M))
        if normativo:
            classe = "testo_normativo"  # norma, linee guida o regolamento: non è una valutazione di un ente
        elif punti >= 7 and "valutazione comparativa" in segnali and len(prove) >= 2:
            classe = "valutazione_comparativa"
        elif punti >= 4:
            classe = "candidato"
        else:
            classe = "non_pertinente"
        segnali += [f"prova: {x}" for x in prove]
        if p.suffix == ".html" and classe != "valutazione_comparativa":
            classe = "pagina"  # pagina indice: conta solo per i link seguiti
        cig = sorted(set(m.upper() for m in CIG_RE.findall(testo)))
        forn = sorted(n for n, rx in FORNITORI.items() if re.search(rx, testo, re.I))
        date = sorted({f"{y}-{int(m):02d}-{int(d):02d}" for d, m, y in DATA_RE.findall(testo)
                       if 1 <= int(m) <= 12 and 1 <= int(d) <= 31})
        seme = db.execute("SELECT * FROM semi WHERE url=?", (r["seme"],)).fetchone()
        seme = dict(seme) if seme else {}
        estratto = re.sub(r"\s+", " ", testo)
        k = estratto.lower().find("valutazione comparativa")
        estratto = estratto[max(0, k - 200): k + 600] if k >= 0 else estratto[:600]
        db.execute("""INSERT OR REPLACE INTO documenti(sha256,url,seme,ente,tipo_ente,titolo,data_documento,tipo_documento,
            oggetto_software,fornitore_scelto,esito,pagine,caratteri,ocr,punteggio,classe,segnali,cig,fornitori_citati,
            riferimenti,estratto,analizzato_il) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                   (r["sha256"], r["url"], r["seme"], seme.get("ente"), seme.get("tipo_ente"), seme.get("titolo"),
                    seme.get("data_documento") or (date[-1] if date else ""), seme.get("tipo_documento"),
                    seme.get("oggetto_software"), seme.get("fornitore_scelto"),
                    seme.get("esito") or esito_probabile(testo), pagine, len(testo), ocr, punti, classe,
                    "; ".join(segnali), " ".join(cig[:20]), ", ".join(forn),
                    json.dumps({"date": date[-5:]}, ensure_ascii=False), estratto, ora()))
        print(f"{classe:24} {punti:2}  {r['url'][:100]}")
    db.commit()


# ---------------------------------------------------------------- esporta / stato
CAMPI = ["sha256", "url", "ente", "tipo_ente", "titolo", "data_documento", "tipo_documento", "oggetto_software",
         "fornitore_scelto", "esito", "pagine", "ocr", "punteggio", "classe", "segnali", "cig", "fornitori_citati",
         "robots_vieta",  # robots.txt del sito esclude il documento: segnale sull'art. 9 d.lgs. 33/2013
         "accesso"]       # via di scarico se non diretta: browser (WAF, TLS) o casa (IP dei datacenter bloccati)


def cmd_esporta(db, a):
    righe = [dict(r) for r in db.execute(
        f"SELECT {','.join(CAMPI[:-2])}, EXISTS(SELECT 1 FROM robots_vieta v WHERE v.url IN "
        "(documenti.url, documenti.seme)) AS robots_vieta, (SELECT via FROM accesso x WHERE x.url IN "
        "(documenti.url, documenti.seme)) AS accesso FROM documenti WHERE classe IN ('valutazione_comparativa','candidato') "
        "ORDER BY classe DESC, ente, data_documento")]
    # documenti segnalati (ricerca web, segnalazioni) ma non scaricati: robots.txt, accesso negato, errore
    for r in db.execute("""SELECT url, ente, tipo_ente, titolo, data_documento, tipo_documento, oggetto_software,
            fornitore_scelto, esito, stato FROM semi WHERE stato IN ('robots_nega','errore') ORDER BY ente"""):
        x = {k: None for k in CAMPI}
        x.update({k: r[k] for k in r.keys() if k in CAMPI})
        x["classe"] = "segnalato_non_scaricato"
        x["segnali"] = "robots.txt vieta il crawler" if r["stato"] == "robots_nega" else "accesso negato o errore"
        righe.append(x)
    out = REPO / "dati/export"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "documenti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPI)
        w.writeheader()
        w.writerows(righe)
    meta = {"aggiornato": ora(), "versione_crawler": VERSIONE, "licenza": "CC BY-SA 4.0",
            "conteggi": dict(db.execute("SELECT classe, count(*) FROM documenti GROUP BY classe").fetchall()),
            "semi": db.execute("SELECT count(*) FROM semi").fetchone()[0], "documenti": righe}
    (out / "documenti.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    (REPO / "docs/_data").mkdir(exist_ok=True)
    (REPO / "docs/_data/documenti.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"esportati {len(righe)} documenti in {out}")


def cmd_stato(db, a):
    for q, t in (("SELECT stato, count(*) FROM semi GROUP BY stato", "semi"),
                 ("SELECT classe, count(*) FROM documenti GROUP BY classe", "documenti"),
                 ("SELECT count(*), coalesce(sum(byte),0)/1048576 FROM file", "file (n, MB)")):
        print(t, [tuple(r) for r in db.execute(q).fetchall()])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dati", type=Path, default=Path(os.environ.get("VC_DATI", Path.home() / "dati")))
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("semi").add_subparsers(dest="sotto", required=True).add_parser("importa")
    s.add_argument("file", nargs="+")
    s = sub.add_parser("scarica")
    s.add_argument("--limite", type=int, default=1000)
    s.add_argument("--pausa", type=float, default=PAUSA)
    s.add_argument("--max-figli", type=int, default=10)
    s.add_argument("--senza-rete", action="store_true", help="niente seconda prova con Chrome e connessione di casa")
    s = sub.add_parser("analizza")
    s.add_argument("--tutti", action="store_true", help="rianalizza anche i file già analizzati")
    s.add_argument("--senza-ocr", action="store_true")
    sub.add_parser("esporta")
    sub.add_parser("stato")
    a = ap.parse_args()
    db = apri(a.dati)
    {"semi": cmd_semi_importa, "scarica": cmd_scarica, "analizza": cmd_analizza, "esporta": cmd_esporta,
     "stato": cmd_stato}[a.cmd](db, a)


if __name__ == "__main__":
    sys.exit(main())
