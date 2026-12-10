#!/usr/bin/env python3
"""Pubblica nel canale Telegram un messaggio HTML e lo fissa in alto.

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
    for u in api(token, "getUpdates", allowed_updates=["my_chat_member", "channel_post"])["result"]:
        for k in ("my_chat_member", "channel_post"):
            c = u.get(k, {}).get("chat", {})
            if c.get("type") == "channel":
                return str(c["id"]), c.get("title")
    return None, None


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
    m = api(token, "sendMessage", chat_id=canale, text=testo, parse_mode="HTML",
            link_preview_options={"url": "https://valutazionecomparativa.it", "prefer_large_media": True})
    if not m.get("ok"):
        sys.exit(m)
    mid = m["result"]["message_id"]
    print("pubblicato", mid, api(token, "pinChatMessage", chat_id=canale, message_id=mid, disable_notification=False))


if __name__ == "__main__":
    main()
