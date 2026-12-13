#!/bin/bash
# Arricchimento della base dati da un file di semi, dall'inizio alla pubblicazione (ticket #47).
# Rieseguibile e riprendibile: ogni fase salta quello che è già fatto (semi già importati, file già scaricati,
# schede già analizzate con lo skill attuale). Se il server chiude un processo per memoria, l'analisi riparte.
#
#   strumenti/arricchisci.sh dati/semi/<file>.csv [--senza-push]
#
# Gira come utente ubuntu (login di Claude Code per l'analisi); le fasi del crawler girano come proprietario.
# Log: lavoro/arricchisci.log. Per lanciarlo staccato dalla sessione:
#   setsid nohup strumenti/arricchisci.sh dati/semi/ricerca-web-2026-12-13.csv >/dev/null 2>&1 </dev/null &
set -uo pipefail
REPO=/home/valutazionecomparativa/valutazione-comparativa
SEMI="${1:?file dei semi}"; PUSH=1; [ "${2:-}" = "--senza-push" ] && PUSH=0
cd "$REPO" || exit 1
LOG=lavoro/arricchisci.log
exec 9>lavoro/.arricchisci.lock; flock -n 9 || { echo "già in corso"; exit 0; }
exec >>"$LOG" 2>&1
echo "── $(date '+%F %T') arricchisci $SEMI"
proprietario() { sudo -u valutazionecomparativa -H bash -lc "cd $REPO && $1"; }

# 1-4. crawler: semi, scarico (con riserva browser e connessione residenziale), testo e classificazione, esportazione
proprietario "python3 raccolta/vc_raccolta.py semi importa $SEMI" || echo "ATTENZIONE: importazione fallita"
proprietario "nice -n 10 python3 raccolta/vc_raccolta.py scarica" || echo "ATTENZIONE: scarico con errori (si continua)"
proprietario "nice -n 10 python3 raccolta/vc_raccolta.py analizza" || echo "ATTENZIONE: classificazione con errori"
proprietario "python3 raccolta/vc_raccolta.py esporta && python3 raccolta/vc_raccolta.py stato"
echo "fase crawler finita $(date '+%F %T')"

# 5. analisi LLM con lo skill attuale; riparte se il processo viene chiuso, aspetta se la memoria scarseggia
for giro in $(seq 1 40); do
  while [ "$(awk '/MemAvailable/ {print int($2/1048576)}' /proc/meminfo)" -lt 3 ]; do echo "memoria sotto 3 GB, attendo"; sleep 120; done
  prima=$(grep -c '^analizzo' "$LOG")
  nice -n 10 python3 strumenti/analisi_llm.py; rc=$?
  echo "analisi giro $giro uscita $rc"
  [ $rc -eq 0 ] && [ "$(grep -c '^analizzo' "$LOG")" -eq "$prima" ] && break
  sleep 60
done
python3 strumenti/analisi_llm.py --esporta
echo "fase analisi finita $(date '+%F %T')"

# 6. pubblicazione: solo i file della base dati e dell'analisi, con il sito allineato
[ $PUSH -eq 1 ] || { echo "FINE senza push"; exit 0; }
python3 strumenti/controlla_sito.py | tail -1 | grep -q "tutto allineato" || { echo "sito non allineato: niente push"; exit 1; }
G="git -c safe.directory=*"
$G add "$SEMI" dati/analisi dati/export docs/_data/documenti.json docs/_data/analisi.json docs/_data/esiti.json
if ! $G diff --cached --quiet; then
  $G -c user.name="$($G log -1 --format=%an c2116a1)" -c user.email="$($G log -1 --format=%ae c2116a1)" commit -q \
    -m "Base dati: nuovi documenti da $(basename "$SEMI") scaricati e analizzati (#47)" \
    -m "Generato da strumenti/arricchisci.sh. Numeri in lavoro/arricchisci.log e nel ticket #47.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01D25ELQLPLC7nFjSUUAYAhY"
  for i in 1 2 3; do $G pull -q --rebase --autostash && $G push -q && break; sleep 20; done
fi
echo "FINE $(date '+%F %T')"
