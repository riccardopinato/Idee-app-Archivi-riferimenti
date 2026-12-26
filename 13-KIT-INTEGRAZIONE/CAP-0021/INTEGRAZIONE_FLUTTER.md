# Piano di integrazione Flutter — CAP-0021

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **QR inviti condivisi 24 ore** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Serve prova camera e 2 account su device distinti

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Wonderlog: 75% → 55%.
- Motivazione: Invito QR richiede autenticazione, TTL, revoca e due account; Wonderlog local-first e dopo HOLD sync non conviene accelerare rispetto a release.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/commit/427306b2637f040dd343b56d9ae738a6a15bb5e8 · https://github.com/riccardopinato/Wonderlog/commit/4d507d298c187fa35e223c498f70db37a0abf189 · https://github.com/riccardopinato/Agenda-per-Anna/blob/main/docs/ROADMAP.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
