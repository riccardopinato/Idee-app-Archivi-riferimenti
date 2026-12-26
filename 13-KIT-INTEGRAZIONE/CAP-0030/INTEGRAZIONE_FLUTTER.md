# Piano di integrazione Flutter — CAP-0030

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Professional Wallet CV attestati QR vCard** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Integrare Document Workspace senza wallet parallelo

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): PDF-Unifier: 85% → 60%.
- Motivazione: Wallet documentale comporta classificazione e dati sensibili. PDF Unifier app utility focalizzata; non diluire MVP con archivio wallet parallelo.
- Evidenze: https://github.com/riccardopinato/Notes-Ecosistema/commit/0e201bd7ddbd36bfd13af9f23734dff5d2046370 · https://github.com/riccardopinato/PDF-Unifier/commit/4e070adcc8c72bd681c6090cd577755e09d3233a · Idee che mi vengono in mente per le app.txt
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
