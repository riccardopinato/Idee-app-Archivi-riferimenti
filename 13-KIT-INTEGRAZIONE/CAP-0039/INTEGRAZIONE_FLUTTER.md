# Piano di integrazione Flutter — CAP-0039

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **EXIF privacy safe copy** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Niente modifica di originali e UI attributi rimossi

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Send-to-pc: 90% → 75%.
- Motivazione: Omni fonte JpegExifEditor pulisce copia temporanea, FolderExifCleaner digest e export; Send-to-PC trasferimento sicuro è consumer interessante per privacy copy opzionale, non alterare originali. app-fotografia/SafeShare non verificati. Fonte esatta live non accessibile / repository alias non risolto: app-fotografia, SafeShare. Stato canonico mantenuto.
- Evidenze: https://github.com/riccardopinato/Android-Omni-Cleaner/commit/31a030b2f671dafa7d5213925c23ddbd9daa4c65 · https://github.com/riccardopinato/Send-to-pc/commit/e228653ab89f3f910dbe1399b4e676455a39e137 · https://github.com/riccardopinato/Android-Omni-Cleaner/blob/31a030b2f671dafa7d5213925c23ddbd9daa4c65/app/src/main/java/com/riccardopinato/omnicleaner/exif/FolderExifCleaner.kt · https://github.com/riccardopinato/Android-Omni-Cleaner/blob/31a030b2f671dafa7d5213925c23ddbd9daa4c65/app/src/main/java/com/riccardopinato/omnicleaner/exif/JpegExifEditor.kt · https://github.com/riccardopinato/Send-to-pc/blob/e228653ab89f3f910dbe1399b4e676455a39e137/app/src/main/java/com/riccardopinato/inviaalpc/transfer/SharedItemResolver.kt · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/06-SINERGIE-E-INTEGRAZIONI/OPPORTUNITA_RIUSO_2026-10-30.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
