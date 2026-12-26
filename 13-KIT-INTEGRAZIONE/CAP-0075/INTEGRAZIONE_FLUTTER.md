# Piano di integrazione Flutter — CAP-0075

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Import Center per migrazioni utenti** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Import validato e non perdere storico

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Notes-Ecosistema: 65% → 80%.
- Motivazione: Notes ha ImportApplicationService reale con limite 10.000 e validazione provenance/identità duplicata. Riduce lavoro per delta Import Center, ma UI completa e migrazione lossless non confermate; Anna storico separato. Revisione indipendente: Retain evidence strength: partial consumer foundation only.
- Evidenze: https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/data/import_application_service.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
