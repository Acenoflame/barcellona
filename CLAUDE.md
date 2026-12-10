# App viaggi (repo `barcellona`)

App a pagina singola per i viaggi, pubblicata su GitHub Pages
(`acenoflame.github.io/barcellona`) e installabile sul telefono. Stile e
convenzioni presi da OurHome (repo `Acenoflame/ourhome`): sfondo #292c2b,
intestazione avorio #eef1eb, salvia #829b89, verde #a6e2b4, Inter, niente build.
Testi dell'interfaccia in italiano.

## Regola più importante: niente dati in chiaro nel repository

Il repository è pubblico. Programma, nomi, codici di prenotazione e QR stanno
solo in `trips/<id>.enc.json`, cifrati (AES-GCM, chiave PBKDF2-SHA256 dal token).

- Il testo in chiaro sta in `private/` (in `.gitignore`). Non spostarlo, non
  copiarlo altrove nel repo, non incollarlo nei messaggi di commit.
- Il token sta in `private/token.txt` o nella variabile `TRIP_TOKEN`. Non va mai
  scritto in un file tracciato né stampato nei log.
- Prima di ogni commit: `git grep` dei codici di prenotazione e dei nomi deve
  dare zero risultati fuori da `trips/*.enc.json`.

## Lavorare su un viaggio

```sh
pip install cryptography
python3 tools/trip.py decrypt trips/barcellona.enc.json private/barcellona.json
# modifica private/barcellona.json (formato in docs/FORMATO-VIAGGIO.md)
python3 tools/trip.py encrypt private/barcellona.json trips/barcellona.enc.json
```

Prova in locale con `python3 -m http.server` e apri `http://localhost:8000/#t=TOKEN`
(`crypto.subtle` e il service worker vogliono http(s), non file://).
Dopo un cambio a file già in cache, alza `CACHE` in `sw.js` (es. `bcn26-v4`).

## Struttura

| Percorso | Cosa |
|---|---|
| `index.html` | tutta l'app: sblocco col token, giorni, biglietti, visualizzatore e import di QR |
| `trips/*.enc.json` | viaggi cifrati |
| `tools/trip.py` | cifra/decifra |
| `vendor/` | `qrcode.min.js` (qrcode-generator 1.4.4, MIT) per disegnare i QR; `jsQR.min.js` (jsQR 1.4.0, Apache-2.0) per leggerli dalle foto |
| `sw.js`, `manifest.webmanifest`, `icon-*.png` | installazione e offline |
| `docs/FORMATO-VIAGGIO.md` | formato dei dati di un viaggio |

Dati salvati sul telefono (`localStorage`): `bcn26-token`, `bcn26` (spunte, chi sei,
biglietti segnati), `bcn26-codes` (QR importati), `bcn26-extra` (biglietti nuovi).

## Prossimo lavoro concordato: più viaggi

Oggi l'app apre un solo viaggio (`DATA_URL` in `index.html`). Obiettivo:

1. Più file in `trips/`, uno per viaggio, aggiunti o tolti come file.
2. Un elenco dei viaggi che non riveli nulla in chiaro: per esempio un
   `trips/index.enc.json` cifrato con lo stesso token, con `id`, titolo e date.
3. Schermata iniziale con i viaggi (quello in corso o il prossimo in cima) e un
   selettore; l'ultimo aperto resta ricordato.
4. Chiavi di `localStorage` separate per viaggio (prefisso con l'`id`), con
   migrazione dei dati `bcn26*` esistenti al viaggio `barcellona-2026-12`.
5. Valutare il passaggio delle tappe da array a oggetti (`{id,time,title,…}`),
   accettando ancora il formato v1.
6. Un comando in `tools/` che da un elenco di giorni in testo produce lo scheletro
   del JSON, da completare a mano o con Claude.

Prima di cambiare il formato, aggiornare `docs/FORMATO-VIAGGIO.md`.
