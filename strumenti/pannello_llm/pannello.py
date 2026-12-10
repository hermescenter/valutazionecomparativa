#!/usr/bin/env python3
"""Pannello LLM: manda la stessa domanda alle chat web (ChatGPT, Gemini, Grok, Mistral, Qwen, GLM, DeepSeek)
aperte nel Chrome condiviso del server (CDP 127.0.0.1:9223), una chat nuova per servizio, in sequenza, 60 s di pausa.

Uso:  python3 strumenti/pannello_llm/pannello.py <domanda> [servizi]
      <domanda> = nome di un file in strumenti/pannello_llm/domande/ (senza .txt)
      servizi   = elenco separato da virgole; predefinito: tutti quelli in SERVIZI

Le risposte sono di livello D: opinioni di modelli, non fonti. Un link o un fatto entra nel progetto
solo dopo averlo aperto e controllato (per i documenti: crawler, che rispetta robots.txt).

- Gira come `ubuntu` (solo ubuntu e browser possono usare il CDP).
- Il testo grezzo della pagina contiene la cronologia delle chat di Fabio: resta in ~/llm-panel-raw, mai nel repository.
  Nel repository va solo la conversazione, senza nomi di account e indirizzi email, in revisioni/llm/<data>-<domanda>/.
- Usa lo stesso lucchetto del pannello di EU-China Commons, così i due progetti non si accavallano.
- Massimo circa 14 scambi per servizio al giorno (somma di tutti i progetti).
"""
import datetime
import fcntl
import os
import re
import subprocess
import sys
import time

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
GREZZI = os.path.expanduser("~/llm-panel-raw")
LUCCHETTO = "/home/euchina/llm-panel-loop/lock"
URL = {"chatgpt": "https://chatgpt.com/?temporary-chat=true", "gemini": "https://gemini.google.com/app",
       "qwen": "https://chat.qwen.ai/", "zai": "https://chat.z.ai/", "grok": "https://grok.com/",
       "mistral": "https://chat.mistral.ai/chat", "deepseek": "https://chat.deepseek.com/"}
NOME = {"chatgpt": "ChatGPT (web, chat temporanea)", "gemini": "Gemini (web)", "qwen": "Qwen (web)",
        "zai": "GLM via Z.ai (web)", "grok": "Grok (web)", "mistral": "Mistral Le Chat (web)", "deepseek": "DeepSeek (web)"}
INTERRUTTORI = {"deepseek": "Search"}  # ricerca web da accendere
SERVIZI = ["chatgpt", "gemini", "grok", "mistral", "deepseek", "qwen", "zai"]
DA_TOGLIERE = re.compile(r"GLS Latina|EmployItaly|euchina|infosecurity|Pietrosanti|Fabio", re.I)


def main():
    domanda = sys.argv[1]
    servizi = sys.argv[2].split(",") if len(sys.argv) > 2 else SERVIZI
    oggi = datetime.date.today().isoformat()
    pf = f"{QUI}/domande/{domanda}.txt"
    testo = open(pf, encoding="utf8").read().strip()
    chiave = testo.split("\n")[0][:40]
    out = f"{REPO}/revisioni/llm/{oggi}-{domanda}"
    os.makedirs(out, exist_ok=True)
    os.makedirs(GREZZI, exist_ok=True)
    lk = open(LUCCHETTO, "a")
    print("attendo il lucchetto del pannello…", flush=True)
    fcntl.flock(lk, fcntl.LOCK_EX)
    for sv in servizi:
        grezzo = f"{GREZZI}/{oggi}-vc-{domanda}-{sv}.raw.txt"
        env = dict(os.environ, ENSURE_ON=INTERRUTTORI.get(sv, ""))
        r = subprocess.run(["node", f"{QUI}/cdp_chat.js", URL[sv], pf, grezzo, "600"],
                           capture_output=True, text=True, cwd=QUI, env=env)
        print(sv, r.stdout.strip()[-80:], r.stderr.strip()[-160:], flush=True)
        if not os.path.exists(grezzo):
            time.sleep(30)
            continue
        href, _, corpo = open(grezzo, encoding="utf8").read().partition("\n")
        i = corpo.find(chiave)
        if i < 0:
            print("  domanda non trovata nel testo della pagina: non salvo nel repository", flush=True)
        else:
            risp = "\n".join(l for l in corpo[i:].split("\n") if not DA_TOGLIERE.search(l))
            risp = re.sub(r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", "[email]", risp)
            with open(f"{out}/{sv}.md", "w", encoding="utf8") as f:
                f.write(f"# {NOME[sv]} — {oggi}\n\nDomanda: strumenti/pannello_llm/domande/{domanda}.txt\n"
                        f"Pagina: {href.split('?')[0]}\nLivello D: risposta di un modello, non una fonte. "
                        f"Testo della pagina così come catturato (domanda inclusa).\n\n---\n\n{risp}\n")
            with open(f"{REPO}/revisioni/llm/registro.tsv", "a", encoding="utf8") as g:
                g.write(f"{oggi}\t{NOME[sv]}\t{domanda}\trevisioni/llm/{oggi}-{domanda}/{sv}.md\t{len(risp)}\n")
        time.sleep(60)
    print("FINE", flush=True)


if __name__ == "__main__":
    main()
