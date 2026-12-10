# Pubblicazione sul server (proposta, non applicata)

Stato al 10/12/2026: il sito è pubblicato solo su GitHub Pages. Questa cartella prepara il passaggio al server di Hermes Center.

1. Registrare `valutazionecomparativa.it` (DECISIONI A-01) e puntare i record A/AAAA al server.
2. Aggiungere `Caddyfile.proposto` a `/etc/caddy/Caddyfile` (con backup) e ricaricare Caddy: **solo con l'ok di Fabio**.
3. Eseguire `deploy/aggiorna.sh` come utente `valutazionecomparativa` (`sudo -u valutazionecomparativa -H bash -lc '…'`). Aggiornamento automatico (cron o webhook GitHub): solo con l'ok di Fabio.
4. GoatCounter: creare il sito collegato sull'istanza di stats.mxmap.it e mettere l'indirizzo in `goatcounter:` di `docs/_config.yml` (es. `https://stats.valutazionecomparativa.it/count`).
5. GitHub Pages resta come copia: con il dominio proprio si può aggiungere `docs/CNAME` oppure lasciare Pages sul sottopercorso e indicare il canonical verso il dominio.

Anteprima locale: `docker run --rm -p 4000:4000 -v "$PWD/docs:/srv/jekyll" jekyll/jekyll:4 jekyll serve`.
