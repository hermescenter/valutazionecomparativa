#!/bin/bash
# Aggiorna il sito sul server dal ramo main (PROPOSTA: da eseguire come utente valutazionecomparativa,
# a mano o da cron/webhook solo dopo l'ok di Fabio; i cron sono sospesi per la migrazione).
# Costruisce con l'immagine Docker ufficiale di Jekyll e pubblica in ~/sito in modo atomico.
set -euo pipefail
REPO=/home/valutazionecomparativa/valutazione-comparativa
DEST=/home/valutazionecomparativa/sito
cd "$REPO"
git pull --ff-only --quiet
TMP=$(mktemp -d "$HOME/sito.nuovo.XXXX")
docker run --rm -v "$REPO/docs:/srv/jekyll:ro" -v "$REPO/deploy:/srv/deploy:ro" -v "$TMP:/srv/out" \
  -e JEKYLL_ENV=production jekyll/jekyll:4 jekyll build --source /srv/jekyll --destination /srv/out \
  --config /srv/jekyll/_config.yml,/srv/deploy/_config.server.yml
chmod -R a+rX "$TMP"
rm -rf "$DEST.vecchio"; [ -d "$DEST" ] && mv "$DEST" "$DEST.vecchio"; mv "$TMP" "$DEST"
echo "sito aggiornato: $(git rev-parse --short HEAD)"
