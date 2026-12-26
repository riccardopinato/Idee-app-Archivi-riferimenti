# Piano di integrazione Flutter — CAP-0008

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Import foto PDF delle schede workout** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Verificare parser e conservazione file originale

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Agenda-per-Anna: 55% → 50%.
- Motivazione: OCR PDF e immagini esistenti in PDF-Unifier non equivalgono a parser semantico workout: occorre staging, schema esercizi/conferma, non duplicare diary.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/commit/427306b2637f040dd343b56d9ae738a6a15bb5e8 · https://github.com/riccardopinato/PDF-Unifier/commit/4e070adcc8c72bd681c6090cd577755e09d3233a · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/workout_domain.dart · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfOcrEngine.kt · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/01-PORTAFOGLIO/AUDIT_OPPORTUNITA_2026-10-30.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
