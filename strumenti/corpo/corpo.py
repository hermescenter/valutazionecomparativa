#!/usr/bin/env python3
"""Corpo degli atti di acquisto di software (#53): CIG -> atto -> testo -> segnali -> categoria -> esportazione.

Ogni fase è idempotente e riprendibile; lo stato sta in $VC_DATI/corpo/corpo.sqlite (predefinito
~valutazionecomparativa/dati/corpo). Documentazione: strumenti/corpo/LEGGIMI.md.

  campione            universo dei CIG di software e ordine del campione stratificato (seme fisso)
  riusa               testi degli atti già scaricati dall'Osservatorio sulla spesa ICT (Spesa ICT)
  atti [--obiettivo N] [--limite N] [--lotto N]
                      cerca e scarica gli atti dal link della pubblicità legale (PVL) di ANAC, lotto per lotto,
                      finché N CIG hanno un atto che cita il CIG (predefinito 500)
  testo               estrae il testo dei file ancora senza testo (pdftotext, p7m, OCR se serve)
  segnali             segnali per documento (art. 68 CAD, valutazione comparativa, riuso, comma 1-ter, open source)
  base-dati           CIG dei documenti già nella base dati del progetto (valutazioni.sqlite)
  esporta             dati/export/corpo.csv e il file di semi dati/semi/corpo-<data>.csv
  consegna --semi F   passa alla base dati del progetto i file degli atti del file dei semi (per arricchisci.sh)
  ripassa [--esiti E] toglie i tentativi con quegli esiti (si rifanno al prossimo giro di «atti»)
  stato               conteggi

Gira come utente valutazionecomparativa (strumenti/corpo/esegui.sh). Fonti lette e mai corrette (AGENTS.md § 5).
"""
import argparse
import collections
import csv
import datetime as dt
import gzip
import hashlib
import html
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit, quote

import requests
import yaml

VERSIONE = "0.1"
QUI = Path(__file__).resolve().parent
REPO = QUI.parents[1]
UA = "ValutazioneComparativaBot/0.2 (+https://valutazionecomparativa.it/crawler.html)"
OSS = Path("/home/mxmap.it/analisi-spesa-ict")
ICT = OSS / "lavoro/imbuto/ict.csv"
CIG_LINK = OSS / "lavoro/pvl/cig_link.csv"
ATTI_OSS = [OSS / "dati/atti/atti-server.jsonl", OSS / "dati/atti/atti.jsonl"]
TESTI_OSS = OSS / "dati/atti/testi"
IPA = OSS / ("archivio/mirror/indicepa.gov.it/ipa-dati/dataset/502ff370-1b2c-4310-94c7-f39ceb7500e3/resource/"
             "3ed63523-ff9c-41f6-a6fe-980f3d9e501f/download/amministrazioni.txt")
CAMPAGNA = REPO / "lavoro/campagna-aco/2026-12-11"
SEME = "corpo-2026-12-14"          # seme del campione: cambia l'ordine solo se lo si cambia qui
PRIMO_LOTTO, LOTTO = 1500, 1000
PAUSA = float(os.environ.get("PAUSA_HOST", "5"))
HOST_PARALLELI = min(8, int(os.environ.get("HOST_PARALLELI", "8")))
GUARDIA_GB = float(os.environ.get("GUARDIA_GB", "12"))
MAX_BYTE = 40_000_000
MAX_RICHIESTE = 25     # richieste di documenti e dettagli per CIG
csv.field_size_limit(10 ** 9)

SCHEMA = """
CREATE TABLE IF NOT EXISTS cig(
  cig TEXT PRIMARY KEY, fonte TEXT, codice_ipa TEXT, cf TEXT, ente TEXT, tipo_ente TEXT, regione TEXT, anno TEXT,
  importo REAL, classe TEXT, cpv TEXT, servizio TEXT, oggetto TEXT, fornitore TEXT, link TEXT, qualita_link TEXT,
  strato TEXT, ordine INTEGER, lotto INTEGER, motivo TEXT, categoria TEXT);
CREATE TABLE IF NOT EXISTS tentativo(
  cig TEXT PRIMARY KEY, esito TEXT, famiglia TEXT, pagine INTEGER, documenti INTEGER, robots_vieta INTEGER,
  errore TEXT, secondi REAL, quando TEXT);
CREATE TABLE IF NOT EXISTS documento(
  sha256 TEXT PRIMARY KEY, url TEXT, mime TEXT, byte INTEGER, percorso TEXT, testo TEXT, caratteri INTEGER,
  strumento TEXT, ocr INTEGER, quando TEXT);
CREATE TABLE IF NOT EXISTS cig_doc(
  cig TEXT, sha256 TEXT, url TEXT, via TEXT, cig_nel_testo INTEGER, PRIMARY KEY(cig, sha256));
CREATE TABLE IF NOT EXISTS segnali(
  sha256 TEXT PRIMARY KEY, versione TEXT, tipo_atto TEXT, art68 INTEGER, valutazione_comparativa INTEGER,
  riuso_catalogo INTEGER, comma_1ter INTEGER, open_source INTEGER, cig_citati TEXT, estratti TEXT);
"""


def ora():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def apri(dati):
    (dati / "corpo").mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(dati / "corpo/corpo.sqlite", timeout=120, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    return db


def h8(s):
    return hashlib.sha256((SEME + s).encode()).hexdigest()


# ------------------------------------------------------------------ campione
REGIONI = {  # IndicePA Regione -> macroarea ISTAT
    "Piemonte": "Nord-Ovest", "Valle d'Aosta": "Nord-Ovest", "Lombardia": "Nord-Ovest", "Liguria": "Nord-Ovest",
    "Trentino-Alto Adige": "Nord-Est", "Veneto": "Nord-Est", "Friuli-Venezia Giulia": "Nord-Est", "Emilia-Romagna": "Nord-Est",
    "Toscana": "Centro", "Umbria": "Centro", "Marche": "Centro", "Lazio": "Centro",
    "Abruzzo": "Sud", "Molise": "Sud", "Campania": "Sud", "Puglia": "Sud", "Basilicata": "Sud", "Calabria": "Sud",
    "Sicilia": "Isole", "Sardegna": "Isole"}
ESCLUSI = ("acquistinretepa.it", "anticorruzione.it")
HOME = re.compile(r"^/?(index\.(php|html?|jsp|aspx?)|home|it|portale|web)?/?$", re.I)


def macro(reg):
    for k, v in REGIONI.items():
        if reg and reg.lower().replace("-", " ")[:6] == k.lower().replace("-", " ")[:6]:
            return v
    return "ignota"


def fascia(imp):
    return "<5k" if imp < 5000 else "5-40k" if imp < 40000 else "40-140k" if imp < 140000 else ">=140k"


def qualita(link):
    if not link or not re.match(r"https?://|www\.", link, re.I):
        return "assente"
    u = link if "://" in link else "http://" + link
    p = urlsplit(u)
    if any(p.netloc.lower().endswith(d) for d in ESCLUSI):
        return "escluso"
    if HOME.match(p.path) and not p.query:
        return "home"
    return "specifico"


def atti_oss():
    """{cig: [record spesaict.atto/1 con testo]} degli atti dell'Osservatorio (esito ok e file di testo presente)."""
    out = collections.defaultdict(list)
    for f in ATTI_OSS:
        if not f.exists():
            continue
        for l in open(f, encoding="utf-8"):
            try:
                x = json.loads(l)
            except ValueError:
                continue
            if x.get("esito_recupero") != "ok":
                continue
            for k in ((x.get("estrazione") or {}).get("testo_sha256"), x.get("sha256")):
                if k and (TESTI_OSS / f"{k}.txt").exists():
                    x["_testo"] = TESTI_OSS / f"{k}.txt"
                    out[x["cig"]].append(x)
                    break
    return out


def cig_base_dati(dati):
    p = dati / "valutazioni.sqlite"
    out = collections.defaultdict(set)
    if not p.exists():
        return out
    b = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
    rx = re.compile(r"\b(?:CIG|C\.I\.G\.?)\b[\s:.n°\-]*([A-Z0-9]{10})\b", re.I)
    for sha, perc, cig in b.execute("SELECT d.sha256, f.percorso, d.cig FROM documenti d JOIN file f USING(sha256)"):
        t = dati / perc
        tx = t.with_suffix(".txt")
        testo = tx.read_text(errors="replace") if tx.exists() else ""
        cc = {m.upper() for m in rx.findall(testo)} | ({cig.upper()} if cig else set())
        for c in cc:
            if re.search(r"\d", c) and re.search(r"[A-Z]", c):
                out[c].add(sha)
    return out


def cmd_campione(db, a):
    sys.path.insert(0, str(REPO / "strumenti/campagna_aco"))
    import seleziona_cig as S  # classe() della regola della campagna, riusata
    regola = yaml.safe_load((REPO / "strumenti/campagna_aco/regola.yaml").read_text(encoding="utf-8"))
    ipa_cod, ipa_cf = {}, {}
    for r in csv.DictReader(open(IPA, encoding="utf-8-sig"), delimiter="\t"):
        v = {"regione": r["Regione"], "tipologia": r["tipologia_istat"], "ente": r["des_amm"], "codice_ipa": r["cod_amm"]}
        ipa_cod[r["cod_amm"]] = v
        if r.get("cf"):
            ipa_cf.setdefault(r["cf"].strip(), v)
    richieste = {r["codice_ipa"]: r for r in csv.DictReader(gzip.open(CAMPAGNA / "richieste.csv.gz", "rt", encoding="utf-8"))}
    sel = {r["cig"]: r for r in csv.DictReader(gzip.open(CAMPAGNA / "righe-aco.csv.gz", "rt", encoding="utf-8"))}
    oss = atti_oss()
    bd = cig_base_dati(a.dati)
    print(f"selezione {len(sel)}, CIG con atti di Spesa ICT {len(oss)}, CIG nella base dati {len(bd)}", flush=True)
    voglio = set(sel) | set(oss) | set(bd)
    ict = {}
    for r in csv.DictReader(open(ICT, encoding="utf-8")):
        if r["cig"] in voglio:
            ict[r["cig"]] = r
    link = {}
    for r in csv.DictReader(open(CIG_LINK, encoding="utf-8")):
        if r["cig"] in voglio:
            link[r["cig"]] = r
    righe = []
    for c in voglio:
        i, s, l = ict.get(c), sel.get(c), link.get(c, {})
        if s:
            fonte, k = "selezione", s["classe"]
        else:
            k = S.classe(regola, i) if i else None
            if not k:
                continue  # non è un acquisto di software secondo la regola della campagna
            fonte = "spesa-ict" if c in oss else "base-dati"
        if fonte == "base-dati" and c in oss:
            fonte = "spesa-ict"
        rq = richieste.get(s["codice_ipa"]) if s else None
        cf = (rq or {}).get("cf") or l.get("cf_ente", "")
        ip = ipa_cod.get(s["codice_ipa"]) if s else ipa_cf.get(cf)
        oggetto = (s or {}).get("oggetto_gara") or ((i or {}).get("testo") or "").split(" | ")[0][:200]
        imp = float((s or {}).get("importo") or (i or {}).get("importo") or 0)
        righe.append({
            "cig": c, "fonte": fonte, "codice_ipa": (s or {}).get("codice_ipa") or (ip or {}).get("codice_ipa", ""), "cf": cf,
            "ente": (rq or {}).get("ente") or (ip or {}).get("ente") or (i or {}).get("stazione_appaltante", ""),
            "tipo_ente": (rq or {}).get("categoria") or ((ip or {}).get("tipologia") or ""),
            "regione": (ip or {}).get("regione", ""), "anno": (s or {}).get("anno_gara") or (i or {}).get("anno", ""),
            "importo": imp, "classe": k, "cpv": (i or {}).get("cod_cpv", ""), "servizio": (i or {}).get("servizio", ""),
            "oggetto": oggetto, "fornitore": ((i or {}).get("aggiudicatari") or "").strip(),
            "link": l.get("link", ""), "qualita_link": qualita(l.get("link", ""))})
    # ordine del campione: stratificazione proporzionale sistematica (classe x tipo di ente x macroarea x fascia di
    # importo); dentro lo strato ordine pseudo-casuale col seme; i link specifici prima dei link alla home
    strati = collections.defaultdict(list)
    for r in righe:
        r["strato"] = "|".join([r["classe"], r["tipo_ente"] or "ignoto", macro(r["regione"]), fascia(r["importo"])])
        if r["qualita_link"] in ("specifico", "home"):
            strati[r["strato"]].append(r)
    chiavi = []
    for st, rr in strati.items():
        rr.sort(key=lambda r: (r["qualita_link"] != "specifico", h8(r["cig"])))
        for i, r in enumerate(rr):
            chiavi.append(((i + 0.5) / len(rr), h8(r["cig"]), r))
    chiavi.sort(key=lambda x: (x[2]["qualita_link"] != "specifico", x[0], x[1]))
    for n, (_, _, r) in enumerate(chiavi):
        r["ordine"] = n + 1
        r["lotto"] = 1 if n < PRIMO_LOTTO else 2 + (n - PRIMO_LOTTO) // LOTTO
        r["motivo"] = (f"campione stratificato (strato {r['strato']}, posizione {n + 1}, link "
                       f"{r['qualita_link']}, seme {SEME})")
    for r in righe:
        if r["fonte"] != "selezione":
            r["lotto"] = 0
            r["motivo"] = ("atto già scaricato dall'Osservatorio sulla spesa ICT" if r["fonte"] == "spesa-ict"
                           else "CIG citato in un documento della base dati del progetto")
        r.setdefault("ordine", None)
        r.setdefault("lotto", None)
        r.setdefault("motivo", f"fuori campione: link {r['qualita_link']}")
    cols = ["cig", "fonte", "codice_ipa", "cf", "ente", "tipo_ente", "regione", "anno", "importo", "classe", "cpv",
            "servizio", "oggetto", "fornitore", "link", "qualita_link", "strato", "ordine", "lotto", "motivo"]
    with db:
        for r in righe:
            db.execute(f"INSERT INTO cig({','.join(cols)}) VALUES({','.join('?' * len(cols))}) ON CONFLICT(cig) DO UPDATE SET "
                       + ",".join(f"{c}=excluded.{c}" for c in cols[1:]), [r.get(c) for c in cols])
    q = collections.Counter((r["fonte"], r["qualita_link"]) for r in righe)
    print("campione:", len(righe), "CIG;", dict(q), flush=True)


# ------------------------------------------------------------------ testo
def estrai(dati_bin, nome, ocr=True):
    """-> (testo, strumento, ocr_usato). PDF, p7m (busta CAdES tolta), DOCX/ODT, HTML."""
    if dati_bin[:4] != b"%PDF" and (nome.lower().endswith(".p7m") or dati_bin[:1] in (b"0", b"M")):
        with tempfile.TemporaryDirectory(dir=TMP) as t:
            i, o = Path(t) / "x.p7m", Path(t) / "x.out"
            i.write_bytes(dati_bin)
            for forma in ("DER", "PEM", "SMIME"):
                subprocess.run(["openssl", "smime", "-verify", "-noverify", "-inform", forma, "-in", str(i), "-out", str(o)],
                               capture_output=True, timeout=120)
                if o.exists() and o.stat().st_size > 100:
                    dati_bin = o.read_bytes()
                    break
            if dati_bin[:4] != b"%PDF" and len(dati_bin) < 4096 * 1024 and re.match(rb"^[A-Za-z0-9+/=\s]+$", dati_bin[:2000]):
                import base64
                try:
                    i.write_bytes(base64.b64decode(dati_bin))
                    subprocess.run(["openssl", "smime", "-verify", "-noverify", "-inform", "DER", "-in", str(i), "-out", str(o)],
                                   capture_output=True, timeout=120)
                    if o.exists() and o.stat().st_size > 100:
                        dati_bin = o.read_bytes()
                except Exception:
                    pass
            nome = re.sub(r"\.p7m$", "", nome, flags=re.I)
    if dati_bin[:4] == b"%PDF":
        with tempfile.TemporaryDirectory(dir=TMP) as t:
            p = Path(t) / "x.pdf"
            p.write_bytes(dati_bin)
            try:
                tx = subprocess.run(["pdftotext", "-layout", "-l", "60", str(p), "-"], capture_output=True, timeout=300).stdout.decode("utf-8", "replace")
            except subprocess.SubprocessError:
                tx = ""
            if len(tx.strip()) >= 200 or not ocr:
                return tx, "pdftotext", 0
            info = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True, timeout=60).stdout
            m = re.search(r"Pages:\s+(\d+)", info)
            pag = int(m.group(1)) if m else 0
            if not pag or pag > 8:  # OCR solo se costa poco
                return tx, "pdftotext", 0
            subprocess.run(["pdftoppm", "-r", "200", "-png", str(p), f"{t}/p"], timeout=600, capture_output=True)
            parti = [subprocess.run(["tesseract", str(img), "-", "-l", "ita"], capture_output=True, timeout=300).stdout.decode("utf-8", "replace")
                     for img in sorted(Path(t).glob("p*.png"))]
            return "\n".join(parti), "tesseract", 1
    if dati_bin[:2] == b"PK":
        import zipfile, io
        try:
            z = zipfile.ZipFile(io.BytesIO(dati_bin))
            for n in ("word/document.xml", "content.xml"):
                if n in z.namelist():
                    xml = z.read(n).decode("utf-8", "replace")
                    xml = re.sub(r"</(w:p|text:p|text:h)>", "\n", xml)
                    return html.unescape(re.sub(r"<[^>]+>", "", xml)), "xml", 0
        except Exception:
            pass
        return "", "zip", 0
    if b"<html" in dati_bin[:3000].lower() or b"<!doctype" in dati_bin[:200].lower():
        return pulisci_html(dati_bin.decode("utf-8", "replace")), "html", 0
    return "", "sconosciuto", 0


def pulisci_html(s):
    s = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", s)
    return re.sub(r"[ \t\r\f\v]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))


def cig_in(cig, testo):
    if not testo:
        return False
    return cig in testo.upper() or cig in re.sub(r"\s+", "", testo.upper())


# ------------------------------------------------------------------ rete
ULTIMO, LOCK_H, LOCK_DB = {}, threading.Lock(), threading.Lock()
ROBOTS = {}


def attendi(u):
    h = urlsplit(u).netloc.lower().removeprefix("www.")
    with LOCK_H:
        t0 = max(time.time(), ULTIMO.get(h, 0) + PAUSA)
        ULTIMO[h] = t0
    d = t0 - time.time()
    if d > 0:
        time.sleep(d)


SEGNI_BLOCCO = re.compile(r"captcha|hcaptcha|turnstile|just a moment\.\.\.|checking your browser|cf-chl|radware|incapsula|_Incapsula_", re.I)


def blocco(r):
    if r.status_code in (401, 403, 429):
        return f"HTTP {r.status_code}"
    ct = r.headers.get("content-type", "")
    if "html" in ct:
        t = r.text[:30000]
        if SEGNI_BLOCCO.search(t) and len(pulisci_html(t)) < 3000:
            return "anti-bot"
        if re.search(r"/login|login\.(php|html|aspx)|/sso/|/auth/", r.url, re.I) and len(pulisci_html(t)) < 2500:
            return "login"
    return ""


def robots_vieta(s, u):
    """D-26: gli atti pubblicati per obbligo si scaricano anche se robots.txt li esclude; il divieto si registra."""
    import urllib.robotparser
    p = urlsplit(u)
    k = f"{p.scheme}://{p.netloc}"
    if k not in ROBOTS:
        rp = urllib.robotparser.RobotFileParser()
        try:
            attendi(k)
            r = s.get(k + "/robots.txt", timeout=20)
            rp.parse(r.text.splitlines() if r.status_code == 200 and "html" not in r.headers.get("content-type", "") else [])
        except Exception:
            rp.parse([])
        ROBOTS[k] = rp
    try:
        return not ROBOTS[k].can_fetch("ValutazioneComparativaBot", u)
    except Exception:
        return False


class AdattatoreTLS(requests.adapters.HTTPAdapter):
    """Per i siti con TLS vecchio (chiavi DH corte, catene incomplete): come farebbe un browser permissivo."""
    def init_poolmanager(self, *a, **k):
        import ssl
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        ctx.set_ciphers("DEFAULT@SECLEVEL=0")
        try:
            ctx.options |= 0x4  # OP_LEGACY_SERVER_CONNECT
        except Exception:
            pass
        k["ssl_context"] = ctx
        return super().init_poolmanager(*a, **k)


def prendi(s, u, stream=False):
    attendi(u)
    try:
        r = s.get(u, timeout=60, allow_redirects=True, stream=True)
    except requests.exceptions.SSLError:
        p = urlsplit(u)
        s.mount(f"https://{p.netloc}", AdattatoreTLS())
        attendi(u)
        r = s.get(u, timeout=60, allow_redirects=True, stream=True, verify=False)
    except requests.exceptions.ConnectionError:
        if not u.lower().startswith("http://"):
            raise
        u = "https://" + u[7:]
        attendi(u)
        r = s.get(u, timeout=60, allow_redirects=True, stream=True)
    lim = MAX_BYTE if stream else 8_000_000
    corpo = b""
    for b in r.iter_content(1 << 16):
        corpo += b
        if len(corpo) > lim:
            r.close()
            raise ValueError("file troppo grande")
    r._content = corpo
    return r


RX_DOC = re.compile(r"\.(pdf|p7m|docx?|odt)(\?|$|#)|download|scarica|allegat|getfile|attachment|documento\.|viewdoc|/files?/|blob|downloaddocumento", re.I)
RX_NO = re.compile(r"stampa-|/stampa|\.(css|js|png|jpe?g|gif|svg|ico|woff2?|ttf|xml|rss|xlsx?|csv|zip|mp4)(\?|$)|login|logout|privacy|cookie|mailto:|javascript:|whatsapp|facebook|twitter|linkedin|instagram|youtube|telegram", re.I)
RX_DETTAGLIO = re.compile(r"determin|delibera|decret|provvediment|dettaglio|atto|documento|affidament|aggiudicaz|esito|procedur|bando|gara|mc_p_dettaglio|scheda|view", re.I)
RX_SOTTO = re.compile(r"band|gar[ae]|contratt|esit|affidament|procedur|determin|provvediment|20(2[3-6])", re.I)
RX_HREF = re.compile(r"""\bhref\s*=\s*["']([^"'#>]+)["'][^>]*>(.{0,2500}?)</a""", re.I | re.S)
RX_DATAHREF = re.compile(r"""\bdata-href\s*=\s*["']([^"'#>]+)["']()""", re.I)


def posizioni(cig, t):
    """Occorrenze del CIG in una pagina HTML, senza l'eco della ricerca (value="CIG", ?cig=CIG)."""
    return [m.start() for m in re.finditer(re.escape(cig), t, re.I)
            if not re.search(r"value\s*=\s*[\"']?$|[?&](cig|q|s|search|keys)=$", t[max(0, m.start() - 30):m.start()], re.I)]


def citato(cig, r):
    return r is not None and bool(posizioni(cig, r.text))


def link_vicino(r, cig, finestra=4000):
    """Link della pagina vicini alle occorrenze del CIG (righe della stessa tabella o scheda); tutti se la pagina è piccola."""
    t = r.text
    pos = posizioni(cig, t)
    out = []
    trovati = list(RX_HREF.finditer(t)) + list(RX_DATAHREF.finditer(t))
    for m in sorted(trovati, key=lambda m: m.start()):
        if len(t) > 60000 and pos and not any(abs(m.start() - p) < finestra for p in pos):
            continue
        href = html.unescape(m.group(1)).strip()
        if RX_NO.search(href):
            continue
        u = urljoin(r.url, href).split(";jsessionid")[0]
        if not u.startswith("http"):
            continue
        testo = pulisci_html(m.group(2) or "").strip()
        out.append((u, testo, min((abs(m.start() - p) for p in pos), default=10 ** 9)))
    out.sort(key=lambda x: x[2])
    return list(dict.fromkeys((u, tx) for u, tx, _ in out))


def stesso_sito(a, b):
    return ".".join(urlsplit(a).netloc.lower().split(".")[-2:]) == ".".join(urlsplit(b).netloc.lower().split(".")[-2:])


class Crawler:
    def __init__(self, db, dati):
        self.db, self.dati = db, dati

    def scarica_doc(self, s, cig, u, via, rec):
        if u in rec["visti"] or len(rec["visti"]) >= MAX_RICHIESTE:
            return
        rec["visti"].add(u)
        try:
            d = prendi(s, u, stream=True)
        except Exception as e:
            rec["errori"].append(f"{u[:80]}: {str(e)[:80]}")
            return
        if d.status_code != 200 or len(d.content) < 300:
            return
        ct = d.headers.get("content-type", "").lower()
        nome = urlsplit(d.url).path + " " + d.headers.get("content-disposition", "")
        b = d.content
        if "html" in ct and b[:4] != b"%PDF":
            return d  # una pagina di dettaglio: la guarda chi chiama
        sha = hashlib.sha256(b).hexdigest()
        with LOCK_DB:
            gia = self.db.execute("SELECT testo, caratteri FROM documento WHERE sha256=?", (sha,)).fetchone()
        if gia:
            testo = Path(gia["testo"]).read_text(errors="replace") if gia["testo"] else ""
        else:
            ext = ".p7m" if re.search(r"\.p7m", nome, re.I) else ".pdf" if b[:4] == b"%PDF" else ".bin"
            testo, strum, ocr = estrai(b, "x" + ext)
            tdir = self.dati / "corpo/testi" / sha[:2]
            tdir.mkdir(parents=True, exist_ok=True)
            tp = tdir / f"{sha}.txt"
            tp.write_text(testo, encoding="utf-8")
            perc = ""
            # l'originale si tiene solo se è l'atto del CIG (disco del server: 27 GB liberi il 14/12/2026)
            if cig_in(cig, testo) or re.search(r"art(icolo|\.)?\s*68|valutazion[ei]\s+comparativ", testo, re.I):
                fdir = self.dati / "corpo/file" / sha[:2]
                fdir.mkdir(parents=True, exist_ok=True)
                fp = fdir / f"{sha}{ext}"
                fp.write_bytes(b)
                perc = str(fp)
            with LOCK_DB, self.db:
                self.db.execute("INSERT OR IGNORE INTO documento VALUES(?,?,?,?,?,?,?,?,?,?)",
                                (sha, d.url, ct[:80], len(b), perc, str(tp), len(testo), strum, ocr, ora()))
        conf = 1 if cig_in(cig, testo) else 0
        with LOCK_DB, self.db:
            self.db.execute("INSERT OR REPLACE INTO cig_doc VALUES(?,?,?,?,?)", (cig, sha, d.url, via, conf))
        rec["documenti"] += 1
        rec["confermati"] += conf

    def postback(self, s, r, target, arg):
        """ASP.NET: il «dettaglio» è un __doPostBack; si rimanda il modulo pubblico con __EVENTTARGET (niente login)."""
        m = re.search(r"<form\b([^>]*)>(.*?)</form>", r.text, re.I | re.S)
        if not m or re.search(r"type\s*=\s*[\"']?password", m.group(2), re.I):
            return None
        az = re.search(r"action\s*=\s*[\"']([^\"']*)", m.group(1), re.I)
        az = urljoin(r.url, html.unescape(az.group(1)) if az and az.group(1) else r.url)
        dati_f = {}
        for ia in re.findall(r"<input\b([^>]*)>", m.group(2), re.I):
            if re.search(r"type\s*=\s*[\"']?hidden", ia, re.I):
                n = re.search(r"name\s*=\s*[\"']([^\"']+)", ia, re.I)
                v = re.search(r"value\s*=\s*[\"']([^\"']*)", ia, re.I)
                if n:
                    dati_f[n.group(1)] = html.unescape(v.group(1)) if v else ""
        dati_f["__EVENTTARGET"], dati_f["__EVENTARGUMENT"] = target, arg
        try:
            attendi(az)
            p = s.post(az, data=dati_f, timeout=60)
        except Exception:
            return None
        return p if p.status_code == 200 else None

    def documenti_da(self, s, cig, r, rec, profondita=1):
        """Da una pagina che cita il CIG: documenti vicini al CIG e, un livello sotto, pagine di dettaglio dell'atto."""
        n_doc, n_det = 0, 0
        if profondita > 0 and "__VIEWSTATE" in r.text:
            pos = [m.start() for m in re.finditer(re.escape(cig), r.text)]
            for m in re.finditer(r"__doPostBack\(&#39;([^&]+)&#39;,&#39;([^&]*)&#39;\)|__doPostBack\('([^']+)','([^']*)'\)", r.text):
                t, ar = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
                if n_det >= 2 or not re.search(r"dett|visual|apri|scheda|view", t, re.I) or not any(abs(m.start() - q) < 4000 for q in pos):
                    continue
                if ("pb:" + t) in rec["visti"] or len(rec["visti"]) >= MAX_RICHIESTE:
                    continue
                rec["visti"].add("pb:" + t)
                n_det += 1
                p = self.postback(s, r, t, ar)
                if p is not None and "html" in p.headers.get("content-type", ""):
                    rec["pagine"] += 1
                    self.documenti_da(s, cig, p, rec, profondita - 1)
        for u, tx in link_vicino(r, cig):
            if rec["confermati"] >= 3 or n_doc >= 8 or len(rec["visti"]) >= MAX_RICHIESTE:
                break
            if not stesso_sito(u, r.url) and not RX_DOC.search(u):
                continue
            if RX_DOC.search(u) or re.search(r"\.pdf|\.p7m|scarica|download|allegat", tx, re.I):
                n_doc += 1
                p = self.scarica_doc(s, cig, u, "pvl-pagina", rec)
                if p is not None and profondita > 0 and n_det < 4 and cig_in(cig, pulisci_html(p.text)):
                    n_det += 1
                    rec["pagine"] += 1
                    self.documenti_da(s, cig, p, rec, profondita - 1)
            elif profondita > 0 and n_det < 4 and stesso_sito(u, r.url) and RX_DETTAGLIO.search(u + " " + tx) \
                    and u not in rec["visti"] and u.rstrip("/") != r.url.rstrip("/"):
                n_det += 1
                rec["visti"].add(u)
                try:
                    p = prendi(s, u)
                except Exception:
                    continue
                rec["pagine"] += 1
                if p.status_code == 200 and "html" in p.headers.get("content-type", ""):
                    self.documenti_da(s, cig, p, rec, profondita - 1)
                elif p.status_code == 200 and len(p.content) > 300:
                    rec["visti"].discard(u)
                    self.scarica_doc(s, cig, u, "pvl-pagina", rec)

    def ricerca_cig(self, s, cig, r):
        """Modulo pubblico di ricerca con un campo «CIG» (GET o POST, es. ASP.NET di dgegovpa): una richiesta."""
        for fa, corpo in re.findall(r"<form\b([^>]*)>(.*?)</form>", r.text, re.I | re.S):
            ins = re.findall(r"<input\b([^>]*)>", corpo, re.I)
            att = lambda ia, n: (re.search(rf"\b{n}\s*=\s*[\"']([^\"']*)", ia, re.I) or [None, ""])[1]  # noqa: E731
            campo = next((att(ia, "name") for ia in ins if (att(ia, "type") or "text").lower() in ("text", "search")
                          and re.search(r"cig", att(ia, "name") + " " + att(ia, "id"), re.I) and att(ia, "name")), None)
            if not campo:
                continue
            m = re.search(r"action\s*=\s*[\"']([^\"']*)", fa, re.I)
            az = urljoin(r.url, html.unescape(m.group(1)) if m and m.group(1) else r.url)
            if re.search(r"login", az, re.I) or re.search(r"type\s*=\s*[\"']?password", corpo, re.I) or not stesso_sito(az, r.url):
                continue
            dati_f = {att(ia, "name"): html.unescape(att(ia, "value")) for ia in ins
                      if att(ia, "type").lower() == "hidden" and att(ia, "name")}
            dati_f[campo] = cig
            bott = next((ia for ia in ins if att(ia, "type").lower() == "submit" and re.search(r"cerca|filtra|ricerca|search|trova", att(ia, "value") + att(ia, "name"), re.I)), None)
            if bott and att(bott, "name"):
                dati_f[att(bott, "name")] = html.unescape(att(bott, "value"))
            try:
                attendi(az)
                if re.search(r"method\s*=\s*[\"']?post", fa, re.I):
                    p = s.post(az, data=dati_f, timeout=60)
                else:
                    p = s.get(az, params=dati_f, timeout=60)
            except Exception:
                return None
            return p if p.status_code == 200 and citato(cig, p) else None
        return None

    def ricerca_interna(self, s, cig, r):
        """Modulo GET con un solo campo di testo (ISWEB, Halley, WordPress…): si cerca il CIG, una richiesta."""
        p = self.ricerca_cig(s, cig, r)
        if p is not None:
            return p
        for fa, corpo in re.findall(r"<form\b([^>]*)>(.*?)</form>", r.text, re.I | re.S):
            if re.search(r"method\s*=\s*[\"']?post", fa, re.I):
                continue
            testo, nascosti = [], []
            for ia in re.findall(r"<input\b([^>]*)>", corpo, re.I):
                t = (re.search(r"type\s*=\s*[\"']?(\w+)", ia, re.I) or [None, "text"])[1].lower()
                n = re.search(r"name\s*=\s*[\"']([^\"']+)", ia, re.I)
                v = re.search(r"value\s*=\s*[\"']([^\"']*)", ia, re.I)
                if not n:
                    continue
                if t in ("text", "search"):
                    testo.append(n.group(1))
                elif t == "hidden":
                    nascosti.append((n.group(1), v.group(1) if v else ""))
            if len(testo) != 1:
                continue
            m = re.search(r"action\s*=\s*[\"']([^\"']*)", fa, re.I)
            az = urljoin(r.url, html.unescape(m.group(1)) if m else r.url)
            if "login" in az.lower() or not stesso_sito(az, r.url):
                continue
            q = "&".join(f"{quote(n)}={quote(v)}" for n, v in nascosti if n.lower() not in ("csrf", "_token"))
            u = az.split("#")[0] + ("&" if "?" in az else "?") + (q + "&" if q else "") + f"{quote(testo[0])}={cig}"
            try:
                p = prendi(s, u)
            except Exception:
                return None
            return p if p.status_code == 200 and citato(cig, p) else None
        g = re.search(r"<meta[^>]+generator[^>]+content=[\"']([^\"']+)", r.text, re.I)
        if g and "wordpress" in g.group(1).lower():
            p0 = urlsplit(r.url)
            try:
                p = prendi(s, f"{p0.scheme}://{p0.netloc}/?s={cig}")
                return p if p.status_code == 200 and citato(cig, p) else None
            except Exception:
                return None
        return None

    def halley(self, s, cig, link, rec):
        """Halley (halleyweb.com e siti dei comuni con /zf/, /hh/, /mc/): ricerca pubblica dei bandi per CIG, una richiesta."""
        m = re.match(r"(https?://[^/]+(?:/[^/]+)?)/(?:zf|hh|mc|eg0|po)/", link, re.I) or re.match(r"(https?://[^/]+)/", link + "/")
        u = f"{m.group(1)}/zf/index.php/bandi-gara/bandi-gara/bandi?cig={cig}&ricerca-bandi-gara=1"
        try:
            p = prendi(s, u)
        except Exception:
            return None
        rec["pagine"] += 1
        return p if p.status_code == 200 and citato(cig, p) else None

    def portaleappalti(self, s, cig, r, rec):
        m = re.search(r"codice=(G\d+)", r.url + r.text)
        if not m:
            return
        p = urlsplit(r.url)
        base = f"{p.scheme}://{p.netloc}/PortaleAppalti/it/ppgare_detail.wp"
        for azione in ("Esiti/viewAttiDocumenti", "Bandi/viewAttiDocumenti"):
            ua = f"{base}?actionPath=/ExtStr2/do/FrontEnd/{azione}.action&currentFrame=7&codice={m.group(1)}&ext="
            try:
                ra = prendi(s, ua)
            except Exception:
                continue
            rec["pagine"] += 1
            for href in re.findall(r'href="([^"]*downloadDocumentoPubblico[^"]*)"', ra.text)[:10]:
                self.scarica_doc(s, cig, urljoin(ra.url, html.unescape(href)), "portaleappalti", rec)
                if rec["confermati"] >= 3:
                    return

    def un_cig(self, s, row):
        cig, link = row["cig"], row["link"].strip().strip('"')
        if not re.match(r"https?://", link, re.I):
            link = "http://" + link
        rec = {"cig": cig, "pagine": 0, "documenti": 0, "confermati": 0, "visti": set(), "errori": [], "esito": "",
               "famiglia": "generico", "robots": 0}
        h = urlsplit(link).netloc.lower()
        if "PortaleAppalti" in link or "ppgare_" in link:
            rec["famiglia"] = "portaleappalti"
        elif "halley" in h or re.search(r"/(zf/index\.php|hh/index\.php|mc/mc_)", link):
            rec["famiglia"] = "halley"
        rec["robots"] = 1 if robots_vieta(s, link) else 0
        try:
            r = prendi(s, link)
        except Exception as e:
            rec["esito"], rec["errore"] = "errore", f"{type(e).__name__}: {str(e)[:150]}"
            return rec
        rec["pagine"] += 1
        b = blocco(r)
        if b:
            rec["esito"], rec["errore"] = "blocco", b
            return rec
        if r.status_code >= 400:
            rec["esito"], rec["errore"] = "errore", f"HTTP {r.status_code}"
            return rec
        if "html" not in r.headers.get("content-type", "") or r.content[:4] == b"%PDF":
            rec["visti"].discard(link)
            self.scarica_doc(s, cig, r.url, "pvl-link", rec)
        else:
            trovata = r if citato(cig, r) else None
            if not trovata and rec["famiglia"] == "halley":
                trovata = self.halley(s, cig, r.url if "/zf/" in r.url or "/hh/" in r.url else link, rec)
            if rec["famiglia"] == "portaleappalti":
                self.portaleappalti(s, cig, r, rec)
            if not trovata and not rec["documenti"]:
                trovata = self.ricerca_cig(s, cig, r)
                if trovata is not None:
                    rec["pagine"] += 1
            if not trovata and not rec["documenti"]:
                visti = 0
                for u, tx in link_vicino(r, "§§§"):
                    if visti >= 8:
                        break
                    if not stesso_sito(u, r.url) or u.rstrip("/") == r.url.rstrip("/") or not RX_SOTTO.search(u + " " + tx) \
                            or RX_DOC.search(u):
                        continue
                    visti += 1
                    try:
                        p = prendi(s, u)
                    except Exception:
                        continue
                    rec["pagine"] += 1
                    if p.status_code == 200 and citato(cig, p):
                        trovata = p
                        break
                if not trovata:
                    trovata = self.ricerca_interna(s, cig, r)
                    if trovata is not None:
                        rec["pagine"] += 1
            if trovata is not None:
                rec["cig_in_pagina"] = True
                self.documenti_da(s, cig, trovata, rec, profondita=2)
        rec["esito"] = ("atto" if rec["confermati"] else "documenti" if rec["documenti"]
                        else "pagina" if rec.get("cig_in_pagina") else "non-trovato")
        return rec


def cmd_atti(db, a):
    cr = Crawler(db, a.dati)
    obiettivo = a.obiettivo
    while True:
        fatti = n_con_atto(db)
        print(f"{ora()} CIG con atto confermato: {fatti} (obiettivo {obiettivo})", flush=True)
        if fatti >= obiettivo and not a.lotto:
            break
        q = """SELECT c.* FROM cig c LEFT JOIN tentativo t USING(cig) WHERE t.cig IS NULL AND c.lotto>=1
               AND c.qualita_link IN ('specifico','home') {} ORDER BY c.ordine"""
        if a.lotto:
            righe = db.execute(q.format("AND c.lotto=?"), (a.lotto,)).fetchall()
        else:
            lot = db.execute(q.format("") + " LIMIT 1").fetchone()
            if not lot:
                print("campione finito", flush=True)
                break
            righe = db.execute(q.format("AND c.lotto=?"), (lot["lotto"],)).fetchall()
        if a.limite:
            righe = righe[:a.limite]
        print(f"{ora()} lotto {righe[0]['lotto'] if righe else '-'}: {len(righe)} CIG da cercare", flush=True)
        per_host = collections.defaultdict(list)
        for r in righe:
            u = r["link"] if "://" in r["link"] else "http://" + r["link"]
            per_host[urlsplit(u).netloc.lower().removeprefix("www.")].append(r)
        stop = threading.Event()

        def host(h):
            s = requests.Session()
            s.headers.update({"User-Agent": UA, "Accept-Language": "it-IT,it;q=0.9"})
            rifiuti = 0
            for r in per_host[h]:
                if stop.is_set():
                    return
                if rifiuti >= 3:  # il sito ci rifiuta: non insistiamo, gli altri CIG dell'host sono registrati senza richieste
                    with LOCK_DB, db:
                        db.execute("INSERT OR REPLACE INTO tentativo VALUES(?,?,?,?,?,?,?,?,?)",
                                   (r["cig"], "blocco", "", 0, 0, 0, "sito che rifiuta il crawler (3 rifiuti di fila): non tentato", 0, ora()))
                    continue
                if shutil.disk_usage(a.dati).free / 1e9 < GUARDIA_GB:
                    stop.set()
                    print(f"STOP: spazio libero sotto {GUARDIA_GB} GB", flush=True)
                    return
                t0 = time.time()
                try:
                    rec = cr.un_cig(s, r)
                except Exception as e:
                    rec = {"cig": r["cig"], "esito": "errore", "errore": f"{type(e).__name__}: {str(e)[:150]}",
                           "famiglia": "", "pagine": 0, "documenti": 0, "robots": 0}
                with LOCK_DB, db:
                    db.execute("INSERT OR REPLACE INTO tentativo VALUES(?,?,?,?,?,?,?,?,?)",
                               (r["cig"], rec["esito"], rec.get("famiglia"), rec.get("pagine"), rec.get("documenti"),
                                rec.get("robots"), rec.get("errore") or "; ".join(rec.get("errori", []))[:300],
                                round(time.time() - t0, 1), ora()))
                rifiuti = rifiuti + 1 if rec["esito"] == "blocco" else 0
                print(r["cig"], h, rec.get("famiglia"), rec["esito"], rec.get("documenti"), rec.get("confermati", 0), flush=True)

        with ThreadPoolExecutor(HOST_PARALLELI) as ex:
            list(ex.map(host, sorted(per_host, key=lambda h: -len(per_host[h]))))
        if stop.is_set() or a.limite or a.lotto:
            break


def cmd_ripassa(db, a):
    """Toglie i tentativi con gli esiti indicati, così la fase atti li rifà (dopo un miglioramento degli adattatori)."""
    ee = [e for e in a.esiti.split(",") if e]
    with db:
        n = db.execute(f"DELETE FROM tentativo WHERE esito IN ({','.join('?' * len(ee))})", ee).rowcount
    print(f"ripassa: {n} CIG da rifare", flush=True)


def n_con_atto(db):
    return db.execute("SELECT COUNT(DISTINCT cig) FROM cig_doc WHERE cig_nel_testo=1").fetchone()[0]


# ------------------------------------------------------------------ riusa
def cmd_riusa(db, a):
    oss = atti_oss()
    righe = db.execute("SELECT cig FROM cig WHERE fonte IN ('spesa-ict','selezione')").fetchall()
    n = 0
    for (c,) in righe:
        for x in oss.get(c, []):
            sha = x.get("sha256") or hashlib.sha256(x["url"].encode()).hexdigest()
            testo = Path(x["_testo"]).read_text(errors="replace")
            with db:
                db.execute("INSERT OR IGNORE INTO documento VALUES(?,?,?,?,?,?,?,?,?,?)",
                           (sha, x["url"], x.get("mime", ""), x.get("byte", 0), "", str(x["_testo"]), len(testo),
                            (x.get("estrazione") or {}).get("strumento", ""), int(bool((x.get("estrazione") or {}).get("ocr"))), ora()))
                db.execute("INSERT OR REPLACE INTO cig_doc VALUES(?,?,?,?,?)", (c, sha, x["url"], "spesa-ict", int(cig_in(c, testo))))
            n += 1
    print(f"riusa: {n} documenti dell'Osservatorio collegati", flush=True)


def cmd_base_dati(db, a):
    bd = cig_base_dati(a.dati)
    b = sqlite3.connect(f"file:{a.dati / 'valutazioni.sqlite'}?mode=ro", uri=True)
    b.row_factory = sqlite3.Row
    n = 0
    for c, shas in bd.items():
        if not db.execute("SELECT 1 FROM cig WHERE cig=?", (c,)).fetchone():
            continue
        for sha in shas:
            d = b.execute("SELECT d.url, f.percorso, f.mime, f.byte FROM documenti d JOIN file f USING(sha256) WHERE sha256=?", (sha,)).fetchone()
            tp = (a.dati / d["percorso"]).with_suffix(".txt")
            testo = tp.read_text(errors="replace") if tp.exists() else ""
            with db:
                db.execute("INSERT OR IGNORE INTO documento VALUES(?,?,?,?,?,?,?,?,?,?)",
                           (sha, d["url"], d["mime"], d["byte"], str(a.dati / d["percorso"]), str(tp), len(testo), "base-dati", 0, ora()))
                db.execute("INSERT OR REPLACE INTO cig_doc VALUES(?,?,?,?,?)", (c, sha, d["url"], "base-dati", int(cig_in(c, testo))))
            n += 1
    print(f"base-dati: {n} collegamenti CIG-documento", flush=True)


def cmd_testo(db, a):
    n = 0
    for r in db.execute("SELECT sha256, percorso FROM documento WHERE (caratteri IS NULL OR caratteri<200) AND percorso!=''").fetchall():
        p = Path(r["percorso"])
        if not p.exists():
            continue
        testo, strum, ocr = estrai(p.read_bytes(), p.name, ocr=True)
        tp = a.dati / "corpo/testi" / r["sha256"][:2] / f"{r['sha256']}.txt"
        tp.parent.mkdir(parents=True, exist_ok=True)
        tp.write_text(testo, encoding="utf-8")
        with db:
            db.execute("UPDATE documento SET testo=?, caratteri=?, strumento=?, ocr=? WHERE sha256=?", (str(tp), len(testo), strum, ocr, r["sha256"]))
            for (c,) in db.execute("SELECT cig FROM cig_doc WHERE sha256=?", (r["sha256"],)).fetchall():
                db.execute("UPDATE cig_doc SET cig_nel_testo=? WHERE cig=? AND sha256=?", (int(cig_in(c, testo)), c, r["sha256"]))
        n += 1
    print(f"testo: {n} documenti rielaborati", flush=True)


# ------------------------------------------------------------------ segnali
V_SEGNALI = "0.1"
RX_68 = re.compile(r"art(?:icolo|t?\.)?\s*68\b", re.I)
RX_CAD = re.compile(r"82\s*/\s*2005|82\s+del\s+(?:7\s+marzo\s+)?2005|c\.?\s?a\.?\s?d\.?\b|amministrazione\s+digitale", re.I)
RX_VC = re.compile(r"valutazion[ei]\s+comparativ[ae]", re.I)
RX_VC_CTX = re.compile(r"software|soluzion|riuso|programm|applicativ|art(?:icolo|\.)?\s*68|c\.?a\.?d\.?\b|82\s*/\s*2005|tecnic[oa][\s-]+economic|open\s*source|libero", re.I)
RX_RIUSO = re.compile(r"developers\s*\.?\s*italia|catalogo[^.\n]{0,60}(?:riuso|software|agid|developers)|software\s+(?:a|in|del|di)\s+riuso|"
                      r"riuso\s+(?:del|di)\s+(?:software|soluzion|programm)|soluzion[ei]\s+(?:a|in|di)\s+riuso|art(?:icolo|\.)?\s*69\b[^.]{0,80}(?:82\s*/\s*2005|c\.?a\.?d|amministrazione\s+digitale)", re.I)
RX_1TER = re.compile(r"1[\s-]*ter", re.I)
RX_IMPOSS = re.compile(r"impossibilit[aà][^.]{0,160}(?:riuso|software\s+libero|open\s*source|soluzion[ei]\s+(?:gi[aà]\s+)?disponibil)", re.I)
RX_OS = re.compile(r"software\s+libero|open[\s-]?source|codice\s+sorgente\s+aperto", re.I)
RX_CIG = re.compile(r"\b(?:CIG|C\.I\.G\.?)\b[\s:.n°\-]*([A-Z0-9]{10})\b", re.I)
TIPI = [("determina", r"determin(?:a|azione)\b|determina\s+(?:a\s+contrarre|dirigenziale)|\bdetermine?\b"),
        ("delibera", r"deliberazion[ei]|\bdelibera\b"), ("decreto", r"\bdecreto\b"),
        ("contratto", r"\bcontratto\b|lettera\s+d.ordine|ordine\s+diretto|ordinativo|riepilogo\s+fase|\bodа\b"),
        ("capitolato", r"capitolato|disciplinare|lettera\s+d.invito|avviso|bando"), ("verbale", r"\bverbale\b")]


def ctx(t, m, w=250):
    return t[max(0, m.start() - w):m.end() + w]


def segnali_testo(t):
    a68 = [m for m in RX_68.finditer(t) if RX_CAD.search(ctx(t, m))]
    vc = [m for m in RX_VC.finditer(t) if RX_VC_CTX.search(ctx(t, m, 400))]
    ri = list(RX_RIUSO.finditer(t))
    t1 = [m for m in RX_1TER.finditer(t) if RX_68.search(ctx(t, m, 120))] + list(RX_IMPOSS.finditer(t))
    os_ = list(RX_OS.finditer(t))
    testa = t[:4000].lower()
    tipo = next((k for k, rx in TIPI if re.search(rx, testa, re.I)), "altro")
    estr = {k: re.sub(r"\s+", " ", ctx(t, v[0], 120)).strip()[:300] for k, v in
            (("art68", a68), ("valutazione_comparativa", vc), ("riuso_catalogo", ri), ("comma_1ter", t1), ("open_source", os_)) if v}
    return {"tipo_atto": tipo, "art68": int(bool(a68)), "valutazione_comparativa": int(bool(vc)), "riuso_catalogo": int(bool(ri)),
            "comma_1ter": int(bool(t1)), "open_source": int(bool(os_)),
            "cig_citati": sorted({c.upper() for c in RX_CIG.findall(t)})[:50], "estratti": estr}


def cmd_segnali(db, a):
    n = 0
    for r in db.execute("""SELECT d.sha256, d.testo FROM documento d LEFT JOIN segnali s USING(sha256)
                           WHERE s.sha256 IS NULL OR s.versione!=?""", (V_SEGNALI,)).fetchall():
        p = Path(r["testo"] or "/nonesiste")
        t = p.read_text(errors="replace") if p.exists() else ""
        s = segnali_testo(t)
        with db:
            db.execute("INSERT OR REPLACE INTO segnali VALUES(?,?,?,?,?,?,?,?,?,?)",
                       (r["sha256"], V_SEGNALI, s["tipo_atto"], s["art68"], s["valutazione_comparativa"], s["riuso_catalogo"],
                        s["comma_1ter"], s["open_source"], json.dumps(s["cig_citati"]), json.dumps(s["estratti"], ensure_ascii=False)))
        n += 1
    print(f"segnali: {n} documenti", flush=True)


# ------------------------------------------------------------------ categoria
def categoria_di(cats, r):
    ogg = (r["oggetto"] or "").upper()
    forn = (r["fornitore"] or "").upper()
    cpv = re.sub(r"\D", "", r["cpv"] or "")
    for c in cats:
        if c.get("oggetto") and re.search(c["oggetto"], ogg):
            return c["codice"]
        if any(cpv.startswith(p) for p in c.get("cpv", [])):
            return c["codice"]
        if c.get("fornitore") and forn and re.search(c["fornitore"], forn):
            return c["codice"]
        if r["servizio"] and r["servizio"] in c.get("servizio", []):
            return c["codice"]
        if r["classe"] in c.get("classe", []):
            return c["codice"]
        if not any(k in c for k in ("oggetto", "cpv", "fornitore", "servizio", "classe")):
            return c["codice"]
    return "altro"


def carica_categorie():
    return yaml.safe_load((QUI / "categorie.yaml").read_text(encoding="utf-8"))


def cmd_categoria(db, a):
    cats = carica_categorie()["categorie"]
    with db:
        for r in db.execute("SELECT * FROM cig").fetchall():
            db.execute("UPDATE cig SET categoria=? WHERE cig=?", (categoria_di(cats, r), r["cig"]))
    print("categoria:", dict(collections.Counter(x[0] for x in db.execute("SELECT categoria FROM cig"))), flush=True)


# ------------------------------------------------------------------ esporta
COLONNE = ["cig", "fonte", "ente", "codice_fiscale", "codice_ipa", "tipo_ente", "regione", "anno", "importo", "classe",
           "categoria", "fornitore", "oggetto", "url_pvl", "url_atto", "tipo_atto", "esito_recupero", "cig_nel_testo",
           "n_documenti", "art68", "valutazione_comparativa", "riuso_catalogo", "comma_1ter", "open_source", "estratto",
           "ricercato_il"]


def righe_export(db):
    out = []
    q = """SELECT c.*, t.esito, t.quando FROM cig c LEFT JOIN tentativo t USING(cig)
           WHERE t.cig IS NOT NULL OR c.cig IN (SELECT cig FROM cig_doc) ORDER BY c.fonte DESC, c.ordine, c.cig"""
    for c in db.execute(q).fetchall():
        dd = db.execute("""SELECT cd.*, s.*, d.caratteri FROM cig_doc cd JOIN documento d USING(sha256)
                           LEFT JOIN segnali s USING(sha256) WHERE cd.cig=?""", (c["cig"],)).fetchall()
        conf = [d for d in dd if d["cig_nel_testo"]]
        usa = conf or []
        ordine_tipo = {"determina": 0, "delibera": 1, "decreto": 2, "contratto": 3, "verbale": 4, "capitolato": 5, "altro": 6}
        best = sorted(usa, key=lambda d: (ordine_tipo.get(d["tipo_atto"] or "altro", 9), -(d["caratteri"] or 0)))
        b = best[0] if best else None
        esito = ("atto" if conf else "documenti-senza-cig" if dd else (c["esito"] or "non-cercato"))
        # campione = CIG cercato nell'ordine del campione stratificato; gli altri entrano perché un atto c'era già
        if c["quando"]:
            fonte = "campione"
        elif any(d["via"] == "spesa-ict" for d in dd):
            fonte = "spesa_ict"
        else:
            fonte = "base_dati"
        f = lambda k: (max((d[k] or 0) for d in usa) if usa else "")  # noqa: E731
        estr = ""
        if b and b["estratti"]:
            e = json.loads(b["estratti"])
            estr = e.get("art68") or e.get("valutazione_comparativa") or ""
        forn = (c["fornitore"] or "").split(" | ")[0].split(";")[0].strip()
        out.append({"cig": c["cig"], "fonte": fonte, "ente": c["ente"], "codice_fiscale": c["cf"], "codice_ipa": c["codice_ipa"],
                    "tipo_ente": c["tipo_ente"], "regione": c["regione"], "anno": c["anno"], "importo": round(c["importo"] or 0, 2),
                    "classe": c["classe"], "categoria": c["categoria"], "fornitore": forn, "oggetto": c["oggetto"],
                    "url_pvl": c["link"], "url_atto": b["url"] if b else "", "tipo_atto": b["tipo_atto"] if b else "",
                    "esito_recupero": esito, "cig_nel_testo": 1 if conf else 0, "n_documenti": len(dd),
                    "art68": f("art68"), "valutazione_comparativa": f("valutazione_comparativa"),
                    "riuso_catalogo": f("riuso_catalogo"), "comma_1ter": f("comma_1ter"), "open_source": f("open_source"),
                    "estratto": estr, "ricercato_il": (c["quando"] or "")[:10]})
    return out


def cmd_esporta(db, a):
    rr = righe_export(db)
    p = REPO / "dati/export/corpo.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("# Corpo degli atti di acquisto di software (#53), Valutazione Comparativa, CC BY-SA 4.0. "
                f"Generato da strumenti/corpo/corpo.py {VERSIONE} il {ora()[:10]}. I segnali sono ricerche di testo, non giudizi.\n")
        w = csv.DictWriter(f, COLONNE)
        w.writeheader()
        w.writerows(rr)
    oggi = dt.date.today().isoformat()
    ps = REPO / f"dati/semi/corpo-{a.data or oggi}.csv"
    semi = [r for r in rr if r["esito_recupero"] == "atto" and (r["art68"] == 1 or r["valutazione_comparativa"] == 1) and r["url_atto"].startswith("http")]
    with open(ps, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["url", "ente", "tipo_ente", "titolo", "data_documento", "tipo_documento", "oggetto_software",
                               "fornitore_scelto", "esito", "note", "trovato_con"])
        w.writeheader()
        for r in semi:
            w.writerow({"url": r["url_atto"], "ente": r["ente"], "tipo_ente": r["tipo_ente"],
                        "titolo": f"{r['tipo_atto'].capitalize()} CIG {r['cig']}: {r['oggetto'][:150]}", "data_documento": "",
                        "tipo_documento": "determina_senza_valutazione" if not r["valutazione_comparativa"] else "",
                        "oggetto_software": r["oggetto"][:200], "fornitore_scelto": r["fornitore"], "esito": "",
                        "note": f"CIG {r['cig']}; categoria {r['categoria']}; art68={r['art68']} valutazione_comparativa={r['valutazione_comparativa']}; estratto: {r['estratto'][:200]}",
                        "trovato_con": "corpo degli atti (#53): link PVL ANAC del CIG, strumenti/corpo/corpo.py"})
    print(f"esporta: {len(rr)} righe in {p.relative_to(REPO)}, {len(semi)} semi in {ps.relative_to(REPO)}", flush=True)


def sbusta(b):
    """Contenuto di una busta .p7m (CAdES) o il file stesso."""
    if b[:4] == b"%PDF" or b[:2] == b"PK":
        return b
    with tempfile.TemporaryDirectory(dir=TMP) as t:
        i, o = Path(t) / "x.p7m", Path(t) / "x.out"
        i.write_bytes(b)
        for forma in ("DER", "PEM", "SMIME"):
            subprocess.run(["openssl", "smime", "-verify", "-noverify", "-inform", forma, "-in", str(i), "-out", str(o)],
                           capture_output=True, timeout=120)
            if o.exists() and o.stat().st_size > 100:
                return o.read_bytes()
    return b


def cmd_consegna(db, a):
    """Passa alla base dati del progetto (valutazioni.sqlite) i file degli atti nel file dei semi, già scaricati qui:
    molti link agli allegati (es. Halley con token) non si riaprono a freddo. Poi arricchisci.sh li analizza."""
    sys.path.insert(0, str(REPO / "raccolta"))
    import vc_raccolta as V
    vdb = V.apri(a.dati)
    V.cmd_semi_importa(vdb, argparse.Namespace(file=[a.semi]))
    n = 0
    for r in csv.DictReader(open(a.semi, encoding="utf-8")):
        d = db.execute("SELECT percorso, mime FROM documento WHERE url=? AND percorso!='' LIMIT 1", (r["url"],)).fetchone()
        if not d or not Path(d["percorso"]).exists():
            continue
        if vdb.execute("SELECT 1 FROM semi WHERE url=? AND stato='scaricato'", (r["url"],)).fetchone():
            continue
        b = sbusta(Path(d["percorso"]).read_bytes())
        V.archivia(vdb, a.dati, r["url"], r["url"], V.Risposta(r["url"], "application/pdf" if b[:4] == b"%PDF" else d["mime"]), b)
        vdb.execute("UPDATE semi SET stato='scaricato', ultimo_tentativo=?, errore=NULL WHERE url=?", (ora(), r["url"]))
        vdb.commit()
        n += 1
    print(f"consegna: {n} atti passati alla base dati", flush=True)


def cmd_stato(db, a):
    print("CIG nell'universo:", db.execute("SELECT COUNT(*) FROM cig").fetchone()[0])
    print("per fonte:", dict(db.execute("SELECT fonte, COUNT(*) FROM cig GROUP BY fonte").fetchall()))
    print("tentati:", db.execute("SELECT COUNT(*) FROM tentativo").fetchone()[0],
          dict(db.execute("SELECT esito, COUNT(*) FROM tentativo GROUP BY esito").fetchall()))
    print("documenti:", db.execute("SELECT COUNT(*) FROM documento").fetchone()[0])
    print("CIG con atto confermato:", n_con_atto(db))
    print("CIG con atto confermato per via:", dict(db.execute(
        "SELECT via, COUNT(DISTINCT cig) FROM cig_doc WHERE cig_nel_testo=1 GROUP BY via").fetchall()))


TMP = None


def main():
    global TMP
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dati", type=Path, default=Path(os.environ.get("VC_DATI", "/home/valutazionecomparativa/dati")))
    sp = ap.add_subparsers(dest="cmd", required=True)
    for n in ("campione", "riusa", "testo", "segnali", "categoria", "base-dati", "stato"):
        sp.add_parser(n)
    x = sp.add_parser("atti")
    x.add_argument("--obiettivo", type=int, default=500)
    x.add_argument("--limite", type=int, default=0)
    x.add_argument("--lotto", type=int, default=0)
    x = sp.add_parser("consegna")
    x.add_argument("--semi", required=True)
    x = sp.add_parser("ripassa")
    x.add_argument("--esiti", default="pagina,non-trovato,errore")
    x = sp.add_parser("esporta")
    x.add_argument("--data", default="")
    a = ap.parse_args()
    TMP = a.dati / "corpo/tmp"
    TMP.mkdir(parents=True, exist_ok=True)
    requests.packages.urllib3.disable_warnings()
    db = apri(a.dati)
    {"campione": cmd_campione, "riusa": cmd_riusa, "atti": cmd_atti, "testo": cmd_testo, "segnali": cmd_segnali,
     "categoria": cmd_categoria, "base-dati": cmd_base_dati, "ripassa": cmd_ripassa, "consegna": cmd_consegna, "esporta": cmd_esporta, "stato": cmd_stato}[a.cmd](db, a)


if __name__ == "__main__":
    main()
