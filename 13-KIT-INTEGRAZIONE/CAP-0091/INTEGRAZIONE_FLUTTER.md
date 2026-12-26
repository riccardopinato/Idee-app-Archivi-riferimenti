# Piano di integrazione Flutter — CAP-0091

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Snapshot condivisibile della vista mappa senza dati privati** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Distinguere view state (camera, zoom, layers) da percorso/ricordi privati; share URL/file su azione volontaria, nessuna chiave API, token o posizione personale inclusa.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Wonderlog: 80% → 85%.
- Motivazione: Wonderlog ha map view e filtri: esportazione camera/layer senza ricordi privati fattibile come delta. TrailPath e CamperBoss solo dopo verifica oscuramento percorsi/posizioni; fotografia proposta.
- Evidenze: https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/map_memories/presentation/journey_map_page.dart · https://github.com/riccardopinato/TrailPath/blob/ab46b2738623f525d94a46f8cb51c313c43df196/lib/features/planner/presentation/planner_map_toolbar.dart · https://github.com/riccardopinato/CamperBoss/blob/fe3b10d435e120cc952a90cd6bc06c66b6b2521a/lib/core/config/map_engine_v2_config.dart · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0091.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
