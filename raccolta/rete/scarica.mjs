#!/usr/bin/env node
// Scarico di riserva per il crawler (raccolta/vc_raccolta.py): browser vero e/o connessione residenziale.
// Stessa scala del Transparency Monitor (mxmap-it/transparency-monitor) e delle regole comuni del server
// (/opt/residenziale/LEGGIMI.md, /opt/browser-condiviso/LEGGIMI.md):
//   1. browser   Chrome headless dal server: passa i WAF che rifiutano i client senza JavaScript e completa le
//                catene TLS incomplete come un utente normale
//   2. casa      lo stesso Chrome via SOCKS5 127.0.0.1:1080, DNS risolto a casa: siti che bloccano gli IP dei datacenter
// Regole: user agent dichiarato (Chrome + ValutazioneComparativaBot), una richiesta ogni 5 s per sito,
// mai CAPTCHA, login o moduli; se il tunnel di casa è spento ci si ferma (mai uscire dal datacenter credendo di
// uscire da casa).
//
// Uso:  node scarica.mjs --out DIR [--vie browser,casa] [--cdp http://127.0.0.1:9223] URL...
// Uscita: una riga JSON per URL su stdout: {url, ok, stato, via, file, mime, url_finale, errore}
// --cdp usa il Chrome condiviso (solo utente ubuntu; esce secondo il suo PAC) al posto di un Chrome headless.
import { chromium } from "playwright-core";
import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const CHROME = process.env.VC_CHROME || "/usr/bin/google-chrome";
const SOCKS = "socks5://127.0.0.1:1080";
const BOT = "ValutazioneComparativaBot/0.2 (+https://valutazionecomparativa.it/crawler.html)";
const PAUSA_MS = 5000;
const MAX_BYTE = 40_000_000;

function argomenti(argv) {
  const a = { vie: ["browser", "casa"], urls: [] };
  for (let i = 0; i < argv.length; i++) {
    const x = argv[i];
    if (x === "--out") a.out = argv[++i];
    else if (x === "--vie") a.vie = argv[++i].split(",");
    else if (x === "--cdp") a.cdp = argv[++i];
    else a.urls.push(x);
  }
  if (!a.out || !a.urls.length) {
    console.error("uso: node scarica.mjs --out DIR [--vie browser,casa] [--cdp URL] URL...");
    process.exit(2);
  }
  return a;
}

function tunnelAttivo() {
  try { execFileSync("via-casa", ["stato"], { stdio: "ignore", timeout: 40000 }); return true; }
  catch { return false; }
}

const ultimo = new Map();
async function pausa(url) {
  const host = new URL(url).host;
  const attesa = (ultimo.get(host) || 0) + PAUSA_MS - Date.now();
  if (attesa > 0) await new Promise((r) => setTimeout(r, attesa));
  ultimo.set(host, Date.now());
}

// Un contesto per via, sempre con la rete di Chrome (proxy, DNS, catene TLS, cookie del WAF): si apre prima la
// pagina d'origine come farebbe una persona, poi il documento; un PDF arriva come download.
async function contesto(via, a, cache) {
  if (cache[via]) return cache[via];
  const casa = via === "casa";
  let browser, ctx;
  if (a.cdp && !casa) {
    browser = await chromium.connectOverCDP(a.cdp);
    ctx = await browser.newContext({ acceptDownloads: true });
  } else {
    browser = await chromium.launch({
      executablePath: CHROME, headless: true,
      args: casa ? [`--proxy-server=${SOCKS}`, "--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1"] : [],
    });
    const ua = `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/${browser.version()} Safari/537.36 ${BOT}`;
    ctx = await browser.newContext({ userAgent: ua, acceptDownloads: true });
  }
  cache[via] = { browser, ctx, condiviso: Boolean(a.cdp && !casa) };
  return cache[via];
}

async function prova(url, via, a, cache) {
  const { ctx } = await contesto(via, a, cache);
  const p = await ctx.newPage();
  try {
    await pausa(url);
    try { await p.goto(new URL(url).origin + "/", { waitUntil: "domcontentloaded", timeout: 45000 }); await p.waitForTimeout(2000); }
    catch { /* la home può fallire: si prova comunque il documento */ }
    await pausa(url);
    let stato = null, mime = "", finale = url;
    p.on("response", (r) => {
      if (r.request().isNavigationRequest() && r.frame() === p.mainFrame()) { stato = r.status(); mime = r.headers()["content-type"] || ""; finale = r.url(); }
    });
    const scarico = p.waitForEvent("download", { timeout: 120000 }).catch(() => null);
    let risposta = null;
    try { risposta = await p.goto(url, { waitUntil: "load", timeout: 90000 }); }
    catch (e) { if (!/Download is starting|net::ERR_ABORTED/.test(e.message)) throw e; }
    let corpo = risposta ? await risposta.body().catch(() => Buffer.alloc(0)) : Buffer.alloc(0);
    if (!corpo.length) {  // un PDF arriva come download e la navigazione resta vuota
      const d = await scarico;
      if (!d) throw new Error("nessuna risposta né download");
      const f = await d.path();
      corpo = (await import("node:fs")).readFileSync(f);
      stato = stato || 200; finale = d.url();
    }
    if (/pdf/i.test(mime) && corpo.subarray(0, 5).toString("latin1") !== "%PDF-") {
      // Chrome mostra il suo lettore PDF al posto del file: i byte si prendono con fetch dalla pagina stessa
      // (stessa origine, stessa rete, stessi cookie)
      const x = await p.evaluate(async (u) => {
        const r = await fetch(u, { credentials: "include" });
        const a = new Uint8Array(await r.arrayBuffer());
        let s = "";
        for (let i = 0; i < a.length; i += 0x8000) s += String.fromCharCode.apply(null, a.subarray(i, i + 0x8000));
        return { stato: r.status, mime: r.headers.get("content-type") || "", b64: btoa(s) };
      }, finale);
      corpo = Buffer.from(x.b64, "base64"); stato = x.stato; mime = x.mime;
    }
    if (!corpo.length) throw new Error("risposta vuota");
    if (corpo.length > MAX_BYTE) throw new Error(`file oltre ${MAX_BYTE} byte`);
    return { stato, corpo, mime, url_finale: finale };
  } finally { await p.close().catch(() => {}); }
}

async function main() {
  const a = argomenti(process.argv.slice(2));
  mkdirSync(a.out, { recursive: true });
  const casaOk = a.vie.includes("casa") ? tunnelAttivo() : false;
  const cache = {};
  for (const url of a.urls) {
    let esito = { url, ok: false, tentativi: [] };
    for (const via of a.vie) {
      if (via === "casa" && !casaOk) { esito.tentativi.push({ via, errore: "tunnel di casa spento" }); continue; }
      try {
        const r = await prova(url, via, a, cache);
        esito.tentativi.push({ via, stato: r.stato });
        if (r.stato === 200 && r.corpo.length && !/^\s*<(!doctype|html)[\s\S]{0,4000}(captcha|challenge|cf-chl|access denied)/i.test(r.corpo.slice(0, 4096).toString("latin1"))) {
          const file = join(a.out, createHash("sha256").update(r.corpo).digest("hex"));
          writeFileSync(file, r.corpo);
          esito = { ...esito, ok: true, stato: 200, via, file, mime: r.mime, url_finale: r.url_finale };
          break;
        }
      } catch (e) {
        esito.tentativi.push({ via, errore: String(e.message || e).split("\n")[0].slice(0, 200) });
      }
    }
    console.log(JSON.stringify(esito));
  }
  for (const { browser, ctx, condiviso } of Object.values(cache)) {
    await ctx.close().catch(() => {});
    if (!condiviso) await browser.close().catch(() => {});  // il Chrome condiviso non si chiude mai
  }
}

main().catch((e) => { console.error(e); process.exit(1); });
