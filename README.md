# Barcellona

App di viaggio a pagina singola, installabile sul telefono, nello stile di OurHome.

Il contenuto (programma, biglietti, codici) è in `trips/*.enc.json`, cifrato con
AES-GCM; la chiave si ricava dal token con PBKDF2-SHA256. Senza token la pagina
mostra solo la schermata di accesso. Il token si inserisce una volta e resta nel
telefono; non va mai scritto nel repository.

I QR si vedono dentro l'app, anche offline: quelli nel file del viaggio sono
ridisegnati dall'app, e se ne possono aggiungere altri da una foto o da uno
screenshot.

| File | Cosa fa |
|---|---|
| `index.html` | interfaccia, decifratura, visualizzatore e import dei QR |
| `trips/` | viaggi cifrati |
| `tools/trip.py` | cifra e decifra i viaggi (testo in chiaro solo in `private/`, ignorata da git) |
| `vendor/` | qrcode-generator (MIT) e jsQR (Apache-2.0) |
| `docs/FORMATO-VIAGGIO.md` | formato dei dati |
| `manifest.webmanifest`, `sw.js`, `icon-*.png` | installazione e uso offline |
