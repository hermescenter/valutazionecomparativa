#!/usr/bin/env python3
"""Pubblica nel canale o gruppo Telegram un messaggio HTML e lo fissa in alto; con --modifica ID aggiorna un messaggio già pubblicato.

Token in ~/.config/valutazionecomparativa/telegram.env (TELEGRAM_BOT_TOKEN, TELEGRAM_CANALE).
Se TELEGRAM_CANALE è vuoto lo cerca tra gli aggiornamenti del bot (il bot deve essere amministratore
del canale con i permessi «Pubblica messaggi» e «Fissa messaggi»).
Uso: python3 strumenti/telegram_fissa.py comunicazione/telegram-messaggio-fissato.html [--prova]
"""
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ENV = Path.home() / ".config/valutazionecomparativa/telegram.env"


def conf():
    return dict(r.split("=", 1) for r in ENV.read_text().splitlines() if "=" in r)


def api(token, metodo, **p):
    dati = urllib.parse.urlencode({k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in p.items()}).encode()
    with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/{metodo}", data=dati, timeout=30) as r:
        return json.load(r)


def trova_canale(token):
    # senza allowed_updates: il filtro è persistente e restringerlo nasconderebbe al bot i messaggi del gruppo
    for u in api(token, "getUpdates")["result"]:
        for k in ("my_chat_member", "channel_post"):
            c = u.get(k, {}).get("chat", {})
            if c.get("type") in ("channel", "group", "supergroup"):
                return str(c["id"]), c.get("title")
    return None, None


def anteprima(testo):
    """Anteprima del link: il sito citato nel messaggio (dominio o GitHub Pages)."""
    return "https://valutazionecomparativa.it" if "https://valutazionecomparativa.it" in testo \
        else "https://hermescenter.github.io/valutazionecomparativa/"


def main():
    testo = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
    c = conf()
    token, canale = c["TELEGRAM_BOT_TOKEN"], c.get("TELEGRAM_CANALE", "").strip()
    titolo = canale
    if not canale:
        canale, titolo = trova_canale(token)
        if not canale:
            sys.exit("canale non trovato: aggiungere il bot come amministratore del canale")
    print(f"canale: {titolo} ({canale}), {len(testo)} caratteri")
    if "--prova" in sys.argv:
        return
    if "--modifica" in sys.argv:
        mid = sys.argv[sys.argv.index("--modifica") + 1]
        print(api(token, "editMessageText", chat_id=canale, message_id=mid, text=testo, parse_mode="HTML",
                  link_preview_options={"url": anteprima(testo), "prefer_large_media": True}))
        return
    m = api(token, "sendMessage", chat_id=canale, text=testo, parse_mode="HTML",
            link_preview_options={"url": anteprima(testo), "prefer_large_media": True})
    if not m.get("ok"):
        sys.exit(m)
    mid = m["result"]["message_id"]
    print("pubblicato", mid, api(token, "pinChatMessage", chat_id=canale, message_id=mid, disable_notification=False))


if __name__ == "__main__":
    main()
