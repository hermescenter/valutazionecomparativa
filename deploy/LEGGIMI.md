# Pubblicazione sul server

Stato al 10/12/2026 (ok di Fabio: DECISIONI D-11).

| pezzo | dove |
|---|---|
| costruzione | GitHub Actions `.github/workflows/sito.yml`: a ogni push su `main` controlla l'allineamento, costruisce Jekyll con `deploy/_config.server.yml` (dominio, statistiche) e pubblica nel ramo `sito` |
| copia sul server | `/home/valutazionecomparativa/sito`, clone del ramo `sito`, aggiornato da `deploy/aggiorna.sh` |
| aggiornamento | crontab dell'utente `valutazionecomparativa`: `*/10 * * * * …/deploy/aggiorna.sh >> ~/log/aggiorna.log 2>&1` |
| web server | blocco di `deploy/Caddyfile` copiato in `/etc/caddy/Caddyfile` (backup `Caddyfile.bak-20261210-valutazionecomparativa`) |
| statistiche | GoatCounter, sito 3 dell'istanza di stats.mxmap.it (`stats.valutazionecomparativa.it`, collegato al sito 1) |
| DNS | Internet.bs / TopDNS: A di `valutazionecomparativa.it`, `www` e `stats` → 51.158.36.151 |
| GitHub Pages | copia su https://hermescenter.github.io/valutazionecomparativa/ dal ramo `main:/docs`; il canonical punta al dominio |

Comandi utili:

```bash
sudo -u valutazionecomparativa -H bash -lc '~/valutazione-comparativa/deploy/aggiorna.sh'   # aggiornamento a mano
sudo caddy validate --config /etc/caddy/Caddyfile && sudo systemctl reload caddy
```
