# Piano di integrazione Flutter — CAP-0060

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Protezione batteria avvisi e sessioni** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Distingue salute stimata da misure disponibili

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): CamperBoss: 80% → 55%.
- Motivazione: Battery Guard ha motori/sessioni in source e HOLD; CamperBoss non deve presentare salute batteria telefono come stima reale della batteria veicolo, adattamento semantico/hardware rilevante.
- Evidenze: https://github.com/riccardopinato/Battery_Guard/blob/ea92ff874210239c69417ec9e0f6a91673092f47/android/app/src/main/kotlin/com/riccardopinato/batteryguard/ChargingSessionStore.kt
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
