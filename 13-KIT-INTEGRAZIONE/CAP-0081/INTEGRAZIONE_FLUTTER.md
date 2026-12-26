# Piano di integrazione Flutter — CAP-0081

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Phone protection sensitivity adviser** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

False-positive risk e test sensori reali

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Pocket-Guard: 75% → 80%.
- Motivazione: Verifica delta su Pocket; Phone ha advisor effettivo, non riproporre. Pocket ha solo modello sensibilità rilevato: riuso prudente dopo falsi positivi/sensore fisico.
- Evidenze: https://github.com/riccardopinato/Phone-Guard/blob/2146c5aab59b3db6a273d58e77c719f6e6cd28b0/app/src/main/java/com/riccardopinato/phoneguard/diagnostics/SensitivityAdvisor.kt · https://github.com/riccardopinato/Pocket-Guard/blob/987bcd57b9713263833cb94382db5ff743244c1d/app/src/main/java/com/riccardopinato/pocketguard/model/PocketSensitivity.kt · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0081.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
