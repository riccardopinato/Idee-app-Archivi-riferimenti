# Piano di integrazione Flutter — CAP-0083

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Treemap interattiva dello spazio e selezione sicura** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Scansione progressiva read-only, treemap per dimensione, selezione esplicita, conferma eliminazione o esportazione e rollback ove disponibile. Non replicare accesso MFT/NTFS nel sandbox Android.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Android-Omni-Cleaner: 80% → 90%; Send-to-pc: 80% → 50%.
- Motivazione: Omni possiede inventario, quote cartella e review sicura: nuova treemap solo visualizzazione derivata, niente nuovo scanner. Send to PC non necessita cleaner; Downloads Butler non verificabile (404).
- Evidenze: https://github.com/riccardopinato/Android-Omni-Cleaner/blob/31a030b2f671dafa7d5213925c23ddbd9daa4c65/app/src/main/java/com/riccardopinato/omnicleaner/cleaner/StorageIntelligence.kt · https://github.com/riccardopinato/Android-Omni-Cleaner/blob/31a030b2f671dafa7d5213925c23ddbd9daa4c65/app/src/main/java/com/riccardopinato/omnicleaner/ui/redesign/StorageIntelligenceSection.kt · https://github.com/riccardopinato/Send-to-pc/blob/e228653ab89f3f910dbe1399b4e676455a39e137/app/src/main/java/com/riccardopinato/inviaalpc/transfer/StorageUtils.kt · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0083.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
