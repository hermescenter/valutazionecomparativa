#!/bin/bash
# Aggiorna il sito sul server dal ramo `sito` (costruito da .github/workflows/sito.yml).
# Gira come utente valutazionecomparativa (cron ogni 10 minuti, ok di Fabio del 10/12/2026).
# Nessuna chiave: il repository è pubblico e si legge via HTTPS.
set -euo pipefail
DEST=/home/valutazionecomparativa/sito
URL=https://github.com/hermescenter/valutazionecomparativa.git
if [ ! -d "$DEST/.git" ]; then
  git clone -q --depth 1 --branch sito "$URL" "$DEST"
  echo "$(date '+%F %T') sito clonato: $(git -C "$DEST" log -1 --format=%s)"
  exit 0
fi
cd "$DEST"
git fetch -q --depth 1 origin sito
if [ "$(git rev-parse HEAD)" != "$(git rev-parse FETCH_HEAD)" ]; then
  git reset -q --hard FETCH_HEAD
  echo "$(date '+%F %T') sito aggiornato: $(git log -1 --format=%s)"
fi
