#!/bin/bash
# Registro attività e aggiornamenti nel gruppo Telegram — esecuzione sul server (cron dell'utente ubuntu,
# come il registro dell'Osservatorio: serve Claude Code headless per le sintesi e gh per il push).
#
#   server.sh installa   prepara $DATA (env, clone dedicato del repo) — idempotente
#   server.sh ciclo      raccolta + sintesi + post live + riepilogo delle 8:30; commit e push
#
# Crontab (ora del server = Europe/Rome):
#   15 * * * *   $HOME/.local/share/valutazionecomparativa-registro/repo/strumenti/registro/server.sh ciclo
#   30 8 * * *   $HOME/.local/share/valutazionecomparativa-registro/repo/strumenti/registro/server.sh ciclo
#
# Il bot lavora su un CLONE dedicato ($DATA/repo), così non tocca la copia di lavoro.
# Segreti in $DATA/env (permessi 600, fuori da git): TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, REGISTRO_MOTORE=cli.
set -uo pipefail
DATA="${VC_REGISTRO_DATA:-$HOME/.local/share/valutazionecomparativa-registro}"
export PATH="/usr/local/bin:/usr/bin:/bin:$HOME/.local/bin"
REPO="$DATA/repo"
URL="https://github.com/hermescenter/valutazionecomparativa.git"
modo="${1:-}"
mkdir -p "$DATA/log"

if [ "$modo" = installa ]; then
  umask 077
  [ -f "$DATA/env" ] || printf '%s\n' "# Registro attività — segreti (non in git)" "TELEGRAM_BOT_TOKEN=" "TELEGRAM_CHAT_ID=" "REGISTRO_MOTORE=cli" > "$DATA/env"
  chmod 600 "$DATA/env"
  [ -d "$REPO/.git" ] || git clone -q "$URL" "$REPO"
  git -C "$REPO" config user.name "valutazionecomparativa-registro[bot]"
  git -C "$REPO" config user.email "noreply@valutazionecomparativa.it"
  echo "installato in $DATA"
  exit 0
fi

set -a; . "$DATA/env"; set +a
export REGISTRO_MOTORE="${REGISTRO_MOTORE:-cli}"
log="$DATA/log/$modo.log"
exec 9>"$DATA/.lock-$modo"
flock -n 9 || exit 0   # il giro precedente è ancora in corso
exec >>"$log" 2>&1
echo "── $(date '+%F %T') $modo"

case "$modo" in
  ciclo)
    cd "$REPO" || exit 1
    git pull -q --rebase --autostash || { echo "pull fallito"; exit 1; }
    python3 strumenti/registro/registro.py ciclo --motore "$REGISTRO_MOTORE"
    git add docs/_data/registro strumenti/registro/stato-telegram.json
    if ! git diff --cached --quiet; then
      git commit -q -m "Registro attività: aggiornamento automatico" -m "Generato da strumenti/registro/server.sh sul server."
      for i in 1 2 3; do git pull -q --rebase && git push -q && break; sleep 10; done
    fi
    ;;
  *)
    echo "uso: $0 installa|ciclo"; exit 2 ;;
esac
tail -n 5000 "$log" > "$log.tmp" && mv "$log.tmp" "$log"
