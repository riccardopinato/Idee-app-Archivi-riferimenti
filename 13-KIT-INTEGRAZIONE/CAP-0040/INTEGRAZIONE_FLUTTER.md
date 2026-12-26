# Piano di integrazione Flutter — CAP-0040

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Deduplicazione foto per hash percettivo** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Verificare algoritmo reale e precisione duplicati quasi identici

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Wonderlog: 77% → 65%.
- Motivazione: Omni grouping e recupero scansione non prova hash percettivo; Wonderlog e app-fotografia devono usare confronto non distruttivo e test falsi positivi prima di merge. Fonte esatta live non accessibile / repository alias non risolto: app-fotografia. Stato canonico mantenuto.
- Evidenze: https://github.com/riccardopinato/Android-Omni-Cleaner/commit/31a030b2f671dafa7d5213925c23ddbd9daa4c65 · https://github.com/riccardopinato/Wonderlog/commit/4d507d298c187fa35e223c498f70db37a0abf189 · https://github.com/riccardopinato/Android-Omni-Cleaner/blob/31a030b2f671dafa7d5213925c23ddbd9daa4c65/app/src/main/java/com/riccardopinato/omnicleaner/ui/DuplicateScanRecoveryStore.kt · https://github.com/riccardopinato/Android-Omni-Cleaner/blob/31a030b2f671dafa7d5213925c23ddbd9daa4c65/app/src/test/java/com/riccardopinato/omnicleaner/cleaner/DuplicateSizeCandidateGroupingTest.kt · https://github.com/riccardopinato/Android-Omni-Cleaner/blob/main/ROADMAP.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
