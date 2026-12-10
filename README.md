# Barcellona

App di viaggio a pagina singola, installabile sul telefono, nello stile di OurHome.

Il contenuto (programma, biglietti, codici) è in `data.enc.json`, cifrato con
AES-GCM; la chiave si ricava dal token con PBKDF2-SHA256. Senza token la pagina
mostra solo la schermata di accesso. Il token si inserisce una volta e resta nel
telefono; non va mai scritto nel repository.

| File | Cosa fa |
|---|---|
| `index.html` | interfaccia e decifratura |
| `data.enc.json` | dati cifrati |
| `manifest.webmanifest`, `sw.js`, `icon-*.png` | installazione e uso offline |
