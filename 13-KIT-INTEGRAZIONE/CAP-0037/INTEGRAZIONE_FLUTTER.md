# Piano di integrazione Flutter — CAP-0037

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Operazioni PDF split merge rotate lock** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Verificare motore originale licenza e compatibilita Flutter

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Notes-Ecosistema: 90% → 75%.
- Motivazione: PDF Unifier PdfEngine espone MERGE, SPLIT, ROTATE, LOCK e CI exact-main test split/staging/output. Notes PdfToolboxBridge già extractRange/merge/rotate/reorder: non è nuovo, manca LOCK e compatibilità bridge/SAF. Packaging standalone non creare secondo motore. Fonte esatta live non accessibile / repository alias non risolto: PDF-Pocket-Tools. Stato canonico mantenuto.
- Evidenze: https://github.com/riccardopinato/PDF-Unifier/commit/4e070adcc8c72bd681c6090cd577755e09d3233a · https://github.com/riccardopinato/Notes-Ecosistema/commit/0e201bd7ddbd36bfd13af9f23734dff5d2046370 · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfEngine.kt · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/test/java/com/example/PdfSyntheticReleaseQaTest.kt · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/platform/pdf_toolbox_bridge.dart · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/06-SINERGIE-E-INTEGRAZIONI/OPPORTUNITA_RIUSO_2026-10-30.md · https://github.com/riccardopinato/PDF-Unifier/actions/runs/51935070308
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
