# Piano di integrazione Flutter — CAP-0001

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Pianificazione di slot liberi** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Verificare conflitti e non spostare eventi fissi

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): FocuSense: 95% → 60%.
- Motivazione: Anna già CI_VERIFIED; per FocuSense slot liberi hanno valore secondario rispetto a stabilità/privacy, e manca un calendario canonico: proposta non immediata.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/commit/427306b2637f040dd343b56d9ae738a6a15bb5e8 · https://github.com/riccardopinato/FocuSense/commit/859542aec524a059a8df3dad6078874d65bfad96 · https://github.com/riccardopinato/Agenda-per-Anna/blob/fb476545426fb6bf290e74f53e735fa13616e4e9/lib/src/calendar_free_slots.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
