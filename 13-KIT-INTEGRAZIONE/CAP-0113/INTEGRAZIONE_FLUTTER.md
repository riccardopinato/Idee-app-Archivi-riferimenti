# Piano di integrazione Flutter — CAP-0113

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Da appuntamento passato a ricordo privato** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Collaudo fisico APK +116 V116-03…V116-05: annulla senza scrivere, anti-duplicato, Trash/restore e privacy; valutare riuso Wonderlog senza duplicare il diario.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Wonderlog: 95% → 78%.
- Motivazione: Anna evento→ricordo CI_VERIFIED da conservare. Wonderlog ha modello capture con data/posizione ma import da agenda non autorizzato: collegamento esplicito e anti-duplicati abbassano facilità.
- Evidenze: https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/capture/domain/capture_models.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/event_memory_capture.dart · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0113.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
