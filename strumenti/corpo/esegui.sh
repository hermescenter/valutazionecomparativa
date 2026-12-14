#!/bin/bash
# Corpo degli atti di acquisto di software (#53): tutte le fasi, staccato e riprendibile.
# Ogni fase salta quello che è già fatto; se il processo si ferma basta rilanciare lo stesso comando.
#
#   setsid nohup strumenti/corpo/esegui.sh >/dev/null 2>&1 </dev/null &
#   strumenti/corpo/esegui.sh --senza-push        (niente analisi LLM né commit)
#
# Gira come utente ubuntu (Claude Code per l'analisi LLM, git); le fasi del crawler girano come proprietario.
# Log: lavoro/corpo.log. Obiettivo: OBIETTIVO CIG con un atto che cita il CIG (predefinito 500).
set -uo pipefail
REPO=/home/valutazionecomparativa/valutazione-comparativa
OBIETTIVO="${OBIETTIVO:-500}"; PUSH=1; [ "${1:-}" = "--senza-push" ] && PUSH=0
cd "$REPO" || exit 1
LOG=lavoro/corpo.log
exec 9>lavoro/.corpo.lock; flock -n 9 || { echo "già in corso"; exit 0; }
exec >>"$LOG" 2>&1
echo "── $(date '+%F %T') corpo, obiettivo $OBIETTIVO"
proprietario() { sudo -u valutazionecomparativa -H bash -lc "cd $REPO && $1"; }
C="nice -n 10 python3 strumenti/corpo/corpo.py"

# 1. campione (solo la prima volta: l'ordine è fisso, col seme in corpo.py) e riuso dei testi già scaricati
if ! proprietario "$C stato" 2>/dev/null | grep -q "per fonte: {'"; then
  proprietario "$C campione" || { echo "ERRORE campione"; exit 1; }
fi
proprietario "$C riusa && $C base-dati" || echo "ATTENZIONE: riuso con errori"

# 2. atti dal link PVL, lotto per lotto, finché OBIETTIVO CIG hanno l'atto (riprende dai CIG non ancora tentati)
proprietario "$C atti --obiettivo $OBIETTIVO" || echo "ATTENZIONE: atti con errori"

# 3-6. testo mancante, segnali, categoria, esportazione, pagina dei numeri
proprietario "$C testo && $C segnali && $C categoria && $C esporta --data $(date +%F) && $C stato"
python3 strumenti/corpo/numeri.py || echo "ATTENZIONE: numeri.py"
SEMI="dati/semi/corpo-$(date +%F).csv"
N=$(proprietario "$C stato" | sed -n 's/^CIG con atto confermato: //p')
echo "CIG con atto confermato: $N"
[ "${N:-0}" -ge "$OBIETTIVO" ] || { echo "obiettivo non raggiunto: rilanciare esegui.sh (riprende dai CIG non tentati; se il campione è finito, allargarlo)"; exit 0; }
[ $PUSH -eq 1 ] || { echo "FINE senza push"; exit 0; }

# 7. pubblicazione dell'esportazione e dei numeri (solo questi file), poi analisi LLM dei semi
python3 strumenti/controlla_sito.py | tail -1 | grep -q "tutto allineato" || { echo "sito non allineato: niente push"; exit 1; }
G="git -c safe.directory=*"
$G add dati/export/corpo.csv "$SEMI" docs/_data/corpo.json
if ! $G diff --cached --quiet; then
  $G -c user.name="$($G log -1 --format=%an c2116a1)" -c user.email="$($G log -1 --format=%ae c2116a1)" commit -q \
    -m "Corpo degli atti: $N acquisti di software con l'atto, esportazione e numeri (#53)" \
    -m "Generato da strumenti/corpo/esegui.sh. Dettagli in lavoro/corpo.log e nel ticket #53.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01D25ELQLPLC7nFjSUUAYAhY"
  for i in 1 2 3; do $G pull -q --rebase --autostash && $G push -q && break; sleep 20; done
fi
# analisi LLM dei soli atti che citano l'art. 68 o una valutazione comparativa (ha il suo lock e il suo log)
if [ -s "$SEMI" ] && [ "$(wc -l < "$SEMI")" -gt 1 ]; then
  proprietario "$C consegna --semi $SEMI" || echo "ATTENZIONE: consegna dei file alla base dati"
  strumenti/arricchisci.sh "$SEMI"
fi
echo "FINE $(date '+%F %T')"
