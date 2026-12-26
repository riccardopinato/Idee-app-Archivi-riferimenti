# Piano di integrazione Flutter — CAP-0093

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Da note a checklist strutturate** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Audit note/task esistenti, implementare parsing deterministico e preview multi-selezione; dataset NC reference only, test su ambiguita e nessuna creazione implicita.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Agenda-per-Anna: 60% → 76%.
- Motivazione: Anna conversione lista→task-note locale già testata, non link canonico persistente; Notes converte selezione a task con linkedNoteId. HOLD Notes e non riproporre core esistente; solo differenza rich nested checklist/canonical link.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/unified_capture.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/test/cap0092_0093_local_capture_test.dart · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/domain/note_to_checklist.dart · https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/51897293145 · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0093.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
