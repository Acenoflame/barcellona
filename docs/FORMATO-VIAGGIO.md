# Formato di un viaggio

Ogni viaggio è un file JSON in chiaro in `private/<id>.json` (mai committato),
cifrato in `trips/<id>.enc.json` con `tools/trip.py encrypt`. L'app legge solo
il file cifrato e lo apre con il token.

Questo è il formato che l'app usa oggi (v1). Per costruire un viaggio nuovo da un
elenco di giorni basta riempire questi campi.

## Struttura

```json
{
  "v": 1,
  "id": "lisbona-2027-03",
  "title": "Lisbona",
  "tz": "Europe/Lisbon",
  "tagline": "5–7 marzo · volo diretto",
  "trip": ["2027-03-05", "2027-03-06", "2027-03-07"],
  "start": "2027-03-05T07:30:00+01:00",
  "pre": { "t": "Testo grande prima della partenza", "n": "Promemoria sotto il conto alla rovescia" },
  "notes": { "g1": "Nota in fondo al giorno con id g1" },
  "names": [["anna", "Anna", "a"], ["bruno", "Bruno", "a"], ["carla", "Carla", "b"]],
  "grp": { "a": "Anna e Bruno", "b": "Carla" },
  "d": [ /* giorni, vedi sotto */ ],
  "t": { /* biglietti, vedi sotto */ },
  "fl": [ /* voli, facoltativo, vedi sotto */ ]
}
```

| Campo | Cosa è |
|---|---|
| `tz` | fuso orario del posto: decide "Adesso" e "Dopo" |
| `trip` | date dei giorni, nello stesso ordine di `d` |
| `start` | momento della partenza, per il conto alla rovescia |
| `names` | persone: `[id, nome, gruppo]`. Il gruppo serve nei giorni in cui ci si divide |
| `grp` | nome leggibile di ogni gruppo |

## Giorni (`d`)

```json
{ "id": "g2", "lab": "Sab", "n": "6", "ttl": "Belém e Alfama",
  "p": "Sottotitolo del giorno",
  "it": [ ["g2-3", "11:00", "Mosteiro dos Jerónimos", "Tram 15, 25 min", "18 €", "jeronimos",
           "Sunto informativo sul luogo", "Mosteiro dos Jerónimos", "a"] ] }
```

Ogni tappa in `it` è un array in quest'ordine:

| # | Campo | Note |
|---|---|---|
| 0 | id | unico nel viaggio; le spunte fatto/saltato sono salvate su questo |
| 1 | ora | `HH:MM`, ora locale del posto |
| 2 | titolo | |
| 3 | spostamento | come arrivarci e quanto ci vuole; può essere vuoto |
| 4 | costo | testo libero; può essere vuoto |
| 5 | biglietto | id di un biglietto in `t`, oppure vuoto |
| 6 | sunto | 1–3 frasi sul luogo, mostrate in "Info sul luogo" |
| 7 | mappa | testo cercato su Google Maps; vuoto = niente pulsante |
| 8 | per chi | opzionale: id di un gruppo (`grp`) o di una persona (`names`), anche più di uno separati da virgola (`"anna,carla"`). Vuoto = tutti |

## Biglietti (`t`)

```json
"jeronimos": {
  "name": "Mosteiro dos Jerónimos",
  "when": "Sab 6 · ingresso alle 11:00",
  "st": "ok",
  "code": "ABC12345", "codeL": "Numero prenotazione", "code2": "",
  "d": "Note pratiche",
  "links": [["Compra", "https://…"]],
  "codes": [ { "who": "anna", "label": "Anna", "kind": "qr", "text": "contenuto del QR" } ]
}
```

| Campo | Cosa è |
|---|---|
| `st` | `ok` preso, `buy` da prendere, `opt` facoltativo |
| `code`, `codeL`, `code2` | codice di prenotazione, la sua etichetta, una riga in più |
| `links` | pulsanti `[etichetta, url]` |
| `codes` | codici da mostrare all'ingresso, uno per persona (`who`) o per tutti |

Tipi di `codes`:

- `qr`: `text` è il contenuto del QR; l'app lo ridisegna, funziona offline.
- `img`: `src` è un'immagine `data:` (codici a barre, PDF417, Data Matrix, biglietti non QR). Con `"sq": true` il visualizzatore la mostra quadrata invece che a tutta larghezza.
- `url`: QR ancora da importare; `url` è il link all'originale. Appena qualcuno
  importa lo screenshot sul telefono, il codice locale prende il suo posto.

I QR aggiunti dal telefono stanno solo lì (`localStorage`); per metterli nel file
del viaggio si copiano con "Copia i QR aggiunti" e si uniscono in `codes`.

## Voli (`fl`, facoltativo)

Ogni volo compare in cima all'app da 30 ore prima della partenza a 2 ore dopo
l'arrivo, con il conto alla rovescia, l'ultimo stato controllato e i pulsanti per
lo stato in tempo reale.

```json
"fl": [
  {
    "tk": "volo1",
    "lab": "Andata · ven 5",
    "air": "Compagnia",
    "no": "XX 1234",
    "from": "Malpensa T1",
    "to": "Lisbona T1",
    "dep": "2027-03-05T09:30:00+01:00",
    "arr": "2027-03-05T11:15:00+00:00",
    "live": "https://www.flightstats.com/v2/flight-tracker/XX/1234?year=2027&month=3&date=5",
    "fr24": "https://www.flightradar24.com/data/flights/xx1234",
    "st": { "at": "2027-03-05T08:40:00+01:00", "txt": "In orario", "dep": "…", "arr": "…", "note": "gate A12" }
  }
]
```

| Campo | Cosa è |
|---|---|
| `tk` | id del biglietto in `t`: il suo `code` compare come "Copia codice" |
| `dep`, `arr` | orari previsti, con il fuso dell'aeroporto |
| `live` | pagina dello stato in tempo reale. FlightStats vuole il codice ICAO della compagnia quando quello IATA non trova il volo (per esempio `WMT` per Wizz Air Malta) |
| `st` | ultimo controllo fatto a mano: `at` quando, `txt` stato breve ("In orario", "Ritardo 40 min", "Cancellato"), `dep`/`arr` orari stimati se cambiano, `note` dettagli. Senza `st` il riquadro dice "Stato da controllare" |

